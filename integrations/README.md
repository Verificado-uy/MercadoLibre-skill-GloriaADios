# Integración backend requerida

Este paquete es una Skill, no una aplicación OAuth/ERP lista para producción. La integración debe implementarse en un backend separado.

## Componentes mínimos

1. **OAuth service:** flujo de autorización, callback, validación de `state`, PKCE cuando corresponda, almacenamiento cifrado de credenciales y rotación atómica de refresh tokens.
2. **Permission registry:** permisos otorgados por vendedor, cuenta, aplicación y operación.
3. **Mercado Libre API client:** cliente con timeout, rate-limit handling, backoff, paginación, versionado y manejo tipado de errores.
4. **Webhook receiver:** callback público, validación, deduplicación, persistencia y encolado rápido.
5. **Workers:** lectura/sincronización, análisis, campañas, notificaciones, reconciliación.
6. **Persistent storage:** PostgreSQL u otra base con aislamiento tenant y backups.
7. **Secrets manager:** client secret y tokens.
8. **Scheduler:** reportes diarios/semanales/mensuales y reconciliaciones.
9. **Audit service:** registro inmutable o append-only de escrituras.
10. **Dashboard/control plane:** permisos, objetivos, alertas, estado de sincronización y aprobación.

## Requisitos del cliente API

- Base API: `https://api.mercadolibre.com` salvo que documentación actual indique otra cosa.
- Adjuntar Bearer token en servidor, nunca desde navegador.
- Respetar scopes, límites de requests y campos requeridos.
- Paginación completa, manejo de 401/403/404/429/5xx y errores de negocio.
- Timeouts y circuit breaker.
- Idempotencia para acciones de escritura cuando el endpoint lo permita; si no, implementar comprobación previa/posterior y evitar reintentos ciegos.
- Guardar el `request_id`/correlation id si la respuesta lo proporciona, sin guardar datos secretos.

## OAuth

El refresh token debe tratarse como rotativo de un solo uso según documentación consultada. Debe existir exclusión mutua por cuenta: dos workers no pueden renovar en paralelo con el mismo refresh token. Guarda el nuevo refresh token de forma transaccional y recuperable.

## Webhooks

Confirma la recepción en el plazo de la guía vigente; la documentación consultada en diciembre de 2026 indica 500 ms para la respuesta del callback. Persiste y encola antes de contestar cuando la arquitectura lo permita. Procesa recursos y lógica en background.

## Operaciones publicitarias

Primero implementar lectura y auditoría. Luego habilitar escritura por endpoint, país, cuenta y scope. Para Product Ads, revisa la documentación actual y no uses endpoints legados desactivados. Para promociones, resuelve el tipo de campaña antes de elegir el endpoint.

## No incluido

Este repositorio no incluye client id/secret, tokens, aplicación registrada, webhook desplegado, base de datos alojada ni código completo de integración con Mercado Libre. Deben configurarse en el sistema consumidor.

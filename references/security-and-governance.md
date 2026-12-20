# Seguridad, autorización y gobierno de operaciones

## Principio de privilegio mínimo

- Separación estricta por tenant y seller account.
- Solicitar solo permisos funcionales necesarios.
- Mantener credenciales en un secrets manager.
- Cifrar tokens y datos privados en reposo y en tránsito.
- No escribir secretos en Git, logs, reportes ni prompts.
- Aplicar rotación segura de refresh token y serializar su renovación.

## Autorización

Configura por cuenta `READ_ONLY`, `RECOMMEND` o `AUTHORIZED_EXECUTION`, junto con límites explícitos de gasto, descuentos, precio, stock y acciones permitidas.

Un permiso técnico `write` no equivale por sí solo a autorización empresarial para gastar o modificar. Deben existir autorización del propietario y límites internos verificables.

## Acciones sensibles

Exigir aprobación fuera de política para cambios de presupuesto, promociones, precios, publicaciones, compras, acciones masivas, eliminación y operaciones irreversibles.

## Auditoría

Guardar actor, tenant, seller, operación, recurso, idempotency key, estado anterior, propuesta, aprobación, request id (sin secretos), resultado de API, verificación posterior y timestamp.

## Privacidad

Minimizar datos personales de compradores. No almacenar datos sensibles si no son estrictamente necesarios para la operación; definir retención, exportación y eliminación conforme a obligaciones aplicables.

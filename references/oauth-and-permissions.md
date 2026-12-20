# OAuth, credenciales y permisos

## Reglas de integración

- Utiliza OAuth 2.0 de Mercado Libre. El vendedor autoriza a la aplicación; nunca solicites su contraseña.
- Guarda `client_secret`, `access_token` y `refresh_token` en un gestor de secretos o almacenamiento cifrado con acceso restringido.
- El `refresh_token` de Mercado Libre es rotativo/de un solo uso según la documentación consultada: cada renovación devuelve uno nuevo. Persiste el refresh token nuevo de forma atómica antes de permitir otra renovación. Serializa renovaciones concurrentes por cuenta.
- La documentación consultada describe una vigencia del access token de seis horas, pero el backend debe respetar el `expires_in` recibido y volver a verificar la guía vigente.
- Solicita scopes mínimos. Diferencia lectura, escritura y acceso offline. No pidas permisos no utilizados.
- Verifica permisos efectivos en cada operación; no infieras escritura por el hecho de estar conectado.
- No registres tokens, códigos OAuth ni secretos en logs, informes, trazas ni Git.
- Mercado Libre y Mercado Pago pueden requerir aplicaciones/unidades de negocio distintas; confirma la documentación aplicable al caso.

## Fuentes oficiales consultadas el 2026-12-19

- [Quick Start in-house](https://developers.mercadolibre.com.uy/productos-recibe-notificaciones/primeros-pasos-in-house)
- [Autenticación y autorización](https://developers.mercadolibre.com.uy/productos-recibe-notificaciones/autenticacion-y-autorizacion)
- [Gestión de identidades y accesos (OAuth y tokens)](https://developers.mercadolibre.com.uy/es_ar/guia-para-producto/gestion-de-identidades-y-accesos-oauth-y-tokens)

**Nota:** la vigencia, scopes, requisitos PKCE y permisos pueden cambiar. Revalidar antes de implementar o modificar el flujo.

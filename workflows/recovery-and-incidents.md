# Workflow: recuperación ante fallos

1. Clasificar incidente: OAuth, API, webhook, queue, DB, scheduler o lógica comercial.
2. Pausar escrituras no seguras.
3. Preservar logs y correlation IDs sin secretos.
4. Detectar la última operación confirmada y el último checkpoint válido.
5. Para tokens rotativos, comprobar el estado persistido; no reutilizar refresh token anterior.
6. Reintentar operaciones de lectura con backoff.
7. Para escritura, comprobar estado remoto antes de cualquier reintento.
8. Reprocesar eventos idempotentemente; mover fallos persistentes a DLQ.
9. Reconciliar con API para detectar eventos perdidos.
10. Verificar integridad y reanudar solo cuando esté seguro.
11. Registrar causa raíz y prueba de regresión.

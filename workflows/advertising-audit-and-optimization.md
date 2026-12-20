# Workflow: auditoría y optimización de publicidad

1. Confirmar permiso publicitario y advertiser ID.
2. Consultar campañas con endpoint/documentación vigente del país.
3. Obtener período, zona horaria, moneda, métricas y atribución.
4. Incorporar margen y stock del producto.
5. Clasificar campañas: escalable, optimizable, ineficiente con evidencia, sin datos o limitada.
6. Preparar propuestas por campaña, no cambios ambiguos en bloque.
7. Calcular riesgo de gasto, límite y criterio de reversión.
8. Obtener aprobación si la operación excede la política autorizada.
9. Volver a leer estado inmediatamente antes de escribir.
10. Ejecutar una modificación concreta; registrar request/idempotency key.
11. Verificar resultado mediante GET posterior.
12. Medir tras ventana apropiada; registrar experimento y conclusión.

Nunca ejecutar escrituras si falta margen, permiso, stock o autorización.

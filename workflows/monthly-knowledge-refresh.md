# Workflow: actualización mensual del conocimiento

## Propósito

Mantener los conocimientos generales de Mercado Libre al día en el repositorio. No modificar datos privados ni campañas de vendedores.

## Fuentes

1. Documentación oficial Developers.
2. Comunicaciones oficiales `/communications/notices` usando token adecuado de cada vendedor y token owner para novedades de integración.
3. Documentación de Ads, promociones, envíos, órdenes y políticas.
4. Noticias oficiales de la compañía.
5. Prensa especializada como fuente secundaria, contrastada con información oficial.

## Proceso mensual

1. Ejecutar `scripts/knowledge_refresh.py` para verificar accesibilidad y cambios de páginas públicas configuradas.
2. Leer manualmente/agente las fuentes modificadas y sus secciones relevantes.
3. Confirmar fecha de publicación, fecha del evento y fecha de vigencia.
4. Comparar con las referencias existentes y clasificar impacto.
5. Actualizar solo los módulos afectados.
6. Incluir fuentes y fecha de verificación en el documento actualizado.
7. Actualizar CHANGELOG y VERSION cuando corresponda.
8. Ejecutar pruebas y auditoría.
9. Crear PR con resumen, archivos, evidencia, riesgos y pruebas.
10. No fusionar sin revisión/aprobación.

El hash del HTML es un detector de cambio, no una prueba de cambio de política. No actualices instrucciones por el mero cambio de hash.

## Vigilancia urgente

Cuando una comunicación indique retirada de endpoint, cambio obligatorio, vulnerabilidad o fecha efectiva próxima, abrir una revisión urgente fuera del ciclo mensual.

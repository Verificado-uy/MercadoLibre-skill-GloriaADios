# Publicidad: Product Ads y productos publicitarios disponibles

## Principio

No supongas que todos los vendedores, sitios o cuentas tienen disponibles los mismos productos publicitarios. Descubre anunciantes, permisos, elegibilidad y endpoints documentados de la cuenta concreta.

## Product Ads

La documentación consultada muestra búsqueda de campañas por anunciante con `api-version: 2` en rutas actuales y métricas como impresiones, clics, CTR, costo, CPC, ACOS, CVR, ROAS, unidades e importes directos/indirectos. Usa únicamente los endpoints listados en la documentación vigente.

La documentación de Product Ads para Catálogo/User Products advirtió que un conjunto de endpoints legados fue desactivado permanentemente el 27 de mayo de 2026. No uses ejemplos antiguos sin verificar su vigencia.

## Auditoría

Para cada campaña registra fecha y zona horaria, período, anunciante, campaña, estado, presupuesto, productos, métricas solicitadas, ventana/modelo de atribución, moneda y retraso potencial de datos.

Distingue:
- ventas atribuidas directas e indirectas;
- ventas orgánicas;
- métrica diaria/NRT y métrica consolidada;
- ROAS y ACOS publicitarios frente a margen real del negocio.

## Política de optimización

Antes de ejecutar un cambio, crea una propuesta con evidencia, importe actual, cambio exacto, límite de gasto, margen, stock, hipótesis, ventana de evaluación y plan de reversión. No aumentes presupuesto por una sola observación ni pauses campañas por un único día de baja actividad.

Utiliza objetivos como ROAS objetivo solo cuando el producto y endpoint vigentes los soporten. No traduzcas automáticamente una métrica histórica de ACOS a una configuración actual sin comprobar el modelo.

## Fuentes oficiales consultadas el 2026-12-19

- [Product Ads para Catálogo y User Products](https://developers.mercadolibre.com.uy/product-ads-para-catalogo-y-user-products-lectura)
- [Product Ads - guía regional](https://developers.mercadolibre.com.uy/es_uy/product-ads-para-catalogo-y-user-products-lectura)

**Advertencia:** esta referencia no es una especificación completa de API. Antes de crear, pausar o editar campañas, reconsulta los endpoints, scopes, campos, restricciones y documentación del país correspondiente.

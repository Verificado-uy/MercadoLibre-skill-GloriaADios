# Datos del vendedor, órdenes, visitas y eventos

## Recursos que la integración debería evaluar

- Perfil del vendedor y sitio/país.
- Publicaciones e ítems.
- Órdenes y pagos.
- Visitas y métricas por ítem.
- Envíos y estados de entrega.
- Preguntas, mensajes, reclamos y devoluciones según acceso disponible.
- Inventario y variaciones.
- Comunicaciones oficiales.

## Órdenes

La documentación vigente consultada describe `GET /orders/{ORDER_ID}` y búsquedas mediante `/orders/search`. La búsqueda puede requerir filtros explícitos y la disponibilidad histórica puede tener límites (por ejemplo, la página consultada indica hasta 12 meses para determinadas búsquedas). Verifica las limitaciones actuales antes de definir la retención histórica.

## Visitas

La documentación de visitas incluye recursos agregados por usuario e ítem, con filtros de fecha y ventanas temporales. No mezcles visitas de rangos o sitios diferentes. Calcula conversión únicamente cuando el período y la unidad de venta sean comparables.

## Notificaciones/Webhooks

- Configura callback y tópicos desde la aplicación autorizada.
- Valida la notificación de manera segura, registra un identificador/deduplicación y envía el trabajo a una cola.
- Responde dentro del plazo exigido por la documentación vigente; la guía consultada del Quick Start indica un máximo de 500 ms para confirmar recepción.
- No confíes ciegamente en el cuerpo del evento: consulta el recurso actualizado en la API.
- Procesa de manera asíncrona, idempotente y recuperable.
- Reintenta con backoff; usa dead-letter queue para errores persistentes.
- Reconcile periódicamente los recursos relevantes porque los webhooks no sustituyen una verificación de consistencia.

## Comunicaciones de Mercado Libre

El recurso oficial `GET /communications/notices` permite consultar comunicaciones. La documentación diferencia comunicaciones para vendedores (token del vendedor) y comunicaciones para integraciones (token del usuario owner de la aplicación). Las comunicaciones devueltas están ordenadas por fecha y pueden mostrarse solo mientras estén vigentes al consultar; por eso guarda localmente las relevantes con fecha y evidencia.

## Fuentes oficiales consultadas el 2026-12-19

- [Gestionar órdenes](https://developers.mercadolibre.com.uy/gestiona-ventas)
- [Visitas](https://developers.mercadolibre.com.uy/es_ar/descarga-de-categorias/recurso-de-visitas)
- [Notificaciones](https://developers.mercadolibre.com.uy/es_ar/guia-para-producto/productos-recibe-notificaciones)
- [Quick Start y webhooks](https://developers.mercadolibre.com.uy/productos-recibe-notificaciones/primeros-pasos-in-house)
- [Comunicaciones para vendedores e integradores](https://developers.mercadolibre.com.uy/es_ar/inmuebles-consulta-usuarios/conoce-las-novedades-que-reciben-los-vendedores)

## Noticias y novedades

- [Sala de prensa oficial de Mercado Libre](https://news.mercadolibre.com/noticias): anuncios, historias y novedades corporativas.
- [Investor Relations - News & Events](https://investor.mercadolibre.com/news-and-events): resultados y comunicados corporativos.

Al evaluar una noticia, registra por separado fecha de publicación, fecha del acontecimiento y fecha de vigencia. Una noticia corporativa no implica automáticamente un cambio de política o funcionalidad para vendedores. Contrasta siempre los cambios técnicos/comerciales con documentación del producto y del país afectado.

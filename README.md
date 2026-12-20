# Mercado Libre Seller Intelligence

Skill genérica y modular para agentes que trabajan desde la perspectiva del vendedor de Mercado Libre. El paquete proporciona instrucciones, workflows, referencias, memoria persistente, un esquema PostgreSQL inicial, fórmulas reutilizables y vigilancia mensual de fuentes oficiales.

## Qué incluye

- `SKILL.md`: instrucciones principales del agente.
- `references/`: documentación funcional y fuentes oficiales.
- `workflows/`: procesos repetibles de incorporación, auditoría, metas, publicidad, memoria y mantenimiento.
- `memory/schema.sql`: modelo inicial de persistencia multi-tenant.
- `analytics/`: cálculos de embudo, rentabilidad publicitaria y previsión sencilla.
- `scripts/knowledge_refresh.py`: monitor de cambios en páginas oficiales públicas.
- `.github/workflows/monthly-knowledge-review.yml`: ejecución mensual y PR de evidencia.
- `tests/`: pruebas locales del motor de cálculo y del monitor.

## Instalación

1. Copia la carpeta `mercado-libre-seller-intelligence` al directorio de Skills de tu agente o intégrala en el repositorio de Skills que utilices.
2. Verifica que el agente soporte el formato `SKILL.md` con frontmatter YAML.
3. Lee `SKILL.md` y configura las integraciones backend según `integrations/README.md`.
4. Configura persistencia real con `memory/schema.sql` en PostgreSQL, o adapta los modelos a tu base de datos.
5. Configura GitHub Actions y permisos del repositorio si quieres usar el monitor mensual.

## Importante: lo que este paquete no hace por sí solo

La Skill no contiene credenciales, no autoriza cuentas ni incluye una integración productiva completa con Mercado Libre. Para consultar o modificar una tienda se necesita una aplicación/backend que implemente OAuth, endpoints documentados, almacenamiento seguro de tokens, permisos, colas, webhooks y auditoría.

El monitor mensual descarga páginas públicas y registra huellas de contenido. No interpreta por sí solo cambios funcionales ni modifica automáticamente el conocimiento comercial. El Pull Request de revisión debe ser procesado por un agente con acceso a navegación/fuentes y pruebas, o por un mantenedor.

Las operaciones publicitarias, promociones y publicaciones deben comprobarse en la documentación vigente y en los permisos reales de cada cuenta.

## Ejecutar pruebas locales

Requiere Python 3.11+ y no usa dependencias externas:

```bash
python -m unittest discover -s tests -v
```

## Ejecutar revisión de fuentes manualmente

```bash
python scripts/knowledge_refresh.py --sources knowledge/sources.json
```

El script actualiza `knowledge/source-state.json` y genera un informe en `knowledge/reports/`.

## GitHub Actions

El workflow mensual corre el día 1 a las 10:17 UTC (07:17 en Uruguay, sujeto a cambios de zona horaria) y crea una rama/PR con el informe de detección. También puede ejecutarse manualmente desde Actions.

No fusiona el PR automáticamente. Un agente/mantenedor debe revisar el contenido de las fuentes, actualizar los módulos pertinentes y ejecutar las pruebas antes de aprobar.

## Versionado

Se utiliza SemVer. Consulta `VERSION` y `CHANGELOG.md`.

## Cómo usarla (paso a paso)

Esta skill es el método de trabajo del agente, no una pantalla. Los datos se ven donde tu agente te los entregue: chat, informe, planilla o panel.

1. **Instalala en tu agente.** Copiá la carpeta al directorio de skills de tu agente (Muse, Codex u otro compatible con `SKILL.md`) o cloná este repositorio.
2. **Conectá tu cuenta de Mercado Libre.** Creá tu aplicación en el portal de desarrolladores de Mercado Libre, autorizala con OAuth y guardá los tokens en un almacenamiento seguro. Nunca pegues contraseñas ni Secret Keys en el chat.
3. **Pedile la primera auditoría.** Ejemplo: «Auditá mi tienda de Mercado Libre: ventas, visitas, conversión, reputación y publicaciones por mejorar».
4. **Definí una meta medible.** Ejemplo: «Quiero llegar a 10 ventas este mes sin bajar el margen». La skill calcula visitas necesarias y acciones.
5. **Recibí el informe diario.** Usá `templates/daily-report.md`: pedidos, facturación, visitas, conversión, finanzas, alertas y tres prioridades.
6. **Aprobá cada cambio.** Precios, ofertas y publicidad se proponen primero y se ejecutan solo con tu autorización. Cada experimento queda registrado con fecha y resultado.
7. **Actualizá el conocimiento.** Una vez por mes, revisá cambios de la documentación oficial con el monitor de fuentes y actualizá las referencias.

Sin conexión a la API, la skill igual sirve como método: cargás los datos a mano o por revisión del navegador y el agente analiza con las mismas reglas. Con la API autorizada, los datos entran solos.

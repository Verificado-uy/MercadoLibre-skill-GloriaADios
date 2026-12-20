# Arquitectura de memoria persistente por vendedor

## Dos memorias separadas

### Conocimiento compartido de la Skill

Documentación general de Mercado Libre, referencias, workflows y versiones. Se mantiene en Git y se actualiza con revisión mensual/urgente.

### Memoria privada de cada vendedor

Datos comerciales, campañas, órdenes, productos, metas, análisis y acciones. Se conserva en base de datos privada, fuera de Git.

## Modelo lógico

- Tenant: empresa/organización propietaria del espacio.
- Seller account: cuenta de Mercado Libre conectada, identificada por seller ID y site.
- Snapshot: observación de datos con período, fecha de consulta, fuente y checksum.
- Analysis run: cálculo reproducible con versión de fórmula y snapshot de entrada.
- Goal: objetivo con vigencia y resultados históricos.
- Experiment: hipótesis, modificación, ventana y evaluación.
- Action audit: propuesta, autorización, operación y verificación.
- Sync checkpoint: cursor/fecha/estado por recurso.
- Webhook event: recepción, deduplicación y estado de proceso.

## Continuidad

Al abrir sesión, leer resumen de vendedor, últimos checkpoints, alertas, metas y análisis vigentes. Sincronizar cambios y recalcular solamente dependencias afectadas.

## Reglas de integridad

- `tenant_id` obligatorio en tablas privadas.
- Comprobar que el usuario/agente tenga acceso al tenant antes de toda lectura/escritura.
- No usar seller_id como único mecanismo de autorización.
- Versionar esquemas mediante migraciones.
- Mantener datos históricos append-only donde tenga sentido.
- Las correcciones de datos se registran como nueva versión, no borrando el rastro original.
- Usar transacciones y bloqueo/lease para refresh tokens rotativos y operaciones concurrentes.

## Retención

Definir retención por tipo de información y jurisdicción. Minimizar datos de compradores. Retener registros financieros y auditoría según requisitos legales y de negocio; permitir exportación y eliminación cuando corresponda.

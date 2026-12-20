# Workflow: memoria y análisis incremental

1. Resolver tenant y seller account desde una identidad autenticada; nunca confiar en un ID suministrado sin autorización.
2. Leer perfil, metas activas, alertas, último resumen y checkpoints.
3. Comprobar freshness por recurso.
4. Sincronizar cambios desde cursor/updated timestamp o reconciliar una ventana.
5. Calcular fingerprint de entradas y versión de fórmula.
6. Reutilizar un análisis solo si entradas, período, metodología y versión son compatibles.
7. Recalcular solo métricas dependientes de cambios detectados.
8. Guardar nueva ejecución y snapshots; no sobrescribir historia.
9. Actualizar resumen del vendedor.
10. Registrar pendientes y fecha de próxima sincronización.

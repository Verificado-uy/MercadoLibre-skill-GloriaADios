# Política de retención y privacidad

La implementación debe definir plazos por clase de dato, jurisdicción y finalidad. No existe un plazo universal en esta Skill.

Clases sugeridas:

- Datos agregados de métricas: conservar mientras aporten valor analítico y esté permitido.
- Órdenes/pagos: conservar según obligaciones legales, contables y contractuales del vendedor.
- Datos personales de compradores: minimizar, enmascarar cuando sea posible y eliminar al finalizar la necesidad/obligación.
- Tokens: no duplicar; cifrar y revocar/eliminar al desconectar la cuenta.
- Logs de auditoría: append-only, acceso restringido y retención definida.
- Snapshots: retener por período analítico/estacionalidad, con políticas de purga y backup.

Implementar exportación, eliminación, restauración de backups y registro de solicitudes. Un backup también contiene datos personales; debe tener retención y eliminación controladas.

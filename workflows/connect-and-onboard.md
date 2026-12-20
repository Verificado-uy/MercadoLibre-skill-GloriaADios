# Workflow: conectar y dar de alta un vendedor

1. Confirmar que el backend tiene una aplicación Mercado Libre registrada y un callback OAuth válido.
2. Iniciar OAuth con `state` único, validar callback y PKCE cuando esté configurado.
3. Guardar tokens en almacenamiento cifrado. Serializar renovaciones de refresh token.
4. Consultar perfil para confirmar seller ID, site, país y moneda.
5. Registrar scopes y permisos reales.
6. Crear seller account en memoria persistente.
7. Ejecutar auditoría de lectura, empezando por perfil, publicaciones, órdenes, visitas y stock disponibles.
8. Recuperar campañas/promociones solo si los permisos y endpoints están disponibles.
9. Guardar primer snapshot, checkpoints y línea base.
10. Emitir un informe de permisos faltantes, cobertura temporal y limitaciones.
11. Mantener la cuenta en READ_ONLY hasta que el propietario configure límites y modo de operación.

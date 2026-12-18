# SportHub: estado del proyecto

Última actualización: 18/12/2026

## Fase actual
Fase 1: fundamentos y herramientas (en curso, empezando por SQL y Docker). La Fase 0 quedó cerrada.

## Objetivo actual
Resolver RN2 (evitar reservas duplicadas solo entre reservas activas en MySQL), completar los casos de uso y reforzar JavaScript antes de arrancar el backend (Fase 2).

## Definición del producto (provisoria)
Aplicación web para consultar disponibilidad y reservar canchas, y para que un administrador gestione las instalaciones y reservas, sin superposiciones.

## Decisiones tomadas
| Decisión | Motivo |
|---|---|
| Un solo complejo | Permisos y datos más simples |
| Actores: visitante, cliente, administrador | Alcanza para aprender autenticación y autorización |
| Pago simulado | Permite practicar estados sin dinero real |
| Turnos fijos de 1 hora | Evita cruces parciales de horarios |
| Flask en capas (routes, controllers, validators, services, repositories, models) | Consolidar lo aprendido |
| SQL sin ORM (recomendación a confirmar) | Practicar consultas y transacciones |
| Frontend en JS vanilla, React más adelante | Afianzar JavaScript primero |
| Web responsive | Usable desde el celular |
| Un solo repositorio (backend, frontend, database y docs juntos) | Más simple de manejar |
| Entorno: Windows con WSL2 (Ubuntu), VS Code y Docker Desktop | Es lo más práctico para Docker |
| MySQL 8.4 en contenedor (`sporthub-db`, volumen `sporthub_data`) | Practicar Docker y no depender de una instalación local |
| Credenciales en `.env` (fuera de Git) | RNF2 |
| El plazo de 15 minutos lo calcula el backend (no un DEFAULT en la base) | Es una regla de negocio configurable |
| Precios en `DECIMAL(10,2)` | Evita errores de redondeo de FLOAT |
| MySQL trabaja en hora UTC | Importa para vencimientos: decide la hora del servidor |
| Restricciones en la base (UNIQUE, CHECK, FOREIGN KEY) | La base se defiende aunque el backend falle |

## Reglas de negocio
- RN1: una reserva pendiente vence a los 15 minutos. Vencida, no se puede pagar y no ocupa el horario. Decide la hora del servidor.
- RN2: no puede haber dos reservas activas para la misma cancha, fecha y hora.
- RN3: un cliente solo puede cancelar sus propias reservas. El administrador puede cancelar cualquiera.
- RN4: al desactivar una cancha con reservas futuras, se le muestran al administrador y, si confirma, se desactiva la cancha y se cancelan todas en una sola transacción.
- RN5: canchas y cuentas no se borran, se desactivan o bloquean para conservar el historial.
- RN6: un cliente puede cancelar hasta 2 horas antes del turno. Después, solo el administrador.
- RN7: se puede reservar con hasta 7 días de anticipación (valor configurable).
- RN8: la contraseña tiene al menos 8 caracteres y el email es único.

## Requisitos funcionales
- RF1: ver canchas y disponibilidad por fecha.
- RF2: registrarse, iniciar y cerrar sesión.
- RF3: reservar un turno libre.
- RF4: pagar (simulado) una reserva pendiente.
- RF5: ver las reservas propias.
- RF6: cancelar una reserva propia.
- RF7: el administrador crea, edita y desactiva canchas.
- RF8: el administrador ve y cancela cualquier reserva.
- RF9: el administrador bloquea cuentas.

## Requisitos no funcionales
- RNF1: las contraseñas se guardan hasheadas.
- RNF2: las credenciales van en variables de entorno, fuera de GitHub.
- RNF3: el backend valida la sesión y los permisos.
- RNF4: no puede haber reservas duplicadas, aun con pedidos simultáneos.
- RNF5: se usa bien desde el celular (desde 360 px de ancho).
- RNF6: el proyecto se levanta con `docker compose up` (con su `.env`).
- RNF7: los horarios disponibles se muestran en menos de 4 segundos.

## Alcance del MVP
- Visitante: ver canchas y disponibilidad (sin datos de quién reservó), ver dirección y teléfono, registrarse.
- Cliente: iniciar y cerrar sesión, reservar, pagar (simulado), ver sus reservas, cancelarlas.
- Administrador: crear, editar y desactivar canchas, ver y cancelar reservas, bloquear cuentas.

## Casos de uso
### CU1: reservar un turno (cliente con sesión iniciada)
1. Elige el tipo de cancha.
2. Elige cancha y día.
3. Ve los horarios libres y ocupados.
4. Elige un horario libre y confirma.
5. El sistema crea la reserva como `pendiente` (15 minutos para pagar).
6. El cliente paga (simulado).
7. La reserva pasa a `confirmada`.

Alternativas: sin horarios libres (elige otro día o cancha); el horario se ocupó justo antes (se avisa, RN2); pasan 15 minutos sin pagar (la reserva vence, RN1).

## Modelo de datos (implementado y probado en `database/schema.sql`)
Tres tablas: `usuarios`, `canchas`, `reservas`. No hay tabla de horarios (fecha y hora_inicio van en la reserva) ni de pagos (el pago simulado es un estado de la reserva).

### usuarios
id (PK, auto increment), nombre, email (UNIQUE), password_hash, rol (cliente o administrador), activo (para bloquear), creado_en.

La reserva guarda `usuario_id` (clave foránea).

### canchas
id (PK, auto increment), nombre, tipo (futbol11, tenis, padel...), precio_hora (cada cancha tiene el suyo), activa (verdadero o falso, para desactivarla).

### reservas
id (PK, auto increment), usuario_id (FK), cancha_id (FK), fecha, hora_inicio, estado (pendiente, confirmada, cancelada, vencida), vence_en, precio (copia del precio_hora al reservar, para que el historial no cambie), creado_en.

Restricciones implementadas: `usuarios.email` UNIQUE; `canchas.nombre` UNIQUE y `precio_hora >= 0`; `reservas.estado` limitado a pendiente, confirmada, cancelada o vencida; `reservas.precio >= 0`; claves foráneas de reservas hacia usuarios y canchas. `vence_en` es NOT NULL y sin DEFAULT: lo informa el backend. Probado a mano: UNIQUE, CHECK y FOREIGN KEY rechazan datos inválidos.

Pendiente de resolver (RN2): una restricción UNIQUE simple sobre (cancha_id, fecha, hora_inicio) impediría volver a reservar un turno cancelado o vencido. Hay que evitar duplicados solo entre reservas activas.

Diagrama entidad-relación: `docs/diagrams/der.png` (fuente `der.mmd`).

## Completado
- Problema y definición inicial
- Actores
- Decisiones de pago y horarios
- Alcance del MVP
- Requisitos funcionales y no funcionales
- Caso de uso principal (reservar)
- Modelo de datos y diagrama entidad-relación
- Repositorio en GitHub (ramas `main` y `develop`)
- Diagnóstico de conocimientos: SQL 3/3, HTTP 2/2, Docker 1/2 (fallo: volúmenes), JavaScript 0/3 (let/const, fetch y promesas, == contra ===)
- Docker funcionando en WSL (hello-world) y MySQL corriendo en contenedor
- `schema.sql` con las tres tablas, ejecutado y probado
- Primer ciclo completo de Git: rama `feature/schema-sql`, commits, push, Pull Request #1 mergeado en `develop` (y `.gitkeep` de database eliminado)
- Experimentos prácticos de Docker (contenedores descartables, puertos `AFUERA:ADENTRO`, volúmenes persistentes)
- Docker Compose para MySQL (`docker-compose.yml`, servicio `sporthub-db`, volumen `sporthub_data`) probado con `docker compose up -d` y tablas verificadas
- `.env.example` alineado con las variables `MYSQL_*` del contenedor (manteniendo la sección de Flask para Fase 2)
- Segundo ciclo completo de Git: rama `feature/docker-compose`, Git Credential Manager configurado en WSL, Pull Request #2 mergeado en `develop` y ramas `feature/*` ya mergeadas limpiadas
- `PROJECT_STATE.md` movido de `docs/diagrams/` a `docs/` y actualizado en `develop`

## Pendiente
- Resolver RN2 (reservas duplicadas solo entre reservas activas)
- Resto de los casos de uso y diagrama de arquitectura
- Reforzar JavaScript (mini clase con los tres puntos del diagnóstico)
- Más adelante: `venv` de Python al empezar el backend (Fase 2)

## Backlog (después del MVP)
Menú del buffet y compras, quejas y consultas, estadísticas, estacionamiento, alquiler de pelotas (ver si vale la pena el control de stock), PWA, recuperar contraseña por mail, passkeys (huella o rostro), login con QR, QR de reserva, pasarela en modo de prueba, penalización por cancelación tardía (a charlar), HTTPS al desplegar.

## Metas de aprendizaje (no son compromisos, entran cuando lo anterior esté entendido)
- Pytest: tests puntuales desde la Fase 2 (por ejemplo reservas simultáneas) y tests completos en la Fase 6.
- HTTP (métodos, códigos de estado, headers): Fase 2, con la API REST.
- Puertos y sockets: Fase 4, con Docker. WebSockets para actualizar la disponibilidad en vivo, en el backlog.
- DNS, HTTPS, nginx como proxy y hosting: Fase 6, al publicar (ahora sí quiere publicarlo).
- TypeScript: después de afianzar JavaScript, antes o junto con React.

## Problemas y riesgos
- Concurrencia en reservas: practicar transacciones y bloqueos (fue una dificultad en un proyecto anterior).
- Ejecutar SQL a mano con `docker exec` resultó pesado y confuso: más adelante se simplifica con Docker Compose y con el backend haciendo las consultas.
- Al pegar comandos, cuidar no pegarlos dos veces seguidos (ya pasó dos veces).

## Próximo paso
Resolver RN2 en `database/schema.sql`, completar el resto de los casos de uso y diagrama de arquitectura, reforzar JavaScript en dosis cortas y empezar el backend en Flask (Fase 2).

## Cómo aprende mejor
Responde bien a pasos chicos, uno por vez, con ejemplos para probar y poca teoría suelta. Si se le pasan muchos comandos juntos se confunde. Le gusta predecir el resultado y comprobarlo. Con la sintaxis nueva (por ejemplo YAML) conviene darle la estructura armada y explicar qué significa cada línea.

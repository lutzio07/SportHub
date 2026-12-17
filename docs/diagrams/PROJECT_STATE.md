# SportHub: estado del proyecto

Última actualización: 17/12/2026

## Fase actual
Fase 0: análisis y planificación.

## Objetivo actual
Definir las reglas de negocio y los requisitos.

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

## Reglas de negocio
- RN1: una reserva pendiente vence a los 15 minutos. Vencida, no se puede pagar y no ocupa el horario. Decide la hora del servidor.
- RN2: no puede haber dos reservas activas para la misma cancha, fecha y hora.
- RN3: un cliente solo puede cancelar sus propias reservas. El administrador puede cancelar cualquiera.
- RN4: al desactivar una cancha con reservas futuras, se le muestran al administrador y, si confirma, se desactiva la cancha y se cancelan todas en una sola transacción.
- RN5: canchas y cuentas no se borran, se desactivan o bloquean para conservar el historial.

## Alcance del MVP
- Visitante: ver canchas y disponibilidad (sin datos de quién reservó), ver dirección y teléfono, registrarse.
- Cliente: iniciar y cerrar sesión, reservar, pagar (simulado), ver sus reservas, cancelarlas.
- Administrador: crear, editar y desactivar canchas, ver y cancelar reservas, bloquear cuentas.

## Completado
- Problema y definición inicial
- Actores
- Decisiones de pago y horarios
- Alcance del MVP

## Pendiente
- Requisitos funcionales y no funcionales
- Casos de uso
- Modelo entidad-relación y arquitectura
- Repositorio en GitHub

## Backlog (después del MVP)
Menú del buffet y compras, quejas y consultas, estadísticas, estacionamiento, PWA, recuperar contraseña por mail, passkeys (huella o rostro), login con QR, QR de reserva, pasarela en modo de prueba, HTTPS al desplegar.

## Problemas y riesgos
- Concurrencia en reservas: practicar transacciones y bloqueos (fue una dificultad en un proyecto anterior).

## Próximo paso
Definir las reglas de cancelación del cliente y redactar los requisitos.
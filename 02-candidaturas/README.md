# Candidaturas · búsqueda de empleo asistida

<img src="portada.png" alt="Ilustración conceptual de filtrado y revisión de ofertas" width="900">

*Ilustración conceptual generada con IA.*

## El proyecto

Este flujo adapta el marco abierto [AI Job Search](https://github.com/ai-job-search-dev/ai-job-search) de Mads Lorentzen a una búsqueda de empleo en España. El marco emplea agentes de IA para evaluar ofertas frente a un perfil y preparar borradores de candidatura. La adaptación añade una matriz de consultas y comprobaciones de cobertura.

## Qué hace

- Busca mediante una matriz documentada de **22 términos** relacionados con los puestos objetivo.
- Consulta el adaptador de Freehire como fuente agregadora, con alcance España y una opción remota global. Cada consulta debe confirmar ubicación, fecha y condiciones.
- Agrupa apariciones de una misma oferta y conserva su procedencia.
- Registra errores, límites de paginación y resultados que no se pueden validar.
- Prepara información para que una persona revise el encaje y decida si presenta la candidatura.

## Recorrido del trabajo

![Flujo de búsqueda y revisión](flujo.svg)

## Demostración pública

La matriz usa un proveedor simulado. No consulta portales, no invoca un modelo y no envía candidaturas. Incluye pruebas para duplicados, URLs inválidas y páginas incompletas.

~~~sh
node 02-candidaturas/matriz.mjs --demo
node --test 02-candidaturas/matriz.test.mjs
~~~

La demostración permite examinar la parte determinista del proceso. Un borrador o una oferta localizada no acreditan un envío. La confirmación se comprueba en el destino.

## Uso de IA y atribución

La IA participa en la evaluación y redacción del flujo original. La persona comprueba requisitos y decide qué enviar. El código de base conserva su aviso de licencia MIT en [LICENSE-base.txt](LICENSE-base.txt). No se publican CV, cartas, cuentas ni registros de candidaturas reales.


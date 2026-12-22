# Candidaturas · búsqueda asistida

## Proyecto original

La instalación local adapta el marco abierto [AI Job Search](https://github.com/ai-job-search-dev/ai-job-search), de Mads Lorentzen, para una búsqueda de empleo en España. El marco usa agentes de IA para leer ofertas, contrastarlas con el perfil y preparar borradores. El código local añade una matriz de consultas, comprobación de fuentes disponibles y registro de resultados.

La matriz documentada usa 22 términos. El adaptador de Freehire es una sola fuente agregadora y puede consultar España y, opcionalmente, remoto global. Sus resultados requieren verificar ubicación, fechas y condiciones. Una ruta configurada no equivale a una fuente consultada. Un borrador tampoco equivale a una solicitud enviada.

## Demostración

La matriz incluida adapta funciones del código local. El proveedor es simulado y no accede a portales ni envía solicitudes. Conserva las apariciones de una misma oferta, separa fechas sin verificar y registra errores o límites de paginación.

Las filas con URL inválida se contabilizan en `invalidRows` y la búsqueda queda incompleta. Si el proveedor comunica un total, una página corta con filas pendientes o un cambio de total también impiden marcarla como completa. Sin total, una página corta se interpreta como fin de resultados.

~~~sh
node 02-candidaturas/matriz.mjs --demo
node --test 02-candidaturas/matriz.test.mjs
~~~

El modelo del proyecto original participa en la evaluación y redacción. Esta demostración cubre la parte determinista de la búsqueda y no invoca un modelo. Los datos son ficticios.

## Atribución y revisión

El marco de origen se distribuye bajo licencia MIT. Se conserva el aviso en LICENSE-base.txt. El código de la matriz local se ha reducido y adaptado para pruebas sin conexión. No se incluyen perfiles, CV, cartas, cuentas ni registros de candidaturas reales.

La persona revisa los hechos y las condiciones antes de presentar una candidatura. El estado de envío se confirma en el destino.


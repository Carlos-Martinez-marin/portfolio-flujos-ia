![Flujos de trabajo con IA](cabecera.svg)

[![Pruebas automáticas](https://github.com/Carlos-Martinez-marin/portfolio-flujos-ia/actions/workflows/tests.yml/badge.svg)](https://github.com/Carlos-Martinez-marin/portfolio-flujos-ia/actions/workflows/tests.yml)

# Portfolio de flujos de trabajo con IA

Tres casos de trabajo asistido por IA. Cada caso explica el proyecto original, las decisiones humanas, las comprobaciones y una demostración reducida que puede ejecutarse con datos sintéticos.

| Caso | Trabajo documentado | Demostración |
|---|---|---|
| [Ragnarok](01-ragnarok/README.md) | Revisión de catálogos y entregas de una aplicación de escritorio y móvil | Comparación de registros y verificación de huellas |
| [Candidaturas](02-candidaturas/README.md) | Búsqueda asistida, cobertura de consultas y deduplicación | Matriz de búsqueda con proveedor simulado |
| [NEXUS](03-nexus/README.md) | Academia en Obsidian, puente de trabajo con IA y sincronización | Auditoría local de enlaces y cálculo de repasos |

## Cómo comprobarlo

Requiere Python 3.10 o posterior y Node.js 20 o posterior. No hay dependencias externas.

~~~sh
python -B 01-ragnarok/qa_entrega.py --demo
python -B -m unittest discover -s 01-ragnarok -p "test_*.py" -v
node 02-candidaturas/matriz.mjs --demo
node --test 02-candidaturas/matriz.test.mjs
python -B 03-nexus/boveda.py --demo
python -B -m unittest discover -s 03-nexus -p "test_*.py" -v
~~~

## Alcance y autoría

Estos ejemplos son adaptaciones reducidas preparadas con asistencia de IA a partir de proyectos locales. Los datos de demostración son ficticios. El código de cada caso permite comprobar una parte de la metodología y no sustituye los sistemas originales.

Los proyectos originales incluyen trabajo propio, asistencia de IA y, en el buscador, un marco abierto de terceros. Las atribuciones se detallan en cada caso. No se publican credenciales, datos de candidaturas, notas personales, claves de firma ni catálogos de terceros.

La revisión humana sigue siendo necesaria para aceptar cambios, enviar candidaturas y decidir qué se publica. No se presenta la ejecución de estas demos como experiencia laboral.


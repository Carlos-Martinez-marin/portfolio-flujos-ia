# NEXUS · academia de ciberseguridad en Obsidian

<img src="portada.png" alt="Ilustración conceptual de notas enlazadas y sincronización" width="900">

*Ilustración conceptual generada con IA.*

## El proyecto

NEXUS es una bóveda de Obsidian para estudiar ciberseguridad, organizar prácticas y preparar el portfolio. Reúne notas Markdown enlazadas, rutas de estudio, repasos, plantillas y registros de evaluación. ChatGPT Work puede trabajar con la carpeta local cuando se le concede acceso.

## Funciones

- **Estudio** · portada, rutas por materias, notas enlazadas, prácticas y referencias.
- **Seguimiento** · plantillas, registro de errores y repasos, y paneles basados en propiedades de las notas.
- **Puente de trabajo con IA** · prepara contexto seleccionado y permite archivar una respuesta revisada. La consola local no es un modelo.
- **PC y tablet** · Syncthing sincroniza la carpeta autorizada entre Windows y Android. Una prueba documentada comprobó el envío de una nota a la tablet y una edición de vuelta al PC.
- **Control de datos** · la bóveda y las notas personales permanecen fuera del repositorio público. La configuración de dispositivos y carpetas se realiza por separado.

## Estructura y sincronización

![Esquema de notas, revisión y sincronización](flujo.svg)

![Maqueta de estudio con notas ficticias](vista-estudio.svg)

La vista es una maqueta ilustrativa de la navegación. No es una captura de Obsidian.

## Demostración pública

Las herramientas incluidas trabajan con ejemplos sintéticos. Permiten revisar enlaces, calcular repasos y preparar o archivar contexto de forma explícita.

~~~sh
python -B 03-nexus/boveda.py --demo
python -B 03-nexus/puente.py --demo
python -B -m unittest discover -s 03-nexus -p "test_*.py" -v
~~~

Para revisar enlaces de una carpeta autorizada se puede utilizar el parámetro --ruta. La detección es aproximada y no sustituye la resolución completa de Obsidian.

## Uso de IA y límites

Work sirve de apoyo docente y de edición con acceso autorizado. La persona revisa lo que se incorpora a la bóveda. La demostración no llama a modelos ni a Syncthing y no demuestra una conexión actual. La bóveda original y los datos de dispositivos quedan fuera de esta publicación.


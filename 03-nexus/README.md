# NEXUS · academia y sincronización

## Proyecto original

NEXUS es una bóveda de Obsidian para organizar estudio de ciberseguridad, prácticas, repasos y portfolio. ChatGPT Work puede trabajar con los archivos locales cuando tiene acceso autorizado. Un puente prepara instrucciones de contexto y archiva respuestas revisadas. La consola local no es un modelo de IA.

Syncthing se utilizó para sincronizar archivos entre PC y Android. El registro técnico de principios de diciembre documenta una nota enviada a la tablet, una edición de vuelta al PC y la apertura de la bóveda en Obsidian en Android. Esta demo no repite esa prueba ni certifica una conexión actual o fuera de la red.

## Demostración

boveda.py conserva funciones reducidas de la auditoría local de NEXUS para revisar enlaces y calcular repasos. puente.py adapta el intercambio de contexto y el archivado explícito a notas sintéticas. Los ensayos crean carpetas temporales. No llaman a modelos ni a servicios de red.

~~~sh
python -B 03-nexus/boveda.py --demo
python -B 03-nexus/puente.py --demo
python -B -m unittest discover -s 03-nexus -p "test_*.py" -v
~~~

Para auditar enlaces de una carpeta propia sin modificarla, utiliza --ruta CARPETA. La detección de enlaces es una aproximación y no sustituye la resolución completa de Obsidian.

## Revisión y privacidad

La persona selecciona la nota y revisa la respuesta antes de archivarla. Los archivos sincronizados pueden contener información privada. stignore-ejemplo.txt es una muestra para revisar, no una política completa de seguridad. La identificación de dispositivos y la autorización de carpetas deben configurarse por separado. No se publica la bóveda original ni datos de los dispositivos.


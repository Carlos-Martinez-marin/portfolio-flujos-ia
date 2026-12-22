# Ragnarok · gestión de listas y actualizaciones

<img src="portada.png" alt="Ilustración conceptual de una aplicación de listas para PC y móvil" width="900">

*Ilustración conceptual generada con IA. La imagen no reproduce la interfaz real.*

## El proyecto

Ragnarok es una aplicación para gestionar listas de ejército de Warhammer 40K en PC y Android. Parte del motor de New Recruit e incorpora una interfaz adaptada, catálogos, herramientas de actualización y sincronización de listas con Dropbox.

El inventario local de la copia examinada contiene **46 catálogos JSON y 102.391 identificadores distintos** en sus estructuras anidadas. El recuento incluye distintos tipos de objeto y referencias, por lo que no equivale al número de unidades jugables. El inventario público permite repetir el cálculo sobre una carpeta autorizada sin mostrar su contenido.

## Funciones

- **Listas de ejército** · creación y organización por facción, carpetas e importación de listas mediante el motor de base.
- **Catálogos y capas de datos** · MFM y Faction Packs mantienen generaciones separadas. Las propuestas se contrastan con sus fuentes y se ensayan antes de activar cambios.
- **Reglas oficiales** · biblioteca consultable por título o texto y referencias organizadas. La actualización registra versiones y bloquea cambios ambiguos para revisión.
- **Sincronización con Dropbox** · intercambia listas mediante identificadores estables. Compara el estado local, el remoto y la base conocida, conserva borrados explícitos y permite resolver conflictos.
- **Canal de actualizaciones** · el diseño usa publicaciones de GitHub, manifiestos, firma digital y huellas SHA-256. En QA, el cliente admite un token de lectura limitado al repositorio, protegido por el almacén del sistema y con caducidad local. Los tokens y claves privadas quedan fuera del repositorio.
- **Recuperación** · se conservan generaciones anteriores y se comprueba la compatibilidad antes de restaurar o activar una capa.

![Maqueta de un gestor de listas con datos ficticios](vista-listas.svg)

La vista es una maqueta ilustrativa. No reproduce la interfaz real.

## Cómo se relacionan los componentes

![Esquema de actualización y sincronización](arquitectura.svg)

La sincronización de listas es independiente de los catálogos. El canal de publicación y sus pruebas QA tienen alcances propios. Una prueba de transporte no acredita por sí sola una publicación estable de ambos clientes.

## Trabajo asistido por IA

La IA ayudó a comparar fuentes y catálogos, revisar discrepancias, preparar pruebas y documentar entregas. Las decisiones sobre cambios ambiguos y la activación de una generación necesitan revisión. El sistema original conserva evidencias y huellas de las generaciones examinadas.

### Decisiones documentadas

El trabajo con IA incluyó plantear alternativas, contrastar resultados y revisar cambios. Las decisiones de aplicación y publicación quedaron sujetas a revisión humana.

- **Restricciones y valores condicionados.** Se contrastaron costes base, modificadores y condiciones de composición con sus fuentes. Una diferencia ambigua debía revisarse antes de activar la generación. La demostración pública compara catálogos sintéticos por identificador.
- **Sincronización de listas.** Se evaluaron alternativas de almacenamiento y se eligió Dropbox. El diseño compara el estado local, el remoto y la base conocida, conserva borrados explícitos y contempla conflictos. El código público no incluye las cuentas ni el sincronizador completo.
- **Actualizaciones.** Se separaron las pruebas del canal estable. Un preflight histórico verificó formato, firma y huellas de contenedores temporales sobre la base existente. La aplicación y la reversión en dispositivos quedaron pendientes en esa prueba. La demostración pública verifica huellas, sin firmar ni publicar.

## Demostraciones públicas

Las herramientas siguientes usan datos ficticios o leen únicamente la estructura de una carpeta indicada. No incluyen catálogos, credenciales, listas personales ni el código completo de la aplicación.

~~~sh
python -B 01-ragnarok/qa_entrega.py --demo
python -B 01-ragnarok/inventario.py --demo
python -B -m unittest discover -s 01-ragnarok -p "test_*.py" -v
~~~

Para contar la estructura de una carpeta propia de catálogos JSON

~~~sh
python -B 01-ragnarok/inventario.py --ruta CARPETA
~~~

El verificador de entregas compara catálogos sintéticos y comprueba archivos frente a un manifiesto SHA-256. La demostración no firma ni publica paquetes. Para la aplicación original, las comprobaciones dependen de la generación, plataforma y evidencia disponible.

## Límites

Las marcas Warhammer 40K y New Recruit pertenecen a sus titulares. Este proyecto es independiente. No se distribuye contenido de terceros sin autorización. Las pruebas públicas ilustran partes del método y no acreditan el funcionamiento integral en producción.


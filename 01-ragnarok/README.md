# Ragnarok · control de entregas

## Proyecto original

Ragnarok es una aplicación de gestión para PC y Android con actualizaciones de datos. El trabajo asistido por IA incluyó cotejar cambios con las fuentes, registrar discrepancias, probar candidatos y revisar la integridad de paquetes antes de publicarlos.

En un informe local de diciembre de 2026 se registraron 46 catálogos válidos y 454 cambios cotejados sin diferencias. El mismo informe conservó 34 elementos pendientes de revisión. Son resultados históricos documentados. No se vuelven a verificar aquí y no acreditan una publicación final.

## Qué hace la demostración

El módulo compara dos catálogos sintéticos por identificador y verifica las huellas SHA-256 de los archivos declarados en un manifiesto. Detecta archivos ausentes, adicionales y alterados. El ejemplo no firma ni publica paquetes y no contiene datos del juego.

~~~sh
python -B 01-ragnarok/qa_entrega.py --demo
python -B -m unittest discover -s 01-ragnarok -p "test_*.py" -v
~~~

También admite una carpeta y un manifiesto JSON propios mediante --verificar CARPETA MANIFIESTO. El manifiesto debe estar fuera de la carpeta verificada y contener una lista "archivos" con "ruta" y "sha256".

## Uso de IA y revisión

La IA ayudó a preparar comparaciones, analizar discrepancias y documentar pruebas. La decisión de publicar quedó condicionada a la revisión de evidencias y a la firma del sistema original. Esta demo no implementa esa firma ni acredita la validez de una entrega real.


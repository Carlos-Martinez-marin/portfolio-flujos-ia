![Flujos de trabajo con IA](cabecera.svg)

[![Pruebas automáticas](https://github.com/Carlos-Martinez-marin/portfolio-flujos-ia/actions/workflows/tests.yml/badge.svg)](https://github.com/Carlos-Martinez-marin/portfolio-flujos-ia/actions/workflows/tests.yml)

# Proyectos con IA

Tres proyectos de software y organización del trabajo. Cada página presenta el problema, las funciones del proyecto original, las decisiones de revisión y una demostración reducida que se puede ejecutar.

<table>
<tr>
<td width="33%"><a href="01-ragnarok/README.md"><img src="01-ragnarok/portada.png" alt="Ilustración conceptual de Ragnarok"></a></td>
<td width="33%"><a href="02-candidaturas/README.md"><img src="02-candidaturas/portada.png" alt="Ilustración conceptual de búsqueda de empleo"></a></td>
<td width="33%"><a href="03-nexus/README.md"><img src="03-nexus/portada.png" alt="Ilustración conceptual de NEXUS"></a></td>
</tr>
<tr>
<td><strong><a href="01-ragnarok/README.md">Ragnarok</a></strong><br>Gestión de listas de Warhammer 40K, catálogos y actualizaciones para PC y Android.</td>
<td><strong><a href="02-candidaturas/README.md">Candidaturas</a></strong><br>Búsqueda asistida de ofertas, cobertura de consultas y revisión humana.</td>
<td><strong><a href="03-nexus/README.md">NEXUS</a></strong><br>Academia de ciberseguridad en Obsidian, puente de IA y sincronización con tablet.</td>
</tr>
</table>

Las portadas son ilustraciones conceptuales generadas con IA. Las páginas distinguen los sistemas originales de las demostraciones públicas.

## Ejecutar las demostraciones

Requiere Python 3.10 o posterior y Node.js 20 o posterior. Las demostraciones usan datos ficticios y no necesitan cuentas externas.

~~~sh
python -B 01-ragnarok/qa_entrega.py --demo
python -B 01-ragnarok/inventario.py --demo
python -B -m unittest discover -s 01-ragnarok -p "test_*.py" -v
node 02-candidaturas/matriz.mjs --demo
node --test 02-candidaturas/matriz.test.mjs
python -B 03-nexus/boveda.py --demo
python -B 03-nexus/puente.py --demo
python -B -m unittest discover -s 03-nexus -p "test_*.py" -v
~~~

## Autoría y privacidad

Los proyectos combinan trabajo propio y asistencia de IA. La búsqueda de empleo adapta un marco abierto de terceros, identificado en su página. Los ejemplos públicos cubren partes concretas de los originales. Se excluyen credenciales, listas personales, notas privadas y catálogos de terceros. Las decisiones de publicación y de envío de candidaturas requieren revisión humana.


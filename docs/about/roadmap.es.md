# Hoja de ruta

Honesta sobre qué está hecho, qué viene después y qué es aspiracional.

## Ahora — cimientos

Poner convenciones y tooling en su sitio antes de que crezcan los datos.

- [x] Sitio de documentación con MkDocs + Material
- [x] Convenciones escritas: nombres, niveles administrativos, esquema de
      propiedades, CRS, planetario
- [x] Política de licencias y lista de fuentes aprobadas
- [x] Política de fronteras disputadas
- [x] Generador de catálogo conectado a los manifiestos
- [x] CI que construye y despliega el sitio
- [x] Pipeline de ingesta: descarga, normaliza, simplifica, parte, manifiesto y preview
- [x] Chile desde la DPA 2023 de IDE Chile — ADM1, ADM2 y ADM3
- [x] Generación de previews y mapas interactivos
- [x] Workflow de validación de datos con lista blanca de licencias

## Hecho — América

**55 territorios, 95 datasets, 16.195 features.** Contornos de país desde
Natural Earth; primer nivel y tier municipal desde geoBoundaries, solo con
licencias permisivas; Chile desde IDE Chile.

Dos de los 57 territorios UN M49 no publican nada: **Bonaire, San Eustaquio y
Saba** y la **Isla Bouvet** no están en Natural Earth bajo sus códigos ISO y no
tienen datos de subdivisiones con licencia permisiva.

### Huecos de cobertura

**Quince países no tienen aquí divisiones de primer nivel** porque su ADM1 en
geoBoundaries es copyleft — ODbL en Colombia, Costa Rica, Cuba, Guatemala,
Guyana, Honduras, Haití, Nicaragua, Panamá, Surinam, Trinidad y Tobago, Uruguay
y San Vicente y las Granadinas; CC-BY-SA en Granada y Groenlandia. Varios sí
tienen un tier municipal con licencia permisiva, así que aparecen en el catálogo
con ADM2 y sin ADM1 por encima.

Cerrar un hueco significa encontrar un SDI nacional o una publicación de HDX con
términos permisivos — no relajar la regla. Ver
[Fuentes aprobadas](../contributing/sources.md).

Pendiente en este continente:

- [ ] Los distritos de Perú — geoBoundaries se detiene en sus 196 provincias
- [ ] Verificar los conteos sospechosos antes de confiar en ellos: Jamaica ADM2
      (827 frente a 14 parroquias) y Santa Lucía ADM2 (547 frente a 10
      distritos) parecen mal asignados y se dejaron fuera; los ADM1/ADM2 de
      Bahamas (32/34) son casi idénticos
- [ ] Guadalupe, Martinica, Guayana Francesa e Islas Vírgenes de EE.UU. tienen
      tier municipal pero no ADM1 aguas arriba, así que no se pueden partir
- [ ] Traducir al español las páginas generadas del catálogo

## Hecho — Europa

**51 territorios, 97 datasets, 59.265 features.** El mismo pipeline y las
mismas fuentes que en América: contornos desde Natural Earth, primer nivel y
tier municipal desde geoBoundaries, solo con licencias permisivas.
geoBoundaries se lee ahora desde un commit fijado de su repositorio en vez de
su API, así que una reconstrucción descarga exactamente los mismos archivos.

Tres licencias que solo exigen atribución entraron en la lista blanca, para
datos nacionales que geoBoundaries redistribuye: la Open Government Licence
v3.0 del Reino Unido, la Data licence Germany – attribution – 2.0 de Alemania
y la Open Data Commons Attribution 1.0 (las comunas de Francia). Las 35.010
comunas francesas añaden además un quinto nivel, ADM5, al contrato.

Diecisiete países tienen primer nivel y tier municipal: Bélgica, Bulgaria,
Bosnia y Herzegovina, Bielorrusia, Alemania, Dinamarca, España, Francia, el
Reino Unido, Grecia, Irlanda, Italia, Macedonia del Norte, los Países Bajos,
Noruega, Rumanía y Suecia. Kosovo se publica como `XKX`, un código de usuario,
con la disputa explicada en su manifiesto — ver
[Fronteras disputadas](disputed-boundaries.md). **Svalbard y Jan Mayen** no
publica nada: Natural Earth dibuja ambos dentro del contorno de Noruega.

### Huecos de cobertura

**Diecinueve países no tienen aquí divisiones de primer nivel.** Su ADM1 en
geoBoundaries es ODbL (Estonia, Finlandia, Croacia, Islandia, Liechtenstein,
Lituania, Luxemburgo, Mónaco, Montenegro, Polonia, Portugal, Rusia, San
Marino, Serbia, Eslovaquia, Ucrania), CC-BY-SA (Austria, Kosovo) o está bajo
la licencia propia de swisstopo, que no está en la lista blanca (Suiza).
Islandia, Luxemburgo, Portugal y Ucrania tienen un tier municipal con licencia
permisiva, publicado sin ADM1 por encima. Åland, las Islas Feroe, Guernsey,
Gibraltar, la Isla de Man, Jersey y la Ciudad del Vaticano no tienen nada por
debajo del contorno en origen.

**Diecisiete países no tienen aquí tier municipal** porque es copyleft o
tiene una licencia fuera de la lista blanca: Austria, Suiza, Chequia,
Estonia, Finlandia, Croacia, Hungría, Lituania, Polonia, Rusia, Serbia,
Eslovaquia, Eslovenia y Kosovo, más Liechtenstein, Montenegro y San Marino,
cuyos municipios son su primer nivel. Chequia, Hungría y Eslovenia sí publican
su primer nivel. Los 61 municipios de Albania y las comunas de Moldavia no
están en geoBoundaries.

Pendiente en este continente:

- [x] Niveles intermedios (v1.4.0): los 96 départements y 320 arrondissements de Francia, las 20
      regiones y 107 provincias de Italia, las 38 regiones administrativas de
      Alemania, los 77 distritos de Chequia, los 43 arrondissements de
      Bélgica y los segundos niveles de Grecia (14 unidades) y de Bosnia y
      Herzegovina (12)
- [ ] Niveles intermedios con licencia copyleft o poco clara: los cantones de
      Francia, las provincias de España, Austria, Suiza, Polonia, Hungría,
      Eslovaquia, Finlandia, el ADM2 de Bélgica y Luxemburgo
- [ ] Los municipios de Alemania (Gemeinden) — no están en geoBoundaries; el
      tier publicado son los 401 distritos
- [ ] Vigencias más recientes donde ha habido reformas: las fusiones de
      Bélgica de 2019, las reformas de Noruega de 2020 y 2024, los raiones de
      Ucrania de 2020, las fusiones de Islandia (74 unidades frente a 64), los
      municipios de Albania de 2015
- [ ] Previews del catálogo para los tres niveles demasiado densos para 2 MB
      incluso con la simplificación más gruesa: España ADM3, Francia ADM5 e
      Italia ADM4

## Hecho — África

**60 territorios, 125 datasets, 7.934 features.** El mismo pipeline y las
mismas fuentes: contornos desde Natural Earth, primer nivel y tier municipal
desde geoBoundaries solo con licencias permisivas, leídos desde el mismo commit
fijado. No hizo falta ninguna licencia nueva: cada entrada africana está en la
lista blanca o es copyleft.

Veinte países tienen primer nivel y tier municipal: Angola, Burundi, Benín,
Burkina Faso, la República Centroafricana, Costa de Marfil, Yibuti, Guinea,
Gambia, Liberia, Malí, Nigeria, Ruanda, Sudán, Senegal, Sierra Leona, Sudán del
Sur, Sudáfrica, Zambia y Zimbabue. Camerún, Etiopía, Kenia, Libia y Namibia
tienen solo primer nivel. Reunión y Mayotte publican sus comunas sin contorno,
como Guadalupe y Martinica: Natural Earth las dibuja dentro de Francia.

El contorno de Somalia es la unión de Somalia y Somalilandia de Natural Earth,
coherente con ISO 3166 y con los distritos somalíes de geoBoundaries. El Sáhara
Occidental sigue la vista por defecto de Natural Earth, que deja fuera de
Marruecos solo la zona al este del muro marroquí. Ambos casos, junto con
Chagos, las Islas Dispersas, Mayotte, Halaib, Abyei y el triángulo de Ilemi,
están en [Fronteras disputadas](disputed-boundaries.md).

### Huecos de cobertura

**Veintinueve países no tienen aquí divisiones de primer nivel** porque su
ADM1 en geoBoundaries es ODbL (Argelia, Cabo Verde, Chad, Comoras, Congo, RD
del Congo, Egipto, Guinea Ecuatorial, Eritrea, Esuatini, Guinea-Bisáu,
Lesoto, Madagascar, Malaui, Mauricio, Marruecos, Mozambique, Níger, Santo Tomé
y Príncipe, Somalia, Tanzania, Togo, Túnez, Uganda) o CC-BY-SA (Botsuana,
Gabón, Ghana, Mauritania, Seychelles). La mayoría sí tiene un tier municipal
con licencia permisiva, publicado sin ADM1 por encima. El Sáhara Occidental,
los Territorios Australes Franceses, el Territorio Británico del Océano Índico
y Santa Elena no tienen nada por debajo del contorno en origen.

**Once países no tienen aquí tier municipal** porque es copyleft: Argelia,
Camerún, Etiopía, Marruecos, Túnez, Guinea-Bisáu, Santo Tomé y Príncipe,
Esuatini, Togo, y Cabo Verde y Mauricio, cuyos municipios son su primer nivel.
Las circunscripciones de Namibia se dejan fuera por calidad, no por licencia
(ver la tabla de abajo).

Pendiente en este continente:

- [ ] Vigencias más recientes donde ha habido reformas: Burundi (2025: 5
      provincias, 42 comunas), Angola (2024: 21 provincias), Burkina Faso
      (2025), Malí (2023: 19 regiones), la República Centroafricana (2020: 20
      prefecturas), Etiopía (regiones nuevas de 2020 a 2023), Sierra Leona
      (2017) y Namibia (2013: 14 regiones)
- [ ] Las circunscripciones de Namibia desde una fuente con nombres fiables
- [x] Niveles intermedios (v1.4.0): los 52 municipios de distrito y
      metropolitanos de Sudáfrica, los cercles de Malí, las prefecturas de
      Guinea y los segundos niveles de Argelia, Burkina Faso, Camerún, la
      República Centroafricana, Comoras, Madagascar, Níger, Reunión y
      Seychelles
- [ ] Las zonas de Etiopía (ODbL)

## Hecho — Asia

**51 territorios, 106 datasets, 12.399 features.** El mismo pipeline y las
mismas fuentes: contornos de Natural Earth, primer nivel y nivel municipal de
geoBoundaries solo con licencias permisivas, leídos del mismo commit fijado.
Una licencia se sumó a la lista permitida: la Singapore Open Data Licence
(`SG-ODL-1.0`), para las áreas de planificación de Singapur.

Veinte territorios tienen primer nivel y nivel municipal: Afganistán,
Armenia, Bangladés, Brunéi, Bután, China, Georgia, Irak, Israel, Jordania,
Corea del Sur, Líbano, Myanmar, Nepal, Pakistán, Filipinas, Corea del Norte,
Palestina, Siria y Vietnam. India y Turkmenistán tienen solo el primer nivel;
los municipios de Catar son su primer nivel. Hong Kong y Macao publican solo
su contorno.

Taiwán se publica como `TWN`, tal como lo lista ISO 3166; el primer nivel de
China en geoBoundaries también lo incluye, junto con Hong Kong y Macao, como
hace ISO 3166-2. Chipre es la unión de Chipre, Chipre del Norte y la zona de
amortiguación de la ONU de Natural Earth, y Kazajistán incluye Baikonur.
Cachemira, Palestina, los Altos del Golán, Abjasia, Osetia del Sur y el mar
de China Meridional siguen la vista por defecto de Natural Earth. Todos están
en [Fronteras disputadas](disputed-boundaries.md).

### Huecos de cobertura

**Veintiséis territorios no tienen aquí divisiones de primer nivel** porque
su ADM1 en geoBoundaries es ODbL (Baréin, Camboya, Chipre, Indonesia, Irán,
Japón, Kazajistán, Kuwait, Kirguistán, Laos, Malasia, Maldivas, Mongolia,
Omán, Arabia Saudita, Singapur, Sri Lanka, Taiwán, Tayikistán, Tailandia,
Timor Oriental, Emiratos Árabes Unidos, Uzbekistán, Yemen, Azerbaiyán) o
CC-BY-SA (Turquía). Doce de ellos tienen un nivel municipal con licencia
permisiva, publicado sin un ADM1 encima.

**Catorce territorios no tienen aquí nivel municipal** porque es copyleft o
no tiene licencia: Azerbaiyán, Chipre, India, Irán, Japón, Kazajistán,
Kuwait, Kirguistán, Arabia Saudita, Taiwán, Tayikistán, Turquía y
Turkmenistán, además de Omán, cuyos wilayats se redistribuyen con un permiso
directo, que no es una licencia.

También pendiente en este continente:

- [ ] Versiones más nuevas donde hubo una reforma: Vietnam (2025: 34
      provincias, sin distritos), Indonesia (2022: cuatro provincias nuevas
      en Papúa), Nepal (2015: 77 distritos) y las divisiones de nivel de
      condado de China (2.391 en origen frente a unas 2.850)
- [ ] Los distritos de India y los municipios de Japón desde una fuente
      permisiva
- [x] Niveles intermedios (v1.4.0): las provincias de Filipinas, los 64
      distritos de Bangladés y los distritos de Myanmar y de Camboya
- [ ] Los distritos de Sri Lanka (ODbL)

## Hecho — Oceanía

**26 territorios, 46 datasets, 1.391 features.** El mismo pipeline y las
mismas fuentes: contornos de Natural Earth, primer nivel y nivel municipal de
geoBoundaries solo con licencias permisivas, leídos del mismo commit fijado.
No se sumó ninguna licencia: los datos de Australia y Nueva Zelanda son CC BY
4.0, que ya estaba en la lista permitida.

Seis territorios tienen primer nivel y nivel municipal: Australia, Fiyi,
Micronesia, Nueva Zelanda, Papúa Nueva Guinea y las Islas Salomón. Niue y
Nauru publican su primer nivel, que es su nivel local. Samoa Americana, Guam,
las Islas Marianas del Norte, Tonga, Vanuatu y Samoa tienen nivel municipal
sin un ADM1 encima. Doce territorios publican solo su contorno.

Fiyi, Kiribati, Nueva Zelanda y las Islas Ultramarinas Menores de EE. UU.
cruzan el antimeridiano. Natural Earth y geoBoundaries los entregan ya
cortados en los 180°, así que `wgj finalize` no tuvo nada que cortar; de lo
contrario los habría cortado, y `wgj validate` comprueba que ninguna longitud
salga de −180…180. Sus bounding boxes abarcan casi todo el globo (ver
[CRS](../reference/crs.md#el-antimeridiano)).

**Tres territorios no publican nada.** La Isla de Navidad y las Islas Cocos
(Keeling) son una sola unidad sin código ISO en Natural Earth, y Tokelau no
aparece; geoBoundaries no tiene subdivisiones de ninguno.

### Huecos de cobertura

**Siete territorios no tienen aquí divisiones de primer nivel** porque su
ADM1 en geoBoundaries es ODbL (Kiribati, Islas Marshall, Palaos, Tonga,
Tuvalu, Vanuatu) o CC-BY-SA (Samoa). En Islas Marshall, Palaos y Tuvalu el
primer nivel es el gobierno local, así que no se publica nada bajo el
contorno. Nueva Caledonia, Polinesia Francesa, Wallis y Futuna, las Islas
Cook, Pitcairn, la Isla Norfolk, las Islas Heard y McDonald y las Islas
Ultramarinas Menores de EE. UU. no tienen nada bajo el contorno en origen.

También pendiente en este continente:

- [ ] Los tikina de Fiyi (copyleft) y los wards de las Islas Salomón (solo
      con permiso directo) desde una fuente permisiva
- [ ] El ADM2 de Nueva Zelanda mezcla autoridades territoriales con las 21
      áreas de juntas locales de Auckland; una fuente nacional daría las 67
      autoridades
- [x] Niveles intermedios (v1.4.0): los 87 distritos de Papúa Nueva Guinea

## Siguiente — de repositorio de datos a plataforma

América demostró el pipeline. Las próximas releases convierten el repositorio en
algo de lo que un programa pueda depender: primero un contrato estable, luego el
tooling, luego bibliotecas que lo hablen. En orden:

**Fase 0 — higiene de ingeniería** (hecha)

- [x] Lint, comprobación de tipos y tests — `ruff`, `mypy`, `pytest` —
      ejecutados por un workflow de CI en cada pull request
- [x] Corrección de bugs del pipeline, listados en el
      [Registro de cambios](changelog.md)
- [x] Todas las páginas de documentación alineadas con lo que contienen los
      datos

**Fase 1 — contrato de datos v1** (hecha; `v1.0.0` se etiqueta desde el merge)

- [x] `data/index.json`: un único archivo que enumera cada territorio, nivel y
      archivo con `bytes`, `sha256`, `bbox` y licencia — ver
      [Índice global y esquemas](../reference/index-json.md)
- [x] JSON Schemas en `schemas/` para el manifiesto, el índice, una feature,
      sus propiedades y el registro de países, aplicados en el CI
- [x] Un `id` de Feature estable en cada feature: `{ISO3}:{LEVEL}:{clave}`
- [x] `parentID`, `parentISO` y `adm1ISO` en cada feature subnacional, no solo
      en las de Chile
- [x] `shapeISO` deja de rellenarse con ids opacos de geoBoundaries, y se
      resuelven los códigos duplicados (`US-SD`, `MX-CMX`, `EC-X`, Belice
      vaciado)
- [x] Un paso de finalización (hoy `wgj finalize`) que escribe todo
      lo anterior y el formato canónico de archivo, comprobado en el CI
- [x] Releases de datos etiquetadas: un workflow de release que publica una
      GitHub Release con zips por país, `index.json` y `SHA256SUMS` en cada
      etiqueta (etiqueta pendiente del merge)

**Fase 2 — el pipeline como paquete** (hecha)

- [x] Los scripts pasaron a ser un paquete Python instalable, `wgj` bajo
      `pipeline/`, con una CLI — `wgj fetch`, `build`, `finalize`, `previews`,
      `manifest`, `index`, `validate` y `all` — documentada en
      [Pipeline de datos](../contributing/pipeline.md)
- [x] Tests que corren sobre `fixtures/data/` — tres territorios pequeños y su
      índice — así que el CI no necesita un checkout de los datos
- [x] Previews generados desde Python (mapshaper sigue corriendo vía Node)

Los `scripts/*.py` se quedaron como shims de compatibilidad durante una
release y se retiraron en la Fase 4, como estaba previsto.

**Fase 3 — bibliotecas cliente** (hecha; primera publicación pendiente)

- [x] Python `geoworld` (`packages/python/geoworld`, PyPI)
- [x] TypeScript `geoworld` (`packages/js/geoworld`, npm)
- [ ] Publicadas: etiquetas `python-v0.1.0` y `js-v0.1.0`, cuando estén
      configurados los publicadores en PyPI y npm

Ambas son clientes ligeros con la misma API: leen `index.json` de una versión
de datos fijada, descargan bajo demanda, cachean, verifican `sha256` y navegan
por `id`. Sin servidor de por medio — descargan archivos estáticos. Ver
[Bibliotecas cliente](../libraries/index.md).

**Fase 4 — adaptadores para frameworks e incorporación**

- [x] `geoworld-maplibre`, `geoworld-leaflet` y `geoworld-react` sobre
      `geoworld` — ver [Bibliotecas cliente](../libraries/index.md)
- [x] Ejemplos trabajados en `examples/` (Leaflet, MapLibre, React; sin build)
- [x] Formularios de issue (país nuevo, problema de datos, bug de biblioteca),
      plantilla de pull request y `CODEOWNERS`
- [x] Retirados los shims de compatibilidad `scripts/*.py` que quedaron de la
      Fase 2

## Más adelante — cobertura global

- [ ] ADM0 de todos los países (Natural Earth es el punto de partida obvio)
- [ ] ADM1 de todos los países (geoBoundaries)
- [ ] ADM2 donde existan fuentes con licencia abierta
- [ ] TopoJSON junto a GeoJSON
- [ ] Documentación versionada (las releases de datos etiquetadas suben a la
      Fase 1)

ADM3 explícitamente no es un objetivo a escala global. Muy pocos países lo
publican abiertamente y los tamaños de archivo se vuelven inmanejables.

## Eventualmente — la Luna y Marte

Las convenciones [ya están escritas](../reference/planetary.md), a propósito:
la convención de latitud en particular no se puede inferir de los datos a
posteriori, así que equivocarse sale caro de descubrir y caro de arreglar.

- [ ] Cuadrángulos lunares, marco body-fixed IAU 2015
- [ ] Cuadrángulos marcianos
- [ ] Accidentes superficiales con nombre del IAU Gazetteer
- [ ] Mapas base WMS de USGS Astrogeology en los previews

## Problemas de datos conocidos

Registrados, no escondidos.

| Problema | Dónde | Estado |
|---|---|---|
| Falta la comuna Antártica (12202) — 345 de 346 | Chile ADM3 | No se corrige; el paquete DPA oficial excluye la reclamación antártica |
| 15 países sin ADM1 con licencia permisiva | América | Pendiente de fuente permisiva |
| La mayoría de las unidades municipales no tienen código oficial en origen, así que `shapeISO` es `""` en 15.364 features | 22 datasets municipales de geoBoundaries | Por diseño desde 1.0.0 — un código vacío es honesto, un id opaco no lo era. Usa `id`; lo cerraría una fuente nacional con códigos |
| 169 ids basados en el nombre llevan sufijo numérico (`COL:ADM2:albania-2`) porque la fuente tiene varias unidades con el mismo nombre y sin código | COL 84, HND 28, SLV 18, ARG 16, GTM 6, USA 6, MEX 4, BLZ 2, BRA 2, VIR 2, SUR 1 | Estables por versión de datos; pueden renumerarse con un refresco de la fuente — fija una versión |
| 12 unidades municipales no solapan con ningún padre ADM1 | ARG ADM2 (8, ciudad de Buenos Aires), BRA ADM2 (3), USA ADM2 (1) | Conservadas en partes `unassigned` con `adm1ISO: "unassigned"` y sin `parentID` |
| Asignación del tier municipal sin verificar en 19 territorios | `pipeline/src/wgj/tables/countries.json` | Marcados `verify` y publicados como `review` |
| Los distritos de Perú no están disponibles — geoBoundaries se detiene en provincias | Perú | Pendiente de fuente |
| 19 países sin ADM1 con licencia permisiva | Europa | Pendiente de fuente permisiva |
| `shapeISO` es `""` en 58.492 features — todos los datasets municipales europeos salvo el de Portugal | 20 datasets municipales de geoBoundaries | Por diseño, como arriba; usa `id` |
| 863 ids basados en el nombre llevan sufijo numérico. Algunos son homónimos reales (Lagoa y Calheta en Portugal, San Teodoro en Italia); otros son un mismo municipio dibujado como varias features en origen | FRA 791, ROU 48, UKR 10, NOR 6, PRT 5, BGR 1, GRC 1, ITA 1 | Estables por versión de datos; pueden renumerarse con un refresco de la fuente — fija una versión |
| 129 comunas no solapan con ninguna de las 13 regiones metropolitanas | FRA ADM5 (los cinco departamentos de ultramar) | Conservadas en `ADM5/unassigned.geojson` |
| Sin archivo combinado: el nivel se publica solo como partes por región | FRA ADM5 | Por diseño — un único archivo superaría el presupuesto de 18 MiB. Usa las partes (`iter_parts`) |
| Sin preview en el catálogo: más de 2 MB incluso con la simplificación más gruesa | ESP ADM3, FRA ADM5, ITA ADM4 | Los archivos de datos están completos; solo falta el mapa del catálogo |
| Asignación del tier municipal sin verificar en 11 territorios | BEL, DEU, ESP, FRA, GBR, IRL, ISL, NOR, PRT, ROU, UKR | Marcados `verify` y publicados como `review` |
| Budapest está dibujada dentro del condado de Pest: los metadatos cuentan 20 unidades y el archivo trae 19 | HUN ADM1 | En origen; pendiente de corrección o de otra fuente |
| La provincia de Sofía tiene 23 unidades frente a 22 municipios: dos se llaman Zlatitsa | BGR ADM2 (`BGR:ADM2:BG-23.zlatitsa-2`) | En origen; pendiente de corrección |
| El primer nivel son las cinco macrorregiones NUTS 1, no las 20 regiones | ITA ADM1 | Niveles tal como vienen en origen; regiones y provincias están pendientes arriba |
| Crimea: dentro del contorno de Rusia en Natural Earth, dentro de los raiones de Ucrania en geoBoundaries | RUS ADM0, UKR ADM0 y ADM2 | Documentado en [Fronteras disputadas](disputed-boundaries.md) |
| 29 países sin ADM1 con licencia permisiva | África | Pendiente de fuente permisiva |
| `shapeISO` es `""` en 7.490 features — todos los datasets municipales africanos salvo el de Seychelles | 41 datasets municipales de geoBoundaries | Por diseño, como arriba; usa `id` |
| 193 ids basados en el nombre llevan sufijo numérico, sobre todo comunas malgaches que comparten nombre en distritos distintos — el primer nivel de Madagascar no se publica, así que el nombre es la única clave | MDG 150, EGY 33, MLI 4, GIN 2, NER 2, UGA 2 | Estables por versión de datos; pueden renumerarse con un refresco de la fuente — fija una versión |
| Catorce unidades egipcias se llaman "Zemam Out", y dos se llaman "Suhag" junto a otra llamada "Suhag-2" | EGY ADM2 | Nombres de origen; el segundo Suhag queda fijado como `suhag-3` en `id_overrides.json` |
| Asignación del tier municipal sin verificar en 18 territorios | AGO, BDI, BFA, BWA, CAF, CIV, COM, ETH, GMB, GNQ, LSO, MDG, MLI, MYT, REU, SLE, SYC, UGA | Marcados `verify` y publicados como `review` |
| Circunscripciones fuera: siete de 109 se llaman "Luderitz" y seis no solapan con ninguna región | NAM ADM2 | Pendiente de una fuente mejor |
| Las áreas de gobierno local comparten el código ISO de su región (Brikama y Kanifing están en GM-W; Janjanbureh y Kuntaur en GM-M), así que cuatro se indexan por nombre | GMB ADM1 | Códigos ISO correctos; documentado en `shapeiso_fixes.json` |
| Los códigos de primer nivel de origen faltaban o estaban mal formados y se corrigen en `shapeiso_fixes.json` | CIV (ninguno), ZAF (sin prefijo `ZA-`), ZWE (no ISO), CAF, BEN, SDN | Corregido |
| Sáhara Occidental: Natural Earth dibuja la zona al oeste del muro marroquí dentro de Marruecos | MAR ADM0, ESH ADM0 | Documentado en [Fronteras disputadas](disputed-boundaries.md) |
| 26 territorios sin ADM1 con licencia permisiva | Asia | Pendiente de fuente permisiva |
| 365 ids basados en nombre llevan un sufijo numérico, sobre todo comunas de Camboya y sums de Mongolia que comparten nombre en provincias distintas, cuyo primer nivel no se publica | KHM 204, MNG 62, CHN 34, PHL 32, VNM 12, THA 10, BGD 4, LAO 3, NPL 2, MDV 1, YEM 1 | Estables por versión de datos; pueden renumerarse al actualizar el origen — fija una versión |
| 10 unidades municipales no se solapan con ningún ADM1 | CHN ADM2 (5), VNM ADM2 (5) | Se conservan en partes `unassigned` |
| Códigos y nombres de primer nivel ausentes o erróneos en origen: todas las provincias de China llevan `CHN` y Guangdong se llama «Guangzhou Province»; la unidad de nivel de condado de Macao no tiene nombre; Côn Đảo aparece como una 64.ª provincia de Vietnam con el código de Bà Rịa–Vũng Tàu | CHN, VNM | Corregido en `shapeiso_fixes.json` y `name_fixes.json` |
| Taiwán, Hong Kong y Macao son territorios propios y también unidades del primer nivel de China | TWN, HKG, MAC, CHN ADM1 | Por diseño, como los listan ISO 3166-1 y 3166-2; ver [Fronteras disputadas](disputed-boundaries.md) |
| Asignación del nivel municipal sin verificar en 21 territorios | ARM, BGD, CHN, GEO, IDN, KHM, KOR, LKA, MDV, MMR, MYS, NPL, PAK, PHL, PRK, PSE, SGP, SYR, TLS, UZB, VNM | Marcados `verify` y publicados como `review` |
| 7 territorios sin ADM1 con licencia permisiva | Oceanía | Pendiente de fuente permisiva |
| Diez nombres de Nueva Zelanda con macrones llegan con doble codificación (`Å\u008ctorohanga`) | NZL ADM2 | Corregido en `name_fixes.json` |
| 4 unidades municipales no se solapan con ningún ADM1 | FJI ADM2 (Rotuma), FSM ADM2 (Eauripik), SLB ADM2 (2) | Se conservan en partes `unassigned` |
| Isla de Navidad, Islas Cocos (Keeling) y Tokelau no publican nada | CXR, CCK, TKL | Sin contorno en Natural Earth con sus códigos, sin subdivisiones en origen |
| Asignación del nivel municipal sin verificar en 9 territorios | ASM, AUS, FJI, FSM, NZL, PNG, SLB, VUT, WSM | Marcados `verify` y publicados como `review` || Archivos heredados aún en la raíz | `comunas.geojson` y compañía | Obsoletos; se mantienen durante la serie 1.x y se retiran en v2.0.0 |

## No previsto

- **Una API alojada o servicio de teselas.** Esto es un repositorio de datos,
  y las bibliotecas de la Fase 3 son del lado del cliente: descargan archivos
  estáticos. Cloudflare, jsDelivr y tu propio CDN sirven mejor.
- **Geocodificación o datos de direcciones.** Otro problema, otras fuentes.
- **Límites históricos.** Interesante, y un proyecto en sí mismo.
- **Exactitud submétrica.** Son límites administrativos, no levantamientos
  catastrales.

## Contribuir a la hoja de ruta

[Abre un issue.](https://github.com/andresgmg/World-GeoJSON/issues) Los países
donde tengas conocimiento local de cuál es la fuente abierta autoritativa son
especialmente útiles — encontrar una fuente legalmente utilizable es de forma
consistente la parte más difícil.

--8<-- "abbreviations.md"

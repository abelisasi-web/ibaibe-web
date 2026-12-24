# Margot animada — guía para seguir trabajando

Web provisional del **CEIP Ibaibe HLHI** (Barakaldo). Margot es el personaje del logo del centro.

- Repositorio: **abelisasi-web/ibaibe-web** (rama `main`). Cada push a `main` publica la web sola (Cloudflare Workers Builds) en 1-2 minutos.
- Web: https://ibaibe-web.abelisasi.workers.dev (euskera en `/`, castellano en `/es/`).
- Tecnología: Eleventy 3 + Nunjucks; contenido en YAML en `edukia/`; panel de edición Pages CMS (`.pages.yml`).
- Idioma de trabajo con el director: castellano. Los textos de la web van en euskera y castellano.

## Las dos animaciones de Margot

### 1. Portada (el patio del cole)
- `src/_includes/azala-irudia.njk`: SVG del patio (edificio, sol y los 3 columpios: pirámide de cuerdas con tobogán amarillo, módulo de madera y oruga verde), con Margot articulada.
- `src/assets/js/margot.js`: bucle de unos 25 s por fotogramas clave; Margot pasa por las capas `gune-aurre`, `gune-pir`, `gune-zura` y `gune-beld` (delante y detrás de cada columpio) y acaba donde empieza. Se pausa fuera de pantalla, tiene botón de pausa (`#azala-bot`) y empieza parada si el sistema pide menos movimiento.
- Se edita directamente en esos dos archivos (no tiene generador).

### 2. Subpáginas (una actividad distinta en cada una)
- 26 escenas animadas (SVG + SMIL). Cada página elige la suya con el campo `margot:` de su YAML (`edukia/orriak/<página>.yml`). En el panel es el desplegable «Margot (ilustración lateral)»; vacío = sin Margot.
- Se muestran **encima del menú lateral** (`src/orria.njk`, bloque `.margot-txokoa`; estilos en `src/assets/css/gunea.css`). En `src/_includes/oinarria.njk` hay un script que las pausa si el sistema pide menos movimiento y ajusta el `top` de la columna lateral fija.
- Los archivos que ve la web son `src/_includes/margot/<id>.njk`, pero **no se editan a mano**: se generan con las herramientas de `tresnak/margot/`.

## Herramientas (`tresnak/margot/`)

| Archivo | Qué hace |
|---|---|
| `mrig.py` | El esqueleto articulado de Margot (cabeza y zapatos recortados del logo, brazos, piernas), animación SMIL, cinemática inversa (`ik`, `arm_anim`) y `hand_pos`. |
| `eszenak.py` | Las 26 escenas. Cada una es una función con `@sc("id", "texto eu", "texto es")`. |
| `proba.py` | Dibuja escenas en un PNG en un instante dado para revisarlas: `python3 tresnak/margot/proba.py 1.5 jaten,gosaria` (requiere `pip install playwright && playwright install chromium`). |
| `sortu.py` | Genera `src/_includes/margot/<id>.njk`: `python3 tresnak/margot/sortu.py jaten` (sin argumento, todas). |

### Flujo de trabajo
1. `git pull` · `npm ci` (si no hay `node_modules`).
2. Editar la escena en `eszenak.py`.
3. Revisar con `proba.py` en varios instantes (p. ej. 0, mitad y final del ciclo). Mirar los fotogramas: que nada tape la cara, que la mano llegue al objeto, que el codo vaya abajo.
4. `python3 tresnak/margot/sortu.py <id>` · `npx eleventy` para comprobar que compila.
5. Commit y push a `main`; comprobar en la web publicada.
6. Si se añade una escena nueva: añadir su opción en el campo `margot` de la colección `orriak` en **`.pages.yml` y en su copia `PAGES-CMS-konfigurazioa.yml`** (deben ir iguales).

### Notas técnicas del esqueleto (lo aprendido)
- Escena: `viewBox 0 0 300 300`; círculo de fondo con `var(--bg2)` (se adapta al modo oscuro); suelo `G = 282`; escala `S = 0.3`; cadera normalmente en `y ≈ 196-200`.
- Articulaciones: `bu` = brazo de atrás (a la derecha de la pantalla, se dibuja **detrás** del cuerpo y la cabeza); `bg` = brazo de delante (a la izquierda de la pantalla, se dibuja **delante**); `hu`/`hg` = piernas; `goi` = tronco; `buru` = cabeza; `mg` = traslación de todo el cuerpo. Sufijo 1 = hombro/cadera, 2 = codo/rodilla, 3 = tobillo.
- Ángulos en grados, positivo = sentido horario en pantalla. `bg1` positivo abre el brazo de delante hacia la izquierda; `bu1` negativo abre el de atrás hacia la derecha.
- Animación: `animateTransform additive="sum"`; en las escenas las animaciones son **diferencias** respecto a la pose base (`arm_anim` ya lo hace).
- **Cinemática inversa** (`arm_anim(brazo, [puntos], duración, x, y, S, bend)`): usar el **mismo `bend`** en todos los fotogramas; si cambia, el brazo da una vuelta rara. Para llevarse algo a la boca con el brazo de delante: `bend=1`, reposo delante de la tripa (≈ `(146,192)`) y boca con la mano en ≈ `(152,148-164)`: así el codo queda abajo (ver `jaten` y `gosaria`, corregidas por eso).
- Alcance del brazo: unos 54 px desde el hombro (hombro de delante ≈ `(x-9, y-38)`). Si el objetivo queda más lejos, mover el objeto o a Margot.
- La boca está aproximadamente en `(x, y-62)`.
- Objetos en la mano (`props={"bg": ..., "bu": ...}`): se dibujan en px de la escena con origen en la palma; se contrarrotan solo en la pose base, así que durante la animación giran con el brazo. Para que un objeto se mantenga derecho (una taza), añadirle una contrarrotación animada (ver `gosaria`).
- Lo que se acerca a la cara debe ir en el brazo `bg` (el `bu` queda detrás de la cabeza).
- Cada escena usa un prefijo de ids único (`m` + 4 primeras letras del id) para no chocar con otros SVG de la página.

## Qué escena tiene cada página

| Página (archivo) | Título | Escena |
|---|---|---|
| asanblada | Asamblea del alumnado y observatorio | `eskua` |
| baratza | Huerta | `baratza` |
| bertsolaritza | Bertsolarismo | `bertsoa` |
| elkarbizitza | Proyecto de convivencia | `bihotza` |
| eskolaz-kanpokoak | Actividades extraescolares | `diaboloa` |
| funtzionamendua | Funcionamiento y objetivos | `kanikak` |
| goiztiarrak | Madrugadores | `gosaria` |
| hezkuntza-egitasmoa | Proyecto educativo | `arbela` |
| historia | Historia de Ibaibe | `liburua` |
| hizkuntza-normalkuntza | Euskera · Normalización lingüística | `kaixo` |
| ibaiberriak | Ibaiberriak · Revista escolar | `egunkaria` |
| ibaikom | Ibaikom | `ziba` |
| ige | AMPA Mendixka | `puxikak` |
| instalazioak | Nuestras instalaciones | `soka` |
| ipd | PDC · Proyecto Digital del Centro | `tableta` |
| jantokia | Comedor | `jaten` |
| margot | Margot | `agurka` |
| matrikulazioa | Matriculación | `motxila` |
| museoa | Museo de Ibaibe | `margoka` |
| oog | O.M.R. (Órgano Máximo de Representación) | `botoa` |
| ordutegiak-egutegia | Horarios y calendario | `erlojua` |
| sare-hezkuntza | Sare Hezkuntza | `ordenagailua` |
| solasaldiak | Tertulias | `solasean` |
| steam | STEAM | `robota` |
| talde-elkarreragileak | Grupos interactivos | `puzzlea` |
| teleibaibe | Teleibaibe · Radio | `irratia` |

## Las 26 escenas

| Id | Qué hace |
|---|---|
| `arbela` | Margot escribiendo una operación en la pizarra |
| `diaboloa` | Margot jugando con el diábolo |
| `liburua` | Margot leyendo un libro |
| `agurka` | Margot saludando |
| `soka` | Margot saltando a la comba |
| `botoa` | Margot votando |
| `puxikak` | Margot con globos |
| `erlojua` | Margot con el despertador |
| `motxila` | Margot va al cole con su mochila |
| `jaten` | Margot comiendo en el comedor |
| `gosaria` | Margot desayunando temprano |
| `baratza` | Margot regando la huerta |
| `bertsoa` | Margot cantando bertsos |
| `kaixo` | Margot hablando en euskera |
| `egunkaria` | Margot leyendo Ibaiberriak |
| `ziba` | Margot jugando con la peonza |
| `eskua` | Margot levantando la mano |
| `bihotza` | Margot con un gran corazón |
| `solasean` | Margot charlando sobre un libro |
| `puzzlea` | Margot montando un puzle |
| `ordenagailua` | Margot con el ordenador |
| `tableta` | Margot con la tableta |
| `margoka` | Margot pintando |
| `robota` | Margot con un pequeño robot |
| `irratia` | Margot en la radio |
| `kanikak` | Margot jugando a las canicas |


## Imágenes de Margot (`src/assets/img/`)
- `margot-burua.webp`: cabeza recortada del logo (la usan todas las animaciones).
- `margot-oina.webp`: zapato.
- `margot-aurpegia.webp`: cabeza para la cabecera (Margot asomándose por debajo de la cabecera).
- `logo-160.webp` / `logo-320.webp`: logo completo (pie de página).

## Historial de peticiones sobre Margot
- Portada animada con los 3 columpios; bucle que acaba como empieza («Me encanta, has dado en el clavo!»).
- Cabecera: Margot asomándose (cabeza grande que sobresale por debajo de la cabecera).
- Subpáginas: una actividad por página; primero debajo del menú, después **encima del menú** (más presencia).
- Corregidas `jaten` (comía «con el codo») y `gosaria` (bebía igual).

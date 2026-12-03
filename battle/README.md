# V0.6 - Retrato del comandante

Retrato de Jacinto rehecho a partir de la fotografia original, con cuello recortado y reintegrado, uniforme militar dibujado mediante codigo y un emblema mucho mayor. La portada roja, logotipo, musica, menu, motor y servidor de la V0.5 se conservan. El generador del retrato esta en `tools/portrait-v6.py`.

# V0.5 - Portada a pantalla completa

La portada tiene fondo rojo sin marcos, un emblema y logotipo originales dibujados mediante Python y un único botón Siguiente. Se conservan el motor, guardados, menú de partidas y servidor de V0.4.

# THE BATTLE OF JACINTO

**V0.4 — PROPAGANDA · versión de prueba · 2D isométrico · HTML/CSS/JavaScript**

Construye una ciudad industrial, automatiza sus cadenas de producción y compite con otros gobernantes. El juego incluye una versión individual funcional y un servidor privado para desplegar en Cloudflare.

## 1. Jugar ahora, sin instalar nada

1. Descomprime el ZIP en una carpeta.
2. Abre `JUGAR.html` con Chrome, Edge o Firefox. Es el juego en un solo archivo.
3. En la portada pulsa **Siguiente**, después **Nueva partida**. Dibuja tu bandera, elige tu alcalde, nombre, ciudad y color. Para retomar una partida anterior, pulsa **Continuar**.
4. Sigue las instrucciones de Jacinto. Empieza construyendo una casa y una tienda; después podrás crear cadenas industriales.

La partida local se guarda en el navegador; utiliza el mismo navegador y la misma ubicación del archivo. Si el navegador bloquea el almacenamiento de archivos locales, usa GitHub Pages o un servidor HTTP local. La música empieza después de una interacción del jugador por las restricciones de los navegadores. No se requiere ningún generador de imágenes ni servicio de IA. La interfaz utiliza una tipografía pixel art original, dibujada por código e integrada en el CSS; no requiere servicios de fuentes externos. El logotipo y todos los sprites están dibujados mediante código.

## 2. Publicar en GitHub Pages

### Solo modo individual

La forma más fácil: crea un repositorio en GitHub, sube `JUGAR.html` renombrado como `index.html` y activa Pages. Para mantener los archivos fuente separados, usa en su lugar el procedimiento siguiente.

### Versión modular, recomendada para multijugador

1. Crea un repositorio llamado, por ejemplo, `the-battle-of-jacinto`.
2. Sube a la raíz del repositorio estos archivos y carpeta: `index.html`, `style.css`, `engine.js`, `graphics.js`, `audio.js`, `main.js`, `config.js`, `.nojekyll` y `assets/`.
3. En GitHub entra a **Settings → Pages**.
4. Selecciona **Deploy from a branch → main → / (root)** y guarda.
5. Tu dirección será parecida a `https://TU-USUARIO.github.io/the-battle-of-jacinto/`.
6. Si usas un dominio propio, puedes configurarlo en Pages y seguir usando los mismos archivos.

El HTML y los recursos de GitHub Pages son accesibles públicamente si el sitio es público. La sala de juego está protegida por un código, pero eso no hace privado el HTML ni el retrato. Antes de publicar el retrato de una persona real, asegúrate de contar con su permiso. No subas fotos originales, contraseñas ni el código de la sala al repositorio.

## 3. Activar la sala privada multijugador

**GitHub Pages no ejecuta un servidor persistente.** Para el mundo compartido se necesita Cloudflare Workers + Durable Objects (SQLite). El código del servidor está incluido en `server/` y comparte `engine.js` con el modo local.

Cloudflare ofrece un plan gratuito para Workers y Durable Objects SQLite con cuotas. No hace falta contratar un VPS ni dejar un ordenador encendido. Conservar el plan gratuito evita cargos por consumo fuera de la cuota, pero si se supera un límite, el servicio puede dejar de funcionar hasta que se restablezca. La capacidad de 20 jugadores simultáneos es el objetivo de diseño, no una prueba de carga superada. El servidor usa WebSockets y guarda el mundo en almacenamiento persistente. La versión actual requiere configurar y probar el despliegue en tu cuenta.

### Necesitas una vez

- Cuenta de Cloudflare (Workers Free).
- Node.js instalado en tu ordenador (versión LTS reciente).
- Terminal en la carpeta descomprimida del ZIP.

### Pasos

1. Entra en Cloudflare y activa Workers & Pages si aún no lo tienes. Usa el plan gratuito.
2. Abre `server/wrangler.toml` con un editor. Sustituye `https://TU-USUARIO.github.io` por el **origen** de tu web, sin barra final ni nombre del repositorio. Ejemplo: `https://marcos.github.io`. Si tienes dominio propio, usa `https://juego.ejemplo.com`.
3. En una terminal, entra en `server`:

   ```bash
   cd server
   npm install
   npx wrangler login
   npx wrangler deploy
   ```

   El comando de login abre el navegador y te permite autorizar tu cuenta. El despliegue imprime la URL HTTPS de tu Worker. Puede pedir que configures el subdominio `workers.dev` si es tu primer despliegue.

4. Sin cerrar la terminal, define el código secreto de la sala:

   ```bash
   npx wrangler secret put ROOM_CODE
   ```

   Introduce un código que compartas únicamente con tus compañeros. No escribas ese código en `config.js` ni en GitHub. Si ya existía una variable con ese nombre, Wrangler la actualizará.

5. Prueba que el Worker responde entrando a `https://TU-WORKER.workers.dev/health`. Debe mostrar un JSON con `ok: true`.
6. En el archivo público `config.js` del juego, pega la URL del Worker (no la URL de GitHub ni `/health`):

   ```js
   window.JACINTO_SERVER = 'https://battle-of-jacinto.TU-SUBDOMINIO.workers.dev';
   ```

   Sube el archivo `config.js` actualizado a GitHub.
7. Abre GitHub Pages, pulsa **Entrar al mundo**, introduce el código de sala, el nombre de usuario y una contraseña personal de al menos 6 caracteres. La primera entrada crea el jugador; las siguientes recuperan su ciudad. Si cambias el nombre visible en Perfil, el nombre original de inicio de sesión sigue siendo el mismo.
8. Pide a un compañero que entre en el mismo sitio con el mismo código de sala y otro nombre. Verificad el listado de ciudades, el comercio y el chat. No es necesario que los compañeros introduzcan la URL del Worker si ya la has puesto en `config.js`.

Si despliegas desde otro dominio, modifica `ALLOWED_ORIGIN` y ejecuta `npx wrangler deploy` de nuevo. Puedes separar varios orígenes mediante comas. No uses `*` en un despliegue privado. La versión `JUGAR.html` es principalmente para jugar localmente; para multijugador utiliza la web publicada en el origen autorizado.

**Documentación oficial:** https://developers.cloudflare.com/workers/platform/pricing/ · https://developers.cloudflare.com/durable-objects/platform/limits/ · https://developers.cloudflare.com/durable-objects/best-practices/websockets/

## 4. Controles y progreso

- Arrastra el mapa con ratón o dedo; usa WASD o flechas y la rueda para acercar o alejar. El minimapa permite desplazarte por todo el mundo. `+`/`-` cambian el zoom. `Esc` cancela la herramienta o cierra la pestaña.
- Pulsa una pestaña del menú inferior. En cada edificio, el botón **?** explica coste, trabajadores, producción y mantenimiento.
- **Pueblo:** viviendas y expansión. Usa el botón de la misión para colocar directamente el siguiente edificio. Los habitantes llegan automáticamente. El bienestar aumenta con parques y decoraciones. Todos comienzan con 380 monedas, 8 habitantes, un ayuntamiento, caminos y el mismo inventario.
- **Economía:** muestra el balance por segundo, negocios, industria, comercio y transporte. Las tiendas, cafés y oficinas generan ingresos con trabajadores; los edificios industriales siguen necesitando materiales. **Industria:** extrae madera, hierro, carbón y piedra, cultiva alimentos, refina hierro en acero y fabrica maquinaria. Los edificios tienen inventario y necesitan trabajadores.
- **Transporte:** define una ruta entre dos edificios, material y número de vehículos (1–5). No tienes que manejar cada camión. Los caminos deben conectar ambos edificios; el transporte tarda más en rutas largas. Los almacenes y el ayuntamiento ponen los recursos a disposición de la ciudad. Los puertos se construyen junto al agua, una vez ampliado el territorio.
- **Comercio:** puedes comprar/vender productos en el mercado mundial o crear ofertas para otros jugadores. El vendedor reserva los recursos hasta que alguien compra o cancela la oferta.
- **Ejército y Defensa:** construye instalaciones, recluta unidades, equilibra mantenimiento e ingresos y protege tu ciudad. El armamento nuclear es una mecánica totalmente ficticia y abstracta del juego.
- **Mundo:** localiza a otros jugadores, consulta clasificación y selecciona a quién atacar. No hay alianzas oficiales. La protección evita que un jugador grande ataque a una ciudad demasiado pequeña.
- **Perfil:** cambia el nombre visible, ciudad, color y diseña tu bandera libremente en una cuadrícula de 32×24 con 16 colores, nueve pinceles/herramientas, simetría y deshacer/rehacer. También permite personalizar el alcalde. Construye postes de bandera en tu ciudad.
- **Configuración:** volumen general, música, efectos, silencio, tamaño de píxel, 30/60 FPS, animaciones, partículas, introducción, cuadrícula, fronteras, visualización de rutas, velocidad de cámara, tamaño de texto, información de terreno, tutorial y pantalla completa.

### Primera cadena industrial: mina → fundición → mercado

1. Construye una **casa**, una **tienda** y otra vivienda; sigue y cobra los objetivos iniciales.
2. Construye una **mina de hierro** cerca de el yacimiento de hierro. Las casillas doradas son sugerencias válidas. Deja un camino contiguo a la mina.
3. Coloca una **fundición** junto al camino y cobra la misión.
4. Transporte → Nueva ruta. Selecciona mina, fundición, hierro, camiones. Cobra la misión de transporte.
5. Coloca un **mercado** conectado a los caminos.
6. Crea la segunda ruta: fundición → mercado, acero. Cobra la misión.
7. Amplía la población y crea rutas de madera, piedra y alimentos al ayuntamiento para construir sin depender de compras externas.

## 5. Reglas de balance de esta versión

| Mecánica | Valor inicial |
|---|---|
| Mundo | 120 × 96 casillas, 20 parcelas iguales |
| Territorio por jugador | 12 × 12 inicialmente; hasta 21 × 21 |
| Población máxima | 1200 habitantes |
| Jugadores | Hasta 20 en sala; modo local con 4 bots |
| Recursos | Monedas + 7 materiales |
| Economía | Actualización cada 5 segundos |
| Ingresos desconectado | Máximo 200 monedas por edificio generador durante una ausencia; inventarios limitados |
| Guerra | Atacante con 100 habitantes; ambos jugadores conectados |
| Equilibrio | No puedes atacar a una ciudad con menos del 60% de tu población; una agresión habilita represalia durante 1 h |
| Protección tras batalla | 2 minutos |
| Combate | 30 s de preparación + máximo 5 minutos de combate |
| Desconexión en combate | 60 s de gracia tras detectar la ausencia |
| Botín | Hasta 20% de la tesorería del perdedor, con tope según población del ganador |
| Fin de ciudad | Un asedio que alcanza el 100% puede destruir la capital; puedes refundar desde cero |
| Temporada | Cada lunes a las 00:00 UTC (siete días); conserva perfil, color, bandera y estadísticas históricas |

**Combate:** selecciona qué unidades enviar y cuánto ejército conservar. Los frentes de tierra, mar y aire son independientes y se resuelven en pasos de 5 s; hay órdenes de avanzar, proteger y maniobrar. Las combinaciones de unidades, defensas, órdenes y paso por agua cambian el resultado. No hay simulación de proyectiles real ni control RTS individual. Los cuatro objetivos son saqueo, industria, militar y asedio total. Los tiempos y precios son provisionales y deben ajustarse después de jugar con la clase.

## 6. Estructura y pruebas

- `engine.js`: simulación determinista compartida. Edificios, precios, producción, comercio, temporada, bots y combate.
- `graphics.js`: tiles isométricos, edificios y vehículos dibujados por código en Canvas 2D. No usa imágenes generativas. Los residentes tienen asignaciones visuales de viviendas y trabajo, con caminos cuando existen. Para mantener el rendimiento, se visualiza una muestra de hasta 60 ciudadanos por ciudad; la economía calcula la población de forma agregada.
- `audio.js`: marcha militar original generada con Web Audio, percusión sintetizada y variante de combate.
- `main.js`, `style.css`, `index.html`: interfaz, tutorial, configuración y cliente.
- `assets/jacinto.png`: retrato de 96 × 104 píxeles y 16 colores obtenido de la fotografía con gafas mediante procesamiento de imagen, recorte, cuantización y uniforme dibujado por código. No se incluye la fotografía original. `tools/portrait.py` reproduce el proceso con la fotografía original.
- `server/worker.js`, `server/wrangler.toml`: servidor autoritativo, acceso privado, almacenamiento y WebSockets. El progreso sin usuarios se calcula al volver a conectar, no con un proceso activo las 24 horas.
- `tools/bundle.py`: vuelve a generar `JUGAR.html` tras editar el código. Ejecuta `python tools/bundle.py` desde la carpeta del proyecto.
- `tools/test-engine.js`: pruebas automáticas de economía, logística, protección, comercio, batalla, arma especial, refundación y temporada. Ejecuta `node tools/test-engine.js`.
- `tools/test-server.js`: pruebas con un entorno simulado de Durable Objects; no sustituyen al despliegue en Cloudflare. Ejecuta `node tools/test-server.js`.

La interfaz se ha probado mediante Chromium en escritorio y móvil (construcción, ruta, tutorial, configuración, editor de bandera y colocación táctil). El motor y el servidor simulado han pasado las pruebas incluidas. El despliegue real, el balance a siete días, la concurrencia de 20 jugadores y las cuotas de Cloudflare todavía necesitan pruebas de juego. Esta versión no es una infraestructura de producción ni ofrece un panel avanzado de moderación/administración.

## Cambios de la V0.4

- Portada nueva e independiente, inspirada en los lenguajes visuales de propaganda ficticia y estrategia retro. Fondo, retrato y composición originales dibujados por código. No se incluyen recursos de otros videojuegos.
- Pantalla de partidas separada, con acceso directo a nueva partida, continuar, mundo privado, configuración y guía.
- Tipografía de cuadrícula 8 × 8 incluida en el archivo, símbolos adicionales y tamaños mejorados. Todos los textos diseñados por el juego usan la misma fuente; los controles nativos del sistema operativo pueden conservar su propia tipografía.
- Retrato construido a partir de la fotografía original mediante máscara, rotación, cuantización de color y uniforme dibujado por polígonos. También hay una variante de tinta para el cartel.
- Banda sonora original de marcha seca, sintetizada con Web Audio, con percusión y mezcla de combate. No contiene melodías ni grabaciones de Papers, Please.
- Correcciones de la navegación móvil, posición del minimapa, solapamiento del tutorial, reclamación duplicada de objetivos, identidad online sin perfil inicial, selección y arrastre del mapa, callbacks obsoletos de conexión, confirmaciones en la interfaz, edificios sin recursos, rutas rápidas y estado de producción.
- V0.4 mantiene el formato del mundo de V0.3 y la clave de almacenamiento local. Para conservar una partida, utiliza el mismo origen web y navegador (si abres un archivo nuevo con otra ruta, la política de almacenamiento del navegador puede separarlo).
- Se han ejecutado las pruebas de motor, servidor simulado y navegador de escritorio/móvil. En el entorno de verificación, Chromium bloquea la navegación directa a archivos locales; la prueba de interfaz carga el HTML autónomo con almacenamiento simulado, sin un despliegue real. Sigue pendiente verificar una sala Cloudflare con 20 usuarios y el equilibrio de largo plazo.

## Cambios de la V0.3

- Mundo de 200 × 160 casillas con colinas decorativas, ríos, zonas de vegetación y territorios más separados. El límite de territorio se conserva.
- 26 objetivos con recompensas, partículas, indicaciones rápidas y una progresión inicial de casa y tienda.
- Balance por segundo: los valores se calculan como tasas medias de los pasos de simulación de cinco segundos, no como producción continua independiente.
- Editor inicial de banderas con 9 pinceles/herramientas: lápiz, dos tamaños de cuadrado, dos tamaños redondos, línea, goma, relleno y cuentagotas. Simetría, plantillas aleatorias y 60 pasos de historial.
- Retrato original de Jacinto procesado con código (foto con gafas y uniforme dibujado por polígonos), y alcalde personalizable con sprites dibujados por código. No se incluyen las fotos originales.
- Marcha militar original sintetizada con Web Audio, efectos y transición de entrada. El navegador requiere una primera interacción para activar audio.
- Por el cambio en dimensiones y posiciones, V0.3 inicia una partida local nueva y el servidor usa un espacio de sala nuevo (`classroom-v2`). No migra partidas antiguas.
- El servidor fue probado con una simulación local de Durable Objects; falta desplegarlo y probarlo con 20 usuarios reales. No se garantiza el equilibrio de precios o dificultad antes de pruebas con jugadores.

Pruebas: `node tools/test-engine.js`, `node tools/test-server.js`. Las pruebas de interfaz actualizadas están en `tools/test-v4.py` y requieren Python, Playwright y Chromium. `tools/bundle.py` reconstruye el HTML autónomo. `tools/poster.py`, `tools/portrait-v4.py` y `tools/pixel-font.py` documentan el proceso de arte programado; el retrato necesita la fotografía original, que no se distribuye con el proyecto.

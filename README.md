# The Battle of Jacinto 0.6 - despliegue facil

## Sin instalar nada (GitHub + Cloudflare Workers Free)

1. Descomprime el ZIP. Crea un repositorio nuevo en GitHub llamado `battle-of-jacinto` (puede ser privado). Sube los archivos y carpetas que contiene este ZIP, de modo que `wrangler.toml`, `package.json`, `public/` y `server/` esten en la raiz. No subas el ZIP sin descomprimir. El archivo JUGAR-LOCAL.html es opcional, solo para jugar sin servidor.
2. En https://dash.cloudflare.com/ entra en Workers & Pages > Create application > Import a repository / GitHub. Autoriza GitHub y selecciona el repositorio.
3. Nombre del Worker: `battle-of-jacinto`. Rama: `main`. Directorio raiz: vacio o `.`. Build command: vacio. Deploy command: `npx wrangler deploy` (por defecto). Si existe un campo Install command, deja el valor por defecto (`npm install`). Selecciona Save and Deploy. Cloudflare instala y ejecuta Wrangler por ti.
4. En el Worker publicado, Settings > Variables and Secrets > Add. Tipo Secret, nombre `ROOM_CODE`, valor una clave larga que solo compartiras con tus companeros. Deploy/Save. No pongas esa clave en GitHub.
5. Abre la URL HTTPS workers.dev que Cloudflare muestra. `/health` devuelve `ok: true` si el Worker responde. Desde la portada, Siguiente > Mundo privado. El servidor aparece ya rellenado; introduce el codigo de sala y crea un usuario con una contrasena nueva (no reutilices tus contrasenas personales). Prueba con otro navegador/jugador.

No se necesita GitHub Pages, dominio, Node.js local ni modificar config.js. El Worker sirve la web y la API WebSocket en la misma URL. El codigo de sala protege el acceso al mundo, no la portada publica. Si no quieres publicar el retrato, no compartas este proyecto sin consentimiento de la persona retratada.

Mantente en Workers Free. Durable Objects usa SQLite. Si se agotan cuotas gratuitas, las operaciones fallan; no se ha probado el despliegue real ni la carga con 20 usuarios. El paquete conserva el juego V0.6 y adapta solamente la publicacion y el origen de la API. Las pruebas de motor, servidor simulado y origen se ejecutan con `npm test` (opcional, no necesario para instalar).

Documentacion: https://developers.cloudflare.com/workers/ci-cd/builds/ ; https://developers.cloudflare.com/workers/static-assets/ ; https://developers.cloudflare.com/workers/configuration/secrets/ .

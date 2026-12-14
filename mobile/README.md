# App nativa ONLY FOOTBALL (Android e iPhone)

La app es la misma web (https://onlyfootball.pages.dev) dentro de una app nativa hecha con Capacitor.
Cualquier cambio publicado en la web llega a la app al momento, sin pasar por las tiendas.
Solo hay que volver a compilar cuando cambia algo de esta carpeta (iconos, permisos, plugins).

- `capacitor.config.json` — nombre, id (`es.onlyfootball.app`) y dirección de la web.
- `www/` — página de arranque y página «Sin conexión».
- `assets/` — icono y pantalla de inicio de origen (`npm run icons` regenera todos los tamaños).
- `android/`, `ios/` — proyectos nativos.

Lo nativo que usa la web está en `site/shim.js` (solo actúa dentro de la app):
descargas (dossier PDF, borrador .eml, contratos) → menú «Compartir / Guardar» del móvil; botón atrás de Android.

## Android
Cada cambio en `mobile/` lanza la acción de GitHub «App Android (prueba)», que deja el archivo
`OnlyFootball-android-prueba` (APK de prueba) en la pestaña Actions. Se instala en el móvil
permitiendo «instalar apps de origen desconocido». Para Google Play hará falta una versión firmada.

## iPhone (en el Mac)
1. Instalar Xcode (App Store) y Node 24 o superior (https://nodejs.org).
2. `git clone https://github.com/OnlyFootballES/onlyfootball-app` y `cd onlyfootball-app/mobile`
3. `npm ci` y luego `npx cap sync ios`
4. `npx cap open ios` → se abre Xcode.
5. En Xcode: proyecto App › Signing & Capabilities › Team = cuenta de Apple Developer de la agencia.
6. Con el iPhone conectado por cable: elegirlo arriba y pulsar ▶ para probar.
7. Para el equipo: Product › Archive › Distribute App › TestFlight.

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

## iPhone (compilado en la nube, sin Mac propio)
El MacBook Air de 2015 no puede instalar Xcode 26, que Apple exige desde abril de 2026.
La app de iPhone se compila con la acción de GitHub «App iPhone (TestFlight)» (`.github/workflows/ios.yml`),
que usa un Mac de GitHub con Xcode 26 y sube la versión a TestFlight.

Una sola vez, cuando la cuenta de Apple Developer esté activa:
1. App Store Connect › Usuarios y acceso › Integraciones › Claves de API de App Store Connect:
   crear una clave con acceso «Admin». Descargar el archivo AuthKey_XXXX.p8 (solo se puede descargar una vez).
2. Anotar el «Key ID», el «Issuer ID» y el ID de equipo (developer.apple.com › Cuenta › Membership › Team ID).
3. En App Store Connect › Apps › «+» crear la app: nombre «Only Football», ID de paquete `es.onlyfootball.app`, SKU `onlyfootball`.
4. En GitHub › Settings › Secrets and variables › Actions, crear los secretos
   APPLE_TEAM_ID, ASC_KEY_ID, ASC_ISSUER_ID y ASC_KEY_P8 (pegar el contenido entero del .p8).
5. Actions › «App iPhone (TestFlight)» › Run workflow. A los ~20 min la versión aparece en TestFlight.
6. En TestFlight (App Store Connect) añadir al equipo como probadores; cada uno instala la app TestFlight y acepta la invitación.

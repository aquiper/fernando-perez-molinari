/* ============================================================
   CONFIGURACIÓN DEL FORMULARIO DE CONTACTO  (¡todavía APAGADO!)
   Mientras ACTIVE sea false el formulario NO envía nada: solo
   muestra un aviso de demostración. Ver README.md para activarlo.
   ============================================================ */
window.SITE_CONFIG = {
  ACTIVE: false,

  // 1) CORREO — FormSubmit (gratis). Reemplazar por el "token" aleatorio que FormSubmit
  //    entrega al confirmar el correo de Fernando (así su e-mail no queda visible en el HTML).
  FORM_ENDPOINT: "https://formsubmit.co/ajax/REEMPLAZAR_CON_TOKEN_DE_FORMSUBMIT",

  // 2) AVISO AL TELÉFONO — ntfy.sh (gratis, push en la app ntfy para iOS/Android).
  //    Reemplazar por un nombre de tema largo y aleatorio; Fernando se suscribe a ese tema en la app.
  NTFY_URL: "https://ntfy.sh/REEMPLAZAR_CON_TEMA_ALEATORIO_LARGO",

  // Segundos mínimos entre cargar la página y enviar (anti-bots)
  MIN_SECONDS: 4
};

/* ============================================================
   Contact form configuration — the form is OFF (ACTIVE:false).
   While ACTIVE is false nothing is sent. The page also keeps the
   form hidden until lib.FORM_ACTIVE is True in _src/lib.py.
   See README.md before switching anything on.
   ============================================================ */
window.SITE_CONFIG = {
  ACTIVE: false,

  // 1) E-mail via FormSubmit (AJAX endpoint). Use the random token FormSubmit gives
  //    after confirming the address, so the address is not visible in the HTML.
  FORM_ENDPOINT: "https://formsubmit.co/ajax/REPLACE_WITH_FORMSUBMIT_TOKEN",

  // 2) Optional phone alert via ntfy.sh. Sends ONLY a generic text ("new message on the website"),
  //    never the sender's name, address or message. Leave empty ("") to disable.
  NTFY_URL: "",

  // Minimum seconds between page load and submit (simple bot protection)
  MIN_SECONDS: 4,
  // Request timeout in milliseconds
  TIMEOUT_MS: 15000
};

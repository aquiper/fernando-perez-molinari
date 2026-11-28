/* Contact form — ACTIVE. Messages go by e-mail via FormSubmit.
   Phone alerts are generic (no sender data) and fire only after FormSubmit accepts the message.
   This file is public: it holds no phone number, API key or other secret.
   ALERT_RELAY_URL (empty = off): optional server-side relay for WhatsApp alerts; the relay keeps the
   number and key as server secrets. See whatsapp-relay/README.md in the project folder. */
window.SITE_CONFIG = {
  ACTIVE: true,
  FORM_ENDPOINT: "https://formsubmit.co/ajax/condealas@web.de",
  NTFY_URL: "https://ntfy.sh/fpm-e1QXw23WYUCloLcevboMxTWngmXQ",
  ALERT_RELAY_URL: "",
  MIN_SECONDS: 4,
  TIMEOUT_MS: 15000
};

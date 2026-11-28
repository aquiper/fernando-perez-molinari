/* Contact form — ACTIVE. Messages go by e-mail via FormSubmit.
   Phone/WhatsApp alerts are generic and fire only after FormSubmit accepts the message.
   CALLMEBOT_APIKEY empty: WhatsApp alert is skipped. This file is public: do not put
   a phone number or API key here until they are needed, and know that anyone can read them. */
window.SITE_CONFIG = {
  ACTIVE: true,
  FORM_ENDPOINT: "https://formsubmit.co/ajax/condealas@web.de",
  NTFY_URL: "https://ntfy.sh/fpm-e1QXw23WYUCloLcevboMxTWngmXQ",
  CALLMEBOT_PHONE: "",
  CALLMEBOT_APIKEY: "",
  MIN_SECONDS: 4,
  TIMEOUT_MS: 15000
};

// Set this to the deployed Google Apps Script web app URL (see apps-script/Code.gs).
var ENDPOINT = "";
document.getElementById("intake").addEventListener("submit", function (e) {
  e.preventDefault();
  var f = e.target, s = document.getElementById("status");
  if (f.company_website.value) { return; } // honeypot
  var missing = [];
  f.querySelectorAll("[required]").forEach(function (el) {
    if (el.type === "radio") {
      if (!f.querySelector('input[name="' + el.name + '"]:checked') && missing.indexOf(el.name) < 0) missing.push(el.name);
    } else if (el.type === "checkbox" ? !el.checked : !el.value.trim()) { missing.push(el.name || el.id); }
  });
  if (missing.length) { s.textContent = "Please complete the required fields."; var m = f.querySelector('[name="' + missing[0] + '"]'); if (m) m.focus(); return; }
  if (!ENDPOINT) { s.textContent = "Preview only: the form is not connected to storage yet."; return; }
  var btn = f.querySelector("button[type=submit]"); btn.disabled = true; s.textContent = "Sending...";
  var body = new URLSearchParams(new FormData(f));
  fetch(ENDPOINT, { method: "POST", body: body })
    .then(function (r) { return r.json(); })
    .then(function (j) { if (!j.ok) { throw new Error(); } f.reset(); s.textContent = "Thank you. Your request was received."; })
    .catch(function () { s.textContent = "Something went wrong. Please try again."; })
    .then(function () { btn.disabled = false; });
});

// Bound to a PRIVATE Google Sheet owned by the J2 Google account.
// Deploy: Extensions > Apps Script > Deploy > Web app, execute as: Me, access: Anyone.
var HEADERS = ["Timestamp","first_name","last_name","email","phone","property_address","borough","relationship","other_rep","property_zip","mailing_address","owner_name","signer","family_type","kitchens","bathrooms","bedrooms","other_rooms","stories","year_built","garage_spaces","outdoor_spaces","basement","condition","occupancy","alteration","discrepancies","nonres_rental","nonres_desc","purchased_2y","seller_info","contract_to_sell","buyer_info","listed","asking_price","refinanced","refi_info","refi_appraisal","construction","permits","construction_desc","appraised_2y","prior_appeal","revised_notice","other_circumstances","comments","contact_pref","consent"];
var REQUIRED = ["first_name","last_name","email","property_address","borough","relationship","other_rep","property_zip","consent"];
function doPost(e) {
  var p = e.parameter || {};
  if (p.company_website) return out({ok:true});            // honeypot
  for (var i = 0; i < REQUIRED.length; i++) if (!p[REQUIRED[i]]) return out({ok:false});
  var lock = LockService.getScriptLock(); lock.waitLock(10000);
  try {
    var sh = SpreadsheetApp.getActiveSpreadsheet().getSheets()[0];
    if (sh.getLastRow() === 0) sh.appendRow(HEADERS);
    var row = HEADERS.map(function (h) {
      if (h === "Timestamp") return new Date();
      var v = String(p[h] || "").slice(0, 2000);
      return /^[=+\-@]/.test(v) ? "'" + v : v;              // block formula injection
    });
    sh.appendRow(row);
  } finally { lock.releaseLock(); }
  return out({ok:true});
}
function out(o){ return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }

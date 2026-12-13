// 4C House WhatsApp assistant: lead log and email alerts (Google Apps Script)
// Paste into a Google Sheet: Extensions → Apps Script. See SETUP.md.

const SECRET = "PASTE-THE-SAME-RANDOM-TEXT-AS-SHEET_SECRET";
const ALERT_EMAIL = "hello@4chouse.com";
const HEADERS = ["Phone", "WhatsApp name", "Name", "Company", "Industry", "Team size", "Main problem", "Language", "Stage", "Notes", "Last message", "First seen", "Last update", "Last alert"];

// Website form auto-reply. The reply is sent from the Google account that owns this script,
// so the script must belong to hello@4chouse.com.
const BOOKING_LINK = "https://calendar.app.google/R2B8xcipzy4drRqq7";
const WA_LINK = "https://wa.me/971524534410";
const DAILY_REPLY_CAP = 60;   // stops the form being used to flood inboxes
const WEB_HEADERS = ["Time", "Name", "Company", "WhatsApp", "Email", "Industry", "Team size", "Package", "Wants more of", "Came from", "Campaign", "Page", "Auto-reply"];

function doPost(e) {
  const data = JSON.parse(e.postData.contents);
  if (data.source === "website") return websiteLead_(data);
  if (data.secret !== SECRET) return ContentService.createTextOutput("forbidden");

  const sheet = getSheet_("Leads", HEADERS);
  const values = sheet.getDataRange().getValues();
  const digits = v => String(v).replace(/\D/g, "");
  let row = values.findIndex((r, i) => i > 0 && digits(r[0]) === digits(data.phone)) + 1;
  const now = new Date();
  const lead = data.lead || {};
  const existing = row ? values[row - 1] : [];
  const pick = (val, idx) => (val !== undefined && val !== "" ? val : existing[idx] || "");
  const phoneText = "'" + data.phone; // the apostrophe makes Sheets keep "+971..." as text
  const record = [
    phoneText, data.profileName || existing[1] || "",
    pick(lead.name, 2), pick(lead.company, 3), pick(lead.industry, 4), pick(lead.team_size, 5),
    pick(lead.main_problem, 6), pick(lead.language, 7), pick(lead.stage, 8), pick(lead.notes, 9),
    data.lastMessage || existing[10] || "", existing[11] || now, now,
    data.alert ? data.alert.reason + ": " + data.alert.summary : existing[13] || "",
  ];
  if (row) sheet.getRange(row, 1, 1, record.length).setValues([record]);
  else sheet.appendRow(record);

  if (data.alert) {
    getSheet_("Alerts", ["Time", "Phone", "Reason", "Summary"]).appendRow([now, phoneText, data.alert.reason, data.alert.summary]);
    const who = [lead.name || data.profileName, lead.company].filter(String).join(", ") || data.phone;
    MailApp.sendEmail({
      to: ALERT_EMAIL,
      subject: "WhatsApp lead: " + who + " (" + data.alert.reason + ")",
      body: data.alert.summary + "\n\nPhone: " + data.phone + "\nOpen chat: https://wa.me/" + data.phone.replace(/\D/g, "") +
            "\nStage: " + (lead.stage || "") + "\nLast message: " + (data.lastMessage || "") + "\n\nLead sheet: " + SpreadsheetApp.getActiveSpreadsheet().getUrl(),
    });
  }
  return ContentService.createTextOutput("ok");
}

function getSheet_(name, headers) {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  let sh = ss.getSheetByName(name);
  if (!sh) {
    sh = ss.insertSheet(name);
    sh.appendRow(headers);
    sh.setFrozenRows(1);
    sh.getRange(1, 1, 1, headers.length).setFontWeight("bold");
  }
  return sh;
}

// Run once from the editor (select testSetup → Run) to check the sheet and the alert email work.
function testSetup() {
  doPost({ postData: { contents: JSON.stringify({
    secret: SECRET, phone: "+971500000000", profileName: "Setup test",
    lead: { name: "Test lead", company: "Test company", stage: "new" },
    alert: { reason: "other", summary: "Test alert from setup. You can delete this row." },
    lastMessage: "Hello, this is a test",
  }) } });
}

// A booking-form submission from 4chouse.com: log it and send the visitor the booking link.
function websiteLead_(d) {
  const clean = (v, n) => String(v || "").replace(/[\r\n<>]+/g, " ").trim().slice(0, n || 200);
  if (d._gotcha) return ContentService.createTextOutput("ok");   // filled in by bots only
  const email = clean(d.email, 120).toLowerCase();
  const lead = {
    name: clean(d.name, 80), company: clean(d.company, 120), phone: clean(d.phone, 40),
    industry: clean(d.industry, 60), team: clean(d.team_size, 40), pkg: clean(d.package, 40),
    wants: clean(d.headache, 1000), from: clean([d.utm_source, d.utm_medium].filter(Boolean).join(" / "), 80),
    campaign: clean([d.utm_campaign, d.utm_content].filter(Boolean).join(" / "), 120), page: clean(d.page, 200),
  };
  let status = "not sent";
  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) status = "bad email";
    else {
      const cache = CacheService.getScriptCache();
      const props = PropertiesService.getScriptProperties();
      const day = Utilities.formatDate(new Date(), "Asia/Dubai", "yyyy-MM-dd");
      const sentToday = props.getProperty("replies-" + day) === null ? 0 : Number(props.getProperty("replies-" + day));
      if (cache.get("r:" + email)) status = "skipped: already sent today";
      else if (sentToday >= DAILY_REPLY_CAP) status = "skipped: daily cap";
      else {
        sendWelcome_(email, lead);
        cache.put("r:" + email, "1", 21600);
        props.setProperty("replies-" + day, String(sentToday + 1));
        status = "sent";
      }
    }
    getSheet_("Website leads", WEB_HEADERS).appendRow([new Date(), lead.name, lead.company, "'" + lead.phone, email,
      lead.industry, lead.team, lead.pkg, lead.wants, lead.from, lead.campaign, lead.page, status]);
  } finally {
    lock.releaseLock();
  }
  return ContentService.createTextOutput("ok");
}

function sendWelcome_(email, lead) {
  const first = (lead.name.split(" ")[0] || "there");
  const forCo = lead.company ? " for " + lead.company : "";
  const esc = s => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  const text =
    "Hi " + first + ",\n\n" +
    "Thanks for your request. I'm Kunal, founder of 4C House.\n\n" +
    "Pick a time for your free 30-minute content call:\n" + BOOKING_LINK + "\n\n" +
    "On the call we look at what you post now, what your customers respond to, and what a month of content from us would look like" + forCo + ". " +
    "You leave with ideas you can use, whether you hire us or not.\n\n" +
    "Before we talk, have a look at recent work:\n" +
    "Instagram: https://www.instagram.com/4c.house/\n" +
    "Showreel: https://4chouse.com/#showreel\n\n" +
    "Prefer WhatsApp? Message us on +971 52 453 4410: " + WA_LINK + "\n\n" +
    "Kunal Chopra\nFounder, 4C House of Advertising\n4chouse.com · Dubai";
  const a = (href, label) => '<a href="' + href + '" style="color:#0a7d93">' + label + "</a>";
  const html =
    '<div style="font:15px/1.6 Arial,Helvetica,sans-serif;color:#1a1a1a;max-width:560px">' +
    "<p>Hi " + esc(first) + ",</p>" +
    "<p>Thanks for your request. I'm Kunal, founder of 4C House.</p>" +
    '<p><a href="' + BOOKING_LINK + '" style="display:inline-block;padding:12px 22px;border-radius:999px;background:#00d9ff;color:#0b0b0b;font-weight:bold;text-decoration:none">Pick a time for your call</a></p>' +
    "<p>It's a free 30-minute content call. We look at what you post now, what your customers respond to, and what a month of content from us would look like" + esc(forCo) + ". You leave with ideas you can use, whether you hire us or not.</p>" +
    "<p>Before we talk, have a look at recent work on " + a("https://www.instagram.com/4c.house/", "Instagram") + " and in our " + a("https://4chouse.com/#showreel", "showreel") + ".</p>" +
    "<p>Prefer WhatsApp? " + a(WA_LINK, "Message us on +971 52 453 4410") + ".</p>" +
    "<p>Kunal Chopra<br>Founder, 4C House of Advertising<br>" + a("https://4chouse.com", "4chouse.com") + " · Dubai</p></div>";
  MailApp.sendEmail({ to: email, subject: "Your content call with 4C House: pick a time", body: text, htmlBody: html, name: "Kunal at 4C House", replyTo: ALERT_EMAIL });
}

// Run once from the editor (select testWebsiteLead → Run) after adding the code: it sends the auto-reply to hello@ itself.
function testWebsiteLead() {
  websiteLead_({ source: "website", name: "Setup Test", company: "Test company", email: ALERT_EMAIL, phone: "+971500000000",
    industry: "Other", team_size: "1-10 people", package: "Not sure yet", headache: "Test from setup. You can delete this row.", page: "https://4chouse.com/" });
}

"""Builds the DOC-007 static mock-ups from one shared app shell. Run: python3 build.py"""
from pathlib import Path

HERE = Path(__file__).parent
I = {  # simple line icons
    "menu": '<path d="M4 6h16M4 12h16M4 18h16"/>', "search": '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
    "bell": '<path d="M6 8a6 6 0 1 1 12 0c0 7 3 8 3 8H3s3-1 3-8"/><path d="M10 20a2 2 0 0 0 4 0"/>',
    "help": '<circle cx="12" cy="12" r="9"/><path d="M9.5 9a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.7M12 17h.01"/>',
    "gear": '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-2.9 1.2V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-2.9-1.2l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1A1.7 1.7 0 0 0 3 14H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.2-2.9l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1A1.7 1.7 0 0 0 10 3V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 2.9 1.2l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0 1.2 2.9H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>',
    "home": '<path d="M3 11 12 4l9 7v9h-6v-6H9v6H3z"/>', "users": '<circle cx="9" cy="8" r="4"/><path d="M2 21a7 7 0 0 1 14 0M17 11a3 3 0 1 0 0-6M22 21a6 6 0 0 0-4-5.6"/>',
    "queue": '<path d="M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01"/>', "bed": '<path d="M3 18V6M3 14h18v4M21 14v-3a3 3 0 0 0-3-3h-7v6"/><circle cx="7" cy="10" r="2"/>',
    "bill": '<path d="M6 3h12v18l-3-2-3 2-3-2-3 2z"/><path d="M9 8h6M9 12h6"/>', "pill": '<rect x="3" y="9" width="18" height="6" rx="3" transform="rotate(-45 12 12)"/><path d="m9 9 6 6"/>',
    "lab": '<path d="M9 3h6M10 3v6L4 20h16L14 9V3"/>', "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
    "chev": '<path d="m6 9 6 6 6-6"/>', "more": '<circle cx="12" cy="5" r="1"/><circle cx="12" cy="12" r="1"/><circle cx="12" cy="19" r="1"/>',
    "x": '<path d="M6 6l12 12M18 6 6 18"/>', "plus": '<path d="M12 5v14M5 12h14"/>', "grip": '<path d="M9 6h.01M15 6h.01M9 12h.01M15 12h.01M9 18h.01M15 18h.01"/>',
    "building": '<path d="M4 21V5l8-2v18M12 9h8v12M8 8h.01M8 12h.01M8 16h.01M16 13h.01M16 17h.01"/>', "sliders": '<path d="M4 6h10M18 6h2M4 12h4M12 12h8M4 18h12M20 18h0"/><circle cx="16" cy="6" r="2"/><circle cx="10" cy="12" r="2"/><circle cx="18" cy="18" r="2"/>',
    "list": '<path d="M9 6h12M9 12h12M9 18h12M4 6h1M4 12h1M4 18h1"/>', "flow": '<rect x="3" y="3" width="6" height="6" rx="1"/><rect x="15" y="15" width="6" height="6" rx="1"/><path d="M6 9v4a2 2 0 0 0 2 2h7"/>',
    "lock": '<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>', "key": '<circle cx="8" cy="15" r="4"/><path d="m11 12 9-9M17 6l3 3"/>',
    "audit": '<path d="M9 3h6v4H9zM5 5h4M15 5h4v16H5V5"/><path d="m9 14 2 2 4-4"/>', "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2"/>', "keyb": '<rect x="2" y="6" width="20" height="12" rx="2"/><path d="M6 10h.01M10 10h.01M14 10h.01M18 10h.01M7 14h10"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>', "out": '<path d="M15 4h4v16h-4M10 8l-4 4 4 4M6 12h10"/>',
    "check": '<path d="m5 12 5 5 9-10"/>', "copy": '<rect x="9" y="9" width="12" height="12" rx="2"/><path d="M5 15H4a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v1"/>', "print": '<path d="M6 9V3h12v6M6 18H4v-7h16v7h-2M8 14h8v7H8z"/>', "alert": '<circle cx="12" cy="12" r="9"/><path d="M12 8v5M12 16h.01"/>', "inbox": '<path d="M3 13h5l2 3h4l2-3h5M5 5h14l2 8v6H3v-6z"/>',
    "refresh": '<path d="M20 11a8 8 0 1 0-2.3 5.7M20 4v7h-7"/>',
}


def ic(name):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true">{I[name]}</svg>'


NAV = [("home", "Home"), ("users", "Patients"), ("queue", "OPD queue"), ("bed", "Admissions and beds"),
       ("bill", "Billing"), ("pill", "Pharmacy"), ("lab", "Laboratory"), ("chart", "Reports")]


def shell(title, body, active=None, gear=False, avatar=False, overlay=""):
    nav = "".join(
        f'<a href="#" class="{"active" if label == active else ""}"{" aria-current=page" if label == active else ""}>{ic(i)}<span>{label}</span>'
        + ('<em class="count" aria-label="18 waiting">18</em>' if label == "OPD queue" else "") + "</a>" for i, label in NAV)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} - Arkaa HMS design</title><link rel="stylesheet" href="design.css"></head><body>
<header class="topbar">
  <button class="icon-btn menu-btn" aria-label="Open navigation">{ic("menu")}</button>
  <div class="logo"><i></i>Arkaa</div>
  <button class="facility" aria-label="Switch facility">{ic("building")}<span class="fname">City Care Hospital, Pune</span>{ic("chev")}</button>
  <div class="search" role="search">{ic("search")}<span>Search patients, bills, screens</span><kbd>Ctrl K</kbd></div>
  <div class="spacer"></div>
  <div class="online" title="Connected">  <span>Online</span></div>
  <button class="icon-btn" aria-label="Notifications, 3 unread">{ic("bell")}<i class="dot"></i></button>
  <button class="icon-btn help" aria-label="Help">{ic("help")}</button>
  <button class="icon-btn{" open" if gear else ""}" aria-label="Administration" aria-expanded="{str(gear).lower()}">{ic("gear")}</button>
  <button class="avatar" aria-label="Account menu" aria-expanded="{str(avatar).lower()}">AS</button>
</header>
<div class="layout"><nav class="nav" aria-label="Main">{nav}<a href="#" class="collapse">{ic("menu")}<span>Collapse</span></a></nav>
<main>{body}</main></div>{overlay}
</body></html>"""


def head(page, sub, actions=""):
    crumb = f'<div class="crumb"><a href="#">Administration</a> / {page}</div>' if page else ""
    return f'{crumb}<div class="page-head"><div><h1>{page or "Good morning, Dr Asha"}</h1><p>{sub}</p></div><div class="actions">{actions}</div></div>'


def table(cols, rows, sorted_col=0):
    th = "".join(f'<th class="{"sorted" if i == sorted_col else ("sort" if c else "")}" scope="col">{c}</th>' for i, c in enumerate(cols))
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="table-wrap"><table class="grid"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def st(cls, text):
    return f'<span class="status {cls}">{text}</span>'


def rowmenu(label):
    return f'<button class="icon-btn row-menu" aria-label="Actions for {label}">{ic("more")}</button>'


def pager(n):
    return f'<div class="pager"><span>Showing 1 to {n} of {n}</span><span class="spacer"></span><button class="btn btn-quiet">Previous</button><button class="btn btn-secondary">1</button><button class="btn btn-quiet">Next</button></div>'


# 1. Home with app shell and avatar menu
queue = [("09:10", "Ravi Kulkarni<span class=sub>M, 42 &middot; UHID 100245</span>", "General Medicine", "Dr Asha Sharma", st("s-wait", "Waiting")),
         ("09:20", "Meera Joshi<span class=sub>F, 35 &middot; UHID 100311</span>", "Paediatrics", "Dr Neel Rao", st("s-info", "With doctor")),
         ("09:25", "Imran Shaikh<span class=sub>M, 58 &middot; UHID 100322</span>", "Cardiology", "Dr Asha Sharma", st("s-bill", "Billing")),
         ("09:40", "Sunita Pawar<span class=sub>F, 29 &middot; UHID 100340</span>", "Gynaecology", "Dr Kavya Iyer", st("s-ok", "Completed")),
         ("09:45", "Arjun Desai<span class=sub>M, 61 &middot; UHID 100356</span>", "Orthopaedics", "Dr Neel Rao", st("s-wait", "Waiting"))]
kpis = "".join(f'<div class="card kpi"><small>{a}</small><b>{b}</b><em>{c}</em></div>' for a, b, c in
               [("OPD visits today", "64", "12 more than yesterday"), ("Waiting now", "18", "Average wait 14 min"),
                ("Admitted", "42", "6 beds free"), ("Collections today", "&#8377; 1,84,200", "On track")])
home_body = head(None, "Tuesday, 22 December &middot; City Care Hospital, Pune",
                 f'<button class="btn btn-secondary">Book appointment</button><button class="btn btn-primary">{ic("plus")}Register patient</button>') + f"""
<div class="kpis">{kpis}</div>
<section class="card"><div class="card-head"><h2>OPD queue</h2>
<button class="chip-filter on">All<b>18</b></button><button class="chip-filter">Waiting<b>9</b></button><button class="chip-filter">With doctor<b>5</b></button><button class="chip-filter">Billing<b>4</b></button></div>
{table(["Time", "Patient", "Department", "Doctor", "Status"], queue)}</section>"""
avatar_menu = f"""<div class="popover avatar-menu" role="menu" aria-label="Account">
<header><b>Dr Asha Sharma</b><small>asha.sharma@citycare.example &middot; Consultant</small></header>
<div class="menu-item" role="menuitem">{ic("user")}My profile</div>
<div class="menu-item" role="menuitem">{ic("sun")}Theme</div>
<div class="seg"><span class="on">Light</span><span>Dark</span><span>High contrast</span></div>
<div class="menu-item" role="menuitem">{ic("sliders")}Preferences<span class="val">Compact</span></div>
<div class="menu-item" role="menuitem">{ic("keyb")}Keyboard shortcuts<span class="val"><kbd>?</kbd></span></div>
<div class="menu-item" role="menuitem">{ic("globe")}Language<span class="val">English</span></div>
<div class="divider"></div>
<div class="menu-item" role="menuitem">{ic("out")}Sign out</div></div>"""

def pref(label, options, on, hint):
    segs = "".join(f'<span class="on" aria-checked="true" role="radio">{o}</span>' if o == on else f'<span role="radio" aria-checked="false">{o}</span>' for o in options)
    return f'<div class="field" role="radiogroup" aria-label="{label}"><label>{label}</label><div class="seg">{segs}</div><div class="hint">{hint}</div></div>'


# 1b. Preferences dialog (avatar menu > Preferences; WEB-032, kept on this device per user)
preferences = f"""<div class="scrim"></div><div class="confirm prefs" role="dialog" aria-modal="true" aria-labelledby="pref-t" aria-describedby="pref-d"><h2 id="pref-t">Preferences</h2>
<p id="pref-d">How screens look for you on this device. Other people using this device keep their own.</p>
{pref("Density", ["Compact", "Comfortable"], "Compact", "Compact shows more rows on a laptop. Comfortable gives larger targets for touch.")}
{pref("Text size", ["Small", "Default", "Large"], "Default", "Applies to every screen. Grids also keep their own text size.")}
{pref("Reduce motion", ["Follow device", "On", "Off"], "Follow device", "On removes movement from drawers, menus and messages.")}
<div class="row"><button class="btn btn-secondary">Reset to defaults</button><button class="btn btn-secondary">Cancel</button><button class="btn btn-primary">Save</button></div></div>"""

# 2. Administration panel
groups = [("building", "Organisation", "Hospital profile, facilities, departments, wards and beds"),
          ("users", "Users and roles", "Invite staff, assign roles, reset passwords"),
          ("sliders", "Settings", "Configuration Centre for billing, numbering, patients and sessions"),
          ("list", "Masters", "Global Indicators and number series"),
          ("flow", "Workflows", "Approval and care pathways, runs and history"),
          ("lock", "Security and sign-in", "Password rules and single sign-on"),
          ("key", "Licences", "Modules in use, seats and renewal date"),
          ("audit", "Audit log", "Who changed what, and when")]
LINKS = {"Organisation": "03-organisation", "Users and roles": "04-users-and-roles", "Settings": "05-settings",
         "Masters": "06-masters-global-indicators", "Workflows": "08-workflows", "Security and sign-in": "09-security-and-sign-in",
         "Licences": "10-licences", "Audit log": "11-audit-log"}
mega = '<div class="scrim"></div><div class="popover mega" role="menu" aria-label="Administration"><h4>Administration</h4>' + "".join(
    f'<a class="group{" hl" if n == 1 else ""}" role="menuitem" href="{LINKS[t]}.html"><span class="ic">{ic(i)}</span><span><b>{t}</b><small>{d}</small></span></a>' for n, (i, t, d) in enumerate(groups)) + "</div>"

# 3. Organisation
def field(label, value, req=False, hint=""):
    return f'<div class="field"><label>{label}{" <span class=req>*</span>" if req else ""}</label><input class="input" value="{value}">' + (f'<div class="hint">{hint}</div>' if hint else "") + "</div>"


org_body = head("Organisation", "Your hospital group, its facilities and how it appears on bills and reports.",
                '<button class="btn btn-primary">Save</button>') + f"""
<section class="card" style="margin-bottom:16px">
<div class="section"><h3>Hospital profile</h3><div class="form-grid">{field("Legal name", "City Care Health Pvt Ltd", True)}{field("Display name", "City Care", True, "Shown in the top bar and on printed documents")}{field("Registration number", "MH-PN-2019-0042")}{field("Time zone", "India Standard Time (UTC+05:30)")}</div></div>
<div class="section"><h3>Contact</h3><div class="form-grid">{field("Email", "admin@citycare.example", True)}{field("Phone", "+91 20 4000 1000")}{field("Address", "12 Station Road")}{field("City", "Pune")}</div></div>
<div class="section" style="border:0"><h3>Tax and billing</h3><div class="form-grid">{field("GSTIN", "27ABCDE1234F1Z5", hint="15 characters, from your GST certificate")}{field("Billing currency", "Indian Rupee")}</div></div></section>
<section class="card"><div class="card-head"><h2>Facilities</h2><span class="spacer"></span><button class="btn btn-secondary">{ic("plus")}Add facility</button></div>
{table(["Name", "City", "Departments", "Beds", "Status", ""], [("City Care Hospital", "Pune", "14", "120", st("s-ok", "Active"), rowmenu("City Care Hospital")), ("City Care Clinic Baner", "Pune", "4", "0", st("s-ok", "Active"), rowmenu("City Care Clinic Baner")), ("City Care Nashik", "Nashik", "9", "60", st("s-off", "Inactive"), rowmenu("City Care Nashik"))])}</section>
<div class="savebar"><span>2 unsaved changes</span><button class="btn btn-secondary">Cancel</button><button class="btn btn-primary">Save</button></div>"""
fac_drawer = f"""<div class="scrim"></div><aside class="drawer" role="dialog" aria-label="Add facility"><header><h2>Add facility</h2><button class="icon-btn" aria-label="Close">{ic("x")}</button></header>
<div class="body">{field("Facility name", "", True)}{field("City", "", True)}{field("Phone", "")}{field("Beds", "0", hint="You can add wards and beds after saving")}</div>
<footer><button class="btn btn-secondary">Cancel</button><button class="btn btn-primary">Add facility</button></footer></aside>"""

# 4. Users and roles
users = [("Asha Sharma<span class=sub>asha.sharma@citycare.example</span>", "Consultant", "City Care Hospital", "Today, 09:02", st("s-ok", "Active")),
         ("Neel Rao<span class=sub>neel.rao@citycare.example</span>", "Consultant", "City Care Hospital", "Today, 08:47", st("s-ok", "Active")),
         ("Priya Nair<span class=sub>priya.nair@citycare.example</span>", "Front desk", "City Care Clinic Baner", "Yesterday", st("s-ok", "Active")),
         ("Rahul Verma<span class=sub>rahul.verma@citycare.example</span>", "Billing officer", "City Care Hospital", "Never", st("s-wait", "Invited")),
         ("Kavya Iyer<span class=sub>kavya.iyer@citycare.example</span>", "Consultant", "City Care Nashik", "12 Dec", st("s-off", "Locked"))]
users = [r + (rowmenu(r[0].split("<")[0]),) for r in users]
users_body = head("Users and roles", "People who can sign in, what they can do and where.",
                  f'<button class="btn btn-primary">{ic("plus")}Invite user</button>') + f"""
<div class="tabs"><a href="#" class="on">Users</a><a href="#">Roles</a></div>
<section class="card"><div class="toolbar"><input class="input" placeholder="Search by name or email" aria-label="Search users">
<button class="chip-filter on">All<b>42</b></button><button class="chip-filter">Active<b>36</b></button><button class="chip-filter">Invited<b>4</b></button><button class="chip-filter">Locked<b>2</b></button></div>
{table(["Name", "Role", "Facility", "Last sign-in", "Status", ""], users)}{pager(5)}</section>"""
invite = f"""<div class="scrim"></div><aside class="drawer" role="dialog" aria-label="Invite user"><header><h2>Invite user</h2><button class="icon-btn" aria-label="Close">{ic("x")}</button></header>
<div class="body">{field("Full name", "", True)}{field("Work email", "", True, "An invitation link is sent to this address")}{field("Role", "Front desk", True)}{field("Facilities", "City Care Hospital")}</div>
<footer><button class="btn btn-secondary">Cancel</button><button class="btn btn-primary">Send invitation</button></footer></aside>"""

# 4c/4d. User account actions (WEB-025): unlock, password reset link, disable with confirmation
def acct(label, desc, button):
    return f'<div class="setting"><div><b>{label}</b><p>{desc}</p></div>{button}</div>'
account = f"""<div class="scrim"></div><aside class="drawer" role="dialog" aria-label="Kavya Iyer"><header><h2>Kavya Iyer</h2><button class="icon-btn" aria-label="Close">{ic("x")}</button></header>
<div class="body"><dl class="acct-facts"><dt>Work email</dt><dd>kavya.iyer@citycare.example</dd><dt>Role</dt><dd>Consultant</dd><dt>Facility</dt><dd>City Care Nashik</dd><dt>Status</dt><dd>{st("s-off", "Locked")}</dd></dl>
<div class="acct-note" role="note">{ic("lock")}<span>Locked after 5 failed sign-in attempts on 12 Dec 2026, 18:40.</span></div>
<h3 class="acct-head">Account</h3>
{acct("Unlock", "Kavya can sign in again with her current password.", '<button class="btn btn-secondary">Unlock</button>')}
{acct("Send password reset", "Emails a link to her work email. No password is shown or sent from this screen.", '<button class="btn btn-secondary">Send reset link</button>')}
{acct("Disable", "Stops every way of signing in. Her records and history are kept.", '<button class="btn btn-danger-quiet">Disable user</button>')}
<p class="acct-foot">Password actions apply to staff who sign in with a password. Every action is recorded in the audit log.</p></div>
<footer><button class="btn btn-secondary">Close</button></footer></aside>"""
disable = account + f"""<div class="scrim top"></div><div class="confirm" role="alertdialog" aria-modal="true" aria-labelledby="dis-t" aria-describedby="dis-d"><h2 id="dis-t">Disable Kavya Iyer?</h2>
<p id="dis-d">She can no longer sign in. Her records and history are kept, and you can enable her again later.</p>
<div class="row"><button class="btn btn-secondary">Cancel</button><button class="btn btn-danger">Disable user</button></div></div>"""

# 5. Settings
mods = [("Billing", "Invoices, discounts, rounding", True), ("Numbering", "Patient, bill and receipt numbers", False), ("Patients", "Registration rules and duplicates", False), ("Session", "Sign-in timeout and devices", False)]
modlist = '<nav class="card list" aria-label="Setting groups">' + "".join(f'<a href="#" class="{"on" if on else ""}">{n}<small>{d}</small></a>' for n, d, on in mods) + "</nav>"
def setting(label, desc, control, meta):
    return f'<div class="setting"><div><b>{label}</b><p>{desc}</p></div>{control}<div class="meta">{meta}</div></div>'
settings_body = head("Settings", "Configuration Centre: how the hospital system behaves. Changes apply to all facilities.") + f"""
<div class="split">{modlist}<section class="card"><div class="card-head"><h2>Billing</h2></div>
{setting("Allow discounts at the counter", "Front desk can apply a discount up to the limit below.", '<span class="switch on" role="switch" aria-checked="true" aria-label="Allow discounts at the counter"></span>', "Changed by Asha Sharma, 18 Dec 2026 14:20")}
{setting("Maximum counter discount", "Larger discounts need approval from a billing officer.", '<span class="unit"><input class="input" value="10" aria-label="Maximum counter discount"> %</span>', "Changed by Asha Sharma, 18 Dec 2026 14:20")}
{setting("Round bill totals", "Round the final amount to the nearest rupee.", '<select class="input" aria-label="Round bill totals"><option>Nearest rupee</option></select>', "Default value")}
{setting("Bill payment due", "Days a credit bill stays open before it shows as overdue.", '<span class="unit"><input class="input" value="30" aria-label="Bill payment due"> days</span>', "Changed by Rahul Verma, 2 Dec 2026 11:05")}
</section></div>
<div class="savebar"><span>1 unsaved change</span><button class="btn btn-secondary">Cancel</button><button class="btn btn-primary">Save</button></div>"""

# 6. Masters
inds = [("Gender", "6 values", False), ("Blood group", "8 values", True), ("Marital status", "5 values", False), ("Visit type", "4 values", False), ("Payment mode", "6 values", False)]
indlist = '<nav class="card list" aria-label="Global Indicators">' + "".join(f'<a href="#" class="{"on" if on else ""}">{n}<small>{d}</small></a>' for n, d, on in inds) + "</nav>"
grip = f'<span class="handle" aria-label="Drag to reorder">{ic("grip")}</span>'
vals = [(grip, "A positive", st("s-ok", "Active"), rowmenu("A positive")), (grip, "A negative", st("s-ok", "Active"), rowmenu("A negative")),
        (grip, '<span class="edit"><input class="input" value="B positive" aria-label="Value name"></span>', st("s-ok", "Active"), '<button class="btn btn-secondary">Cancel</button> <button class="btn btn-primary">Save</button>'),
        (grip, "B negative", st("s-ok", "Active"), rowmenu("B negative")), (grip, "O positive", st("s-ok", "Active"), rowmenu("O positive")),
        (grip, "Unknown", st("s-off", "Inactive"), rowmenu("Unknown"))]
masters_body = head("Masters", "Global Indicators: the choice lists used on every form.") + f"""
<div class="split">{indlist}<section class="card"><div class="card-head"><h2>Blood group</h2><span class="spacer"></span><button class="btn btn-primary">{ic("plus")}Add value</button></div>
{table(["", "Value", "Status", ""], vals, sorted_col=-1)}<div class="pager">Drag a row to change the order shown on forms.</div></section></div>
<div class="toasts"><div class="toast" role="status">{ic("check")}<div><b>Value saved</b><small>"A negative" is now second in the list.</small></div></div></div>"""

# 7. States
skel = "".join("<tr>" + "".join('<td><div class="skeleton"></div></td>' for _ in range(4)) + "</tr>" for _ in range(3))
states_body = head("Users and roles", "Table states and save messages used on every screen.") + f"""
<div class="states-grid">
<section class="card"><div class="card-head"><h2>Empty</h2></div><div class="state"><span class="ic">{ic("inbox")}</span><b>No users yet</b>Invite your first colleague to get started.<br><br><button class="btn btn-primary">{ic("plus")}Invite user</button></div></section>
<section class="card"><div class="card-head"><h2>Loading</h2></div><div class="table-wrap"><table class="grid" aria-busy="true"><thead><tr><th>Name</th><th>Role</th><th>Facility</th><th>Status</th></tr></thead><tbody>{skel}</tbody></table></div></section>
<section class="card"><div class="card-head"><h2>Error</h2></div><div class="state error" role="alert"><span class="ic">{ic("alert")}</span><b>Users could not be loaded</b>Check the connection and try again. Your changes are kept.<br><br><button class="btn btn-secondary">Try again</button></div></section>
</div>
<div class="toasts"><div class="toast" role="status">{ic("check")}<div><b>Changes saved</b><small>Organisation profile updated.</small></div></div>
<div class="toast err" role="alert">{ic("alert")}<div><b>Could not save</b><small>The GSTIN must have 15 characters. Nothing was changed.</small></div></div></div>"""

# 8. Workflows
flows = [("Patient registration approval", "Patients", "3", "Today, 09:12", st("s-ok", "Active")),
         ("Bill discount approval", "Billing", "2", "Today, 08:55", st("s-ok", "Active")),
         ("Admission to bed allocation", "Admissions and beds", "4", "Yesterday", st("s-ok", "Active")),
         ("Discharge summary sign-off", "Admissions and beds", "3", "Never", st("s-off", "Draft"))]
flows = [r + (rowmenu(r[0]),) for r in flows]
workflows_body = head("Workflows", "Approval and care pathways the system follows, and how each run went.",
                      f'<button class="btn btn-primary">{ic("plus")}New workflow</button>') + f"""
<div class="tabs"><a href="#" class="on">Library</a><a href="#">Runs</a></div>
<section class="card"><div class="toolbar"><input class="input" placeholder="Search workflows" aria-label="Search workflows">
<button class="chip-filter on">All<b>4</b></button><button class="chip-filter">Active<b>3</b></button><button class="chip-filter">Draft<b>1</b></button></div>
{table(["Name", "Area", "Steps", "Last run", "Status", ""], flows)}{pager(4)}</section>"""

# 9. Security and sign-in
security_body = head("Security and sign-in", "How staff sign in and how strong passwords must be.",
                     '<button class="btn btn-primary">Save</button>') + f"""
<section class="card" style="margin-bottom:16px"><div class="card-head"><h2>Single sign-on</h2></div>
{setting("Sign in with your organisation account", "Staff use their existing work account instead of a separate password.", '<span class="switch on" role="switch" aria-checked="true" aria-label="Single sign-on"></span>', "Changed by Asha Sharma, 10 Dec 2026 16:02")}
<div class="section" style="border:0"><div class="form-grid">{field("Provider name shown on the sign-in page", "City Care staff account", True)}{field("Sign-in address", "https://login.citycare.example", True, "Given by your IT team")}</div></div></section>
<section class="card"><div class="card-head"><h2>Passwords</h2></div>
{setting("Minimum length", "Applies to staff who sign in with a password.", '<span class="unit"><input class="input" value="12" aria-label="Minimum length"> characters</span>', "Default value")}
{setting("Lock after failed attempts", "The account is locked until an administrator unlocks it.", '<span class="unit"><input class="input" value="5" aria-label="Lock after failed attempts"> attempts</span>', "Default value")}
{setting("Ask for a new password every", "Staff are asked to change their password after this time.", '<span class="unit"><input class="input" value="90" aria-label="Password age"> days</span>', "Changed by Asha Sharma, 10 Dec 2026 16:02")}</section>
<div class="savebar"><span>No unsaved changes</span><button class="btn btn-secondary">Cancel</button><button class="btn btn-primary">Save</button></div>"""

# 9b-9e. Identity providers on the Security page (WEB-031). Conservative rules (owner-delegated): the client secret is
# write-only and never shown; a provider can be enabled only after a successful connection test; automatic account
# creation stays off and a first sign-in gets no facility or role until an administrator assigns one; a change that
# would leave nobody able to sign in is refused; without the identity management permission the page is read only.
sw = lambda on, label, dis=False: f'<span class="switch{" on" if on else ""}" role="switch" aria-checked="{str(on).lower()}" aria-label="Enable {label}"{' aria-disabled="true" style="opacity:.45"' if dis else ""}></span>'
idp_rows = [("City Care staff account<span class=sub>OpenID Connect &middot; login.citycare.example &middot; secret stored</span>", "citycare.example", st("s-ok", "Test passed 20-12-2026"), sw(True, "City Care staff account"), rowmenu("City Care staff account")),
            ("Partner clinics<span class=sub>SAML &middot; idp.partners.example/metadata</span>", "partners.example", st("s-wait", "Not tested") + '<span class=sub>Test before enabling</span>', sw(False, "Partner clinics", True), rowmenu("Partner clinics"))]
idp_body = head("Security and sign-in", "How staff sign in and how strong passwords must be.", '<button class="btn btn-primary">Save</button>') + f"""
<section class="card" style="margin-bottom:16px"><div class="card-head"><h2>Single sign-on</h2></div>
{setting("Sign in with your organisation account", "Staff use their existing work account. Shown on the sign-in page for each enabled provider.", '<span class="switch on" role="switch" aria-checked="true" aria-label="Single sign-on"></span>', "Changed by Asha Sharma, 10 Dec 2026 16:02")}
{setting("Sign in with a password", "Keep on while any administrator has no provider account.", '<span class="switch on" role="switch" aria-checked="true" aria-label="Sign in with a password"></span>', "Default value")}</section>
<section class="card" style="margin-bottom:16px"><div class="card-head"><h2>Identity providers</h2><span class="spacer"></span><button class="btn btn-secondary">{ic("plus")}Add provider</button></div>
{table(["Provider", "Allowed email domains", "Connection test", "Enabled", ""], idp_rows, sorted_col=0)}
<div class="section"><div class="hint">Save a provider first, then test it from its row menu; it can be enabled only after its test passes. Changing the issuer, client ID or secret clears the test and disables it until tested again. Client secrets are stored encrypted and never shown. Without the identity management permission this page is read only.</div></div></section>
<section class="card"><div class="card-head"><h2>Passwords</h2></div>
{setting("Minimum length", "Applies to staff who sign in with a password.", '<span class="unit"><input class="input" value="12" aria-label="Minimum length"> characters</span>', "Default value")}
{setting("Lock after failed attempts", "The account is locked until an administrator unlocks it.", '<span class="unit"><input class="input" value="5" aria-label="Lock after failed attempts"> attempts</span>', "Default value")}
{setting("Ask for a new password every", "Staff are asked to change their password after this time.", '<span class="unit"><input class="input" value="90" aria-label="Password age"> days</span>', "Changed by Asha Sharma, 10 Dec 2026 16:02")}</section>"""
def idp_drawer(test):
    return f"""<div class="scrim"></div><aside class="drawer" role="dialog" aria-label="Partner clinics"><header><h2>Partner clinics</h2><button class="icon-btn" aria-label="Close">{ic("x")}</button></header>
<div class="body">{test}{sel("Type", "SAML", True, "OpenID Connect or SAML, as your IT team uses")}
{field("Name on the sign-in page", "Partner clinics", True, "Up to 80 characters")}{field("Metadata address", "https://idp.partners.example/metadata", True, "Issuer or SAML metadata address; HTTPS only; given by your IT team")}{field("Client or entity ID", "arkaa-hms", True)}
<div class="field"><label>Client secret</label><input class="input" type="password" value="" placeholder="Enter to set or replace" aria-label="Client secret"><div class="hint">Stored encrypted and never shown. Not used by SAML providers.</div></div>
{field("Allowed email domains", "partners.example", True, "Only staff with these email domains can sign in with this provider; up to 20, separated by commas")}
{chk("Create an account at first sign-in", False, "Off: an administrator adds each user first. Even when on, a new account gets no facility or role until an administrator assigns one.")}</div>
<footer><button class="btn btn-secondary">Close</button><button class="btn btn-secondary">Save</button><button class="btn btn-primary">Test connection</button></footer></aside>"""
idp_ok = f'<div class="notice" role="status" style="border-left-color:var(--ok);background:var(--ok-bg)">{ic("check")}<div><b>Test passed</b><small>The saved provider answered. You can now enable it from the list.</small></div></div>'
idp_fail = f'<div class="notice" role="alert" style="border-left-color:var(--err)">{ic("alert")}<div><b>Connection failed</b><small>The issuer address did not answer over HTTPS. Check the address with your IT team, save and test again. The Enable switch stays off until a test passes.</small></div></div>'
idp_delete = f"""<div class="scrim"></div><div class="confirm" role="alertdialog" aria-modal="true" aria-labelledby="idp-t" aria-describedby="idp-d"><h2 id="idp-t">Delete Partner clinics?</h2>
<p id="idp-d">Staff can no longer sign in with this provider. Their accounts and history are kept. A provider that is the only way anyone can sign in cannot be deleted.</p>
<div class="row"><button class="btn btn-secondary">Cancel</button><button class="btn btn-danger">Delete provider</button></div></div>"""

# 10. Licences
lic = [("Patients and OPD", "40 of 50", "31 Mar 2027", st("s-ok", "Active")), ("Billing", "12 of 15", "31 Mar 2027", st("s-ok", "Active")),
       ("Pharmacy", "6 of 10", "31 Mar 2027", st("s-ok", "Active")), ("Laboratory", "0 of 0", "-", st("s-off", "Not included"))]
lic_kpis = "".join(f'<div class="card kpi"><small>{a}</small><b>{b}</b><em>{c}</em></div>' for a, b, c in
                   [("Modules in use", "3", "of 4 available"), ("Seats used", "58", "of 75"), ("Renewal", "31 Mar 2027", "99 days left"), ("Plan", "Hospital", "Billed yearly")])
licences_body = head("Licences", "Modules your hospital uses, seats taken and when the licence renews.",
                     '<button class="btn btn-secondary">Contact sales</button>') + f"""
<div class="kpis">{lic_kpis}</div>
<section class="card"><div class="card-head"><h2>Modules</h2></div>{table(["Module", "Seats used", "Renews on", "Status"], lic)}</section>"""

# 11. Audit log
aud = [("22 Dec 2026, 14:20", "Asha Sharma", "Changed a setting", "Maximum counter discount: 5% to 10%"),
       ("22 Dec 2026, 11:02", "Asha Sharma", "Invited a user", "Rahul Verma, Billing officer"),
       ("21 Dec 2026, 17:45", "Neel Rao", "Edited a master value", "Blood group: renamed B+ to B positive"),
       ("21 Dec 2026, 09:30", "Priya Nair", "Signed in", "City Care Clinic Baner"),
       ("20 Dec 2026, 18:10", "Asha Sharma", "Deactivated a facility", "City Care Nashik")]
audit_body = head("Audit log", "Who changed what, and when. Entries cannot be edited or deleted.",
                  '<button class="btn btn-secondary">Export</button>') + f"""
<section class="card"><div class="toolbar"><input class="input" placeholder="Search by person or change" aria-label="Search audit log">
<button class="chip-filter on">Last 7 days<b>128</b></button><button class="chip-filter">Settings<b>14</b></button><button class="chip-filter">Users<b>9</b></button><button class="chip-filter">Sign-in<b>96</b></button></div>
{table(["When", "Who", "Action", "Details"], aud)}{pager(5)}</section>"""


# 8b-8e. Workflows: editor, runs, run detail, my tasks (WEB-008: HUB-S02, HUB-S03, HUB-S04)
yaml_src = """<span class=k>name:</span> Bill discount approval
<span class=k>area:</span> Billing
<span class=k>trigger:</span> Discount requested at the counter
<span class=k>steps:</span>
  - <span class=k>name:</span> Check amount
    <span class=k>when:</span> discount_percent &gt; 10
  - <span class=k>name:</span> Billing officer approves
    <span class=k>task:</span> approval
    <span class=k>assign_to_role:</span> Billing officer
    <span class=k>due_in:</span> 30m
  - <span class=k>name:</span> Apply discount to the bill
    <span class=k>on_reject:</span> Tell the counter"""
lines = yaml_src.split("\n")
code = "".join(f'<span class=ln>{n}</span>{l}\n' for n, l in enumerate(lines, 1))
vsteps = "".join(f'<li><span class="num">{n}</span><div><b>{t}</b><small>{d}</small></div></li>' for n, (t, d) in enumerate(
    [("Discount requested at the counter", "Starts the workflow"), ("Check amount", "Continues only when the discount is above 10%"),
     ("Billing officer approves", "Approval task, due in 30 minutes"), ("Apply discount to the bill", "If rejected, the counter is told")], 1))
editor_body = f"""<div class="crumb"><a href="#">Administration</a> / <a href="#">Workflows</a> / Bill discount approval</div>
<div class="page-head"><div><h1>Bill discount approval</h1><p>Version 3 is live. You are editing a draft of version 4; nothing changes until you publish.</p></div>
<div class="actions"><button class="btn btn-secondary">Test with sample data</button><button class="btn btn-primary">Publish version 4</button></div></div>
<div class="tabs"><a href="#">Steps</a><a href="#" class="on">Text</a><a href="#">Versions</a></div>
<div class="wf-edit"><section class="card"><div class="card-head"><h2>Workflow text</h2><span class="spacer"></span>{st("s-ok", "No problems found")}</div>
<pre class="code" aria-label="Workflow text">{code}</pre></section>
<aside class="wf-side"><section class="card"><div class="card-head"><h2>Steps</h2></div><ol class="wf-steps">{vsteps}</ol></section>
<section class="card"><div class="card-head"><h2>Test result</h2></div><div class="section" style="border:0">
<p class="wf-note">Sample: discount of 15% on a bill of &#8377; 4,200. Nothing was saved and no one was notified.</p>
<ol class="wf-steps done"><li><span class="num">{ic("check")}</span><div><b>Check amount</b><small>Continued: 15% is above 10%</small></div></li>
<li><span class="num">{ic("check")}</span><div><b>Billing officer approves</b><small>Would be assigned to Billing officer, due 10:42</small></div></li>
<li><span class="num">3</span><div><b>Apply discount to the bill</b><small>Waits for the approval</small></div></li></ol></div></section></aside></div>
<div class="savebar"><span>Draft saved 10:11</span><button class="btn btn-secondary">Discard draft</button><button class="btn btn-primary">Publish version 4</button></div>"""

publish_confirm = f"""<div class="scrim"></div><div class="wf-confirm" role="dialog" aria-label="Publish version 4"><h2>Publish version 4?</h2>
<p>New runs use version 4 from now on. The 2 runs in progress finish on version 3. You can roll back to version 3 at any time.</p>
<div class="field" style="margin-top:14px"><label>What changed <span class=req>*</span></label><input class="input" value="Approval needed above 10% instead of 5%"></div>
<div class="row"><button class="btn btn-secondary">Cancel</button><button class="btn btn-primary">Publish</button></div></div>"""

runs = [("Bill discount approval", "Bill 2041, Imran Shaikh", "Billing officer approves", "Today, 10:12", st("s-wait", "Waiting")),
        ("Patient registration approval", "UHID 100356, Arjun Desai", "Check duplicates", "Today, 10:05", st("s-err", "Failed")),
        ("Admission to bed allocation", "Meera Joshi", "Assign bed", "Today, 09:58", st("s-info", "Running")),
        ("Bill discount approval", "Bill 2038, Ravi Kulkarni", "Finished", "Today, 09:31", st("s-ok", "Completed")),
        ("Patient registration approval", "UHID 100340, Sunita Pawar", "Finished", "Today, 09:12", st("s-ok", "Completed"))]
runs = [r + (rowmenu(r[0]),) for r in runs]
runs_body = head("Workflows", "Approval and care pathways the system follows, and how each run went.",
                 f'<button class="btn btn-primary">{ic("plus")}New workflow</button>') + f"""
<div class="tabs"><a href="#">Library</a><a href="#" class="on">Runs</a></div>
<section class="card"><div class="toolbar"><input class="input" placeholder="Search by workflow, patient or bill" aria-label="Search runs">
<button class="chip-filter on">Today<b>27</b></button><button class="chip-filter">Running<b>3</b></button><button class="chip-filter">Waiting<b>2</b></button><button class="chip-filter">Failed<b>1</b></button></div>
{table(["Workflow", "For", "Current step", "Started", "Status", ""], runs)}{pager(5)}</section>"""

hist = [("10:05:02", "Registration received", st("s-ok", "Done"), "System"),
        ("10:05:03", "Check duplicates", st("s-err", "Failed"), "System"),
        ("10:05:33", "Check duplicates, attempt 2", st("s-err", "Failed"), "System")]
run_body = f"""<div class="crumb"><a href="#">Administration</a> / <a href="#">Workflows</a> / <a href="#">Runs</a> / Arjun Desai</div>
<div class="page-head"><div><h1>Patient registration approval</h1><p>For UHID 100356, Arjun Desai &middot; started today, 10:05 &middot; version 2</p></div>
<div class="actions"><button class="btn btn-secondary">Cancel run</button><button class="btn btn-secondary">Skip step</button><button class="btn btn-primary">Retry step</button></div></div>
<div class="state error wf-fail" role="alert"><span class="ic">{ic("alert")}</span><div><b>Stopped at "Check duplicates"</b>The patient service did not answer after 2 attempts. Retry when it is back, or skip the step to continue without the duplicate check.</div></div>
<section class="card" style="margin-bottom:16px"><div class="card-head"><h2>Step history</h2></div>{table(["Time", "Step", "Result", "By"], hist, sorted_col=-1)}</section>
<section class="card"><div class="card-head"><h2>Data received</h2><span class="spacer"></span><small class="muted">Personal details are hidden</small></div>
<dl class="wf-facts wf-data"><dt>Patient</dt><dd>A**** D****</dd><dt>Mobile</dt><dd>******4410</dd><dt>Facility</dt><dd>City Care Hospital</dd><dt>Registered by</dt><dd>Priya Nair</dd></dl></section>"""

tasks = [("Approve discount of 15%<span class=sub>Bill 2041, Imran Shaikh &middot; &#8377; 4,200</span>", "Bill discount approval", "Billing officer", "In 18 min", st("s-wait", "Open")),
         ("Approve registration<span class=sub>UHID 100357, Lata More</span>", "Patient registration approval", "Front desk lead", "Overdue 5 min", st("s-err", "Overdue")),
         ("Sign discharge summary<span class=sub>Meera Joshi, Ward 2</span>", "Discharge summary sign-off", "Assigned to you", "Today, 17:00", st("s-wait", "Open"))]
tasks_body = head(None, "Approvals and steps waiting for you or your role.").replace("Good morning, Dr Asha", "My tasks") + f"""
<section class="card"><div class="toolbar"><button class="chip-filter on">Open<b>3</b></button><button class="chip-filter">Overdue<b>1</b></button><button class="chip-filter">Done today<b>7</b></button></div>
{table(["Task", "Workflow", "For", "Due", "Status"], tasks)}{pager(3)}</section>"""
task_drawer = f"""<div class="scrim"></div><aside class="drawer" role="dialog" aria-label="Approve discount"><header><h2>Approve discount of 15%</h2><button class="icon-btn" aria-label="Close">{ic("x")}</button></header>
<div class="body"><dl class="wf-facts"><dt>Bill</dt><dd>2041, Imran Shaikh</dd><dt>Amount</dt><dd>&#8377; 4,200</dd><dt>Discount</dt><dd>15% (&#8377; 630)</dd><dt>Asked by</dt><dd>Priya Nair, front desk</dd><dt>Due</dt><dd>In 18 min</dd></dl>
{field("Comment", "", hint="Required when you reject")}</div>
<footer><button class="btn btn-reject">Reject</button><button class="btn btn-primary">Approve</button></footer></aside>"""

# 12. Patients (WEB-007): list, registration drawer, patient details. Field rules: data-dictionary registration-screen.csv
def sel(label, value, req=False, hint=""):
    return f'<div class="field"><label>{label}{" <span class=req>*</span>" if req else ""}</label><select class="input" aria-label="{label}"><option>{value}</option></select>' + (f'<div class="hint">{hint}</div>' if hint else "") + "</div>"


def chk(label, on=False, hint=""):
    return f'<label class="check"><input type="checkbox"{" checked" if on else ""}> <span><b>{label}</b>' + (f'<small>{hint}</small>' if hint else "") + "</span></label>"


def flag(text):
    return f'<span class="status s-info">{text}</span>'


pats = [("100356", "Arjun Desai<span class=sub>arjun.d@mail.example</span>", "61 Y / M", "98XXXXXX21", "B positive", "22 Dec 2026", st("s-ok", "Active"), ""),
        ("100340", "Sunita Pawar<span class=sub>No email</span>", "29 Y / F", "97XXXXXX08", "O positive", "21 Dec 2026", st("s-ok", "Active"), flag("Allergy")),
        ("100322", "Imran Shaikh<span class=sub>imran.s@mail.example</span>", "58 Y / M", "99XXXXXX43", "A negative", "19 Dec 2026", st("s-ok", "Active"), ""),
        ("100311", "Meera Joshi<span class=sub>No email</span>", "35 Y / F", "90XXXXXX17", "Not recorded", "18 Dec 2026", st("s-ok", "Active"), flag("Emergency")),
        ("100245", "Ravi Kulkarni<span class=sub>ravi.k@mail.example</span>", "42 Y / M", "88XXXXXX65", "AB positive", "02 Dec 2026", st("s-off", "Inactive"), "")]
pats = [r + (rowmenu(r[1].split("<")[0]),) for r in pats]
patients_body = f'<div class="crumb"><a href="#">Home</a> / Patients</div><div class="page-head"><div><h1>Patients</h1><p>Find, register and update patients of City Care Hospital, Pune.</p></div><div class="actions"><button class="btn btn-secondary">Import</button><button class="btn btn-secondary">Export</button><button class="btn btn-primary">{ic("plus")}Register patient</button></div></div>' + f"""
<section class="card"><div class="toolbar"><select class="input" aria-label="Search by" style="width:auto"><option>All fields</option><option>UHID</option><option>Mobile</option></select><input class="input" placeholder="Search by name, UHID or mobile" aria-label="Search patients">
<button class="chip-filter on">All<b>1,248</b></button><button class="chip-filter">Active<b>1,201</b></button><button class="chip-filter">Inactive<b>47</b></button><button class="chip-filter">Registered: last 7 days<b>64</b></button></div>
{table(["UHID", "Name", "Age / Sex", "Mobile", "Blood group", "Registered", "Status", "Flags", ""], pats, sorted_col=5)}{pager(5)}
<div class="pager">Mobile numbers are shown masked. Patients marked restricted are not listed. They open by the full UHID only for staff with access to that patient (an open visit or care at this facility) or with audited emergency access and a reason; every view is recorded.</div></section>"""
reg_drawer = f"""<div class="scrim"></div><aside class="drawer wide" role="dialog" aria-label="Register patient"><header><h2>Register patient</h2><button class="icon-btn" aria-label="Close">{ic("x")}</button></header>
<div class="body">
<div class="notice" role="status">{ic("alert")}<div><b>Possible existing patient</b><small>UHID 100322, Imran Shaikh, 58 Y / M has the same mobile number. <a href="#">Open record</a> or continue to register a new patient.</small></div></div>
<h3 class="sec">Basic identity</h3><div class="form-grid">{sel("Title", "Mr")}{field("First name", "Imran", True)}{field("Middle name", "")}{field("Last name", "Shaikh")}{field("Date of birth", "14/03/1968", hint="Fills the age automatically")}{field("Age", "58 Y 9 M 8 D", hint="Enter the date of birth or the age in years")}{sel("Gender", "Select", True, "No default: choose one")}{sel("Marital status", "Married")}{sel("Relation", "S/O")}{field("Relation name", "Yusuf Shaikh")}</div>
<h3 class="sec">Contact and address</h3><div class="form-grid">{field("Primary mobile", "9876543243", True, "10 digits; checked for existing patients; masked after saving")}{field("Secondary mobile", "")}{field("Email", "")}{field("Guardian name", "")}{field("House no. and street", "14 MG Road")}{field("Area", "Camp")}{field("Village or town", "Pune")}{field("District", "Pune")}{sel("State", "Maharashtra")}{field("Pincode", "411001", hint="6 digits")}</div>
{chk("Permanent address is the same as present address", True)}
<h3 class="sec">Identity documents</h3><div class="form-grid">{field("Aadhaar number", "", hint="12 digits; stored encrypted and masked after saving")}{field("Passport number", "")}{field("PAN", "", hint="Format ABCDE1234F")}{field("ABHA number or address", "", hint="Verification arrives with the national health ID integration")}</div>
<h3 class="sec">Demographics</h3><div class="form-grid">{sel("Blood group", "Not recorded")}{field("Nationality", "Indian")}{field("Mother tongue", "")}{field("Occupation", "")}</div>
<h3 class="sec">Clinical flags</h3>{chk("Emergency")}{chk("Medico-legal case", hint="Makes the photo and the medico-legal document mandatory")}{chk("VIP", hint="Hidden from lists; opened by UHID by staff with the restricted-records permission")}
<div class="field"><label>Allergies</label><textarea class="input" rows="2" aria-label="Allergies"></textarea><div class="hint">Starts the allergy list in the clinical record</div></div>
<h3 class="sec">Registration fee</h3><div class="form-grid">{field("Registration fee", "&#8377; 200", hint="From Settings, Billing")}{field("Discount", "&#8377; 0", hint="A discount needs a reason and a billing officer's approval")}{sel("Payment mode", "Cash")}{field("Net payable", "&#8377; 200")}</div>
{chk("Create an OPD visit now", hint="Adds the patient to the OPD queue with a token")}
</div>
<footer><button class="btn btn-secondary">Cancel</button><button class="btn btn-secondary">Save as draft</button><button class="btn btn-primary">Register patient</button></footer></aside>"""
kv = lambda k, v: f'<div class="kv"><small>{k}</small><b>{v}</b></div>'
detail_body = f'<div class="crumb"><a href="#">Home</a> / <a href="#">Patients</a> / Imran Shaikh</div><div class="page-head"><div><h1>Imran Shaikh</h1><p>UHID 100322 &middot; 58 Y / M &middot; Registered 19 Dec 2026 at City Care Hospital, Pune</p></div><div class="actions"><button class="btn btn-secondary">Print card</button><button class="btn btn-secondary">Edit</button><button class="btn btn-primary">{ic("plus")}New OPD visit</button></div></div>' + f"""
<div class="tabs"><a href="#" class="on">Details</a><a href="#">Visits</a><a href="#">Documents</a><a href="#">Bills</a><a href="#">History</a></div>
<div class="detail-grid">
<section class="card"><div class="card-head"><h2>Identity and contact</h2></div><div class="kv-grid">{kv("Full name", "Imran Shaikh")}{kv("Relation", "S/O Yusuf Shaikh")}{kv("Date of birth", "14 Mar 1968")}{kv("Gender", "Male")}{kv("Primary mobile", "99XXXXXX43")}{kv("Email", "imran.s@mail.example")}{kv("Address", "14 MG Road, Camp, Pune, Maharashtra 411001")}{kv("Aadhaar", "XXXX XXXX 4321")}</div></section>
<section class="card"><div class="card-head"><h2>Clinical flags</h2></div><div class="kv-grid one">{kv("Blood group", "A negative")}{kv("Allergies", "None recorded")}{kv("Flags", "None")}</div>
<div class="pager">Identity numbers are always shown masked; the full number is never displayed or sent to the browser.</div></section>
</div>"""

# 12d. Patient import (PAT-S07): template, upload, validation report. Conservative rules (owner-delegated):
# tenant admin only, selected facility only, nothing imported until the report is reviewed, rows with errors and
# possible duplicates are never imported, no visit or bill is created, restricted records are never revealed.
step = lambda n, label, state: f'<li class="{state}"><span>{ic("check") if state == "done" else n}</span>{label}</li>'
imp_errors = [("14", "Primary mobile", "9 digits; must be 10 digits"), ("37", "Gender", "Missing; choose Male, Female or Other"),
              ("52", "Date of birth", "31/02/1979 is not a date"), ("88", "Pincode", "4110 must be 6 digits"),
              ("103", "Primary mobile", "Matches an existing patient; not imported")]
import_drawer = f"""<div class="scrim"></div><aside class="drawer wide imp" role="dialog" aria-label="Import patients"><header><h2>Import patients</h2><button class="icon-btn" aria-label="Close">{ic("x")}</button></header>
<div class="body">
<ol class="steps" aria-label="Import steps">{step(1, "Template", "done")}{step(2, "Upload", "done")}{step(3, "Review", "on")}{step(4, "Import", "")}</ol>
<div class="file-row">{ic("list")}<div><b>legacy-patients-dec.csv</b><small>1,200 rows &middot; 412 KB &middot; for City Care Hospital, Pune</small></div><button class="btn btn-quiet">Replace file</button></div>
<div class="tiles">{"".join(f'<div class="tile {c}"><small>{l}</small><b>{v}</b></div>' for l, v, c in [("Ready to import", "1,180", "ok"), ("Errors", "14", "err"), ("Possible duplicates", "6", "wait")])}</div>
<div class="notice" role="status">{ic("alert")}<div><b>Only the 1,180 ready rows are imported</b><small>Rows with errors and possible duplicates are left out. Fix them in the file and import it again; duplicates are checked again each time.</small></div></div>
<h3 class="sec">Rows not imported</h3>
{table(["Row", "Field", "Problem"], imp_errors, sorted_col=0)}
<div class="hint">The report shows row numbers and fields only, never values from existing patient records. Identity numbers (Aadhaar, passport, PAN) are not imported from files.</div>
{chk("I checked the report and want to import 1,180 patients to City Care Hospital, Pune", True)}
<div class="hint">No OPD visit, bill or registration fee is created for imported patients. Every import is recorded in the audit log with the file name and row counts.</div>
</div>
<footer><button class="btn btn-secondary">Cancel</button><button class="btn btn-secondary">Download report</button><button class="btn btn-primary">Import 1,180 patients</button></footer></aside>"""

# 12e. Patient selector (PAT-S09): shared lookup used by OPD, billing and pharmacy. Restricted records are not
# listed (opened by exact UHID only with access to that patient or audited emergency access); masked mobile; dues only to
# users with the billing view permission.
picks = [(f'<label class="radio"><input type="radio" name="p" checked aria-label="Select Imran Shaikh"></label>', "100322", "Imran Shaikh<span class=sub>S/O Yusuf Shaikh</span>", "58 Y / M", "99XXXXXX43", "19 Dec 2026", "3", "&#8377; 450"),
         (f'<label class="radio"><input type="radio" name="p" aria-label="Select Imran Shaikh"></label>', "100198", "Imran Shaikh<span class=sub>S/O Abdul Shaikh</span>", "24 Y / M", "99XXXXXX43", "02 Nov 2026", "1", "None"),
         (f'<label class="radio"><input type="radio" name="p" aria-label="Select Iqra Shaikh"></label>', "100087", "Iqra Shaikh<span class=sub>D/O Imran Shaikh</span>", "9 Y / F", "99XXXXXX43", "14 Oct 2026", "5", "None")]
selector = f"""<div class="scrim top"></div><div class="picker" role="dialog" aria-modal="true" aria-labelledby="pk-t"><header><h2 id="pk-t">Select patient</h2><button class="icon-btn" aria-label="Close">{ic("x")}</button></header>
<div class="toolbar"><select class="input" aria-label="Search by" style="width:auto"><option>All fields</option><option>UHID</option><option>Mobile</option><option>Name</option></select><input class="input" value="Shaikh" aria-label="Search patients" placeholder="Search by mobile, UHID or name"></div>
<p class="picker-meta">3 patients match "Shaikh" at City Care Hospital, Pune. Type the full mobile number or UHID to narrow the list.</p>
{table(["", "UHID", "Name", "Age / Sex", "Mobile", "Last visit", "Visits", "Dues"], picks, sorted_col=5)}
<p class="picker-meta">Restricted patients are not listed; they open by the full UHID only for staff with access to that patient or with audited emergency access and a reason. Dues are shown only to staff who can view bills.</p>
<footer><button class="btn btn-quiet">{ic("plus")}Register new patient</button><span class="spacer"></span><button class="btn btn-secondary">Cancel</button><button class="btn btn-primary">Select Imran Shaikh</button></footer></div>"""

# 12f-12i. PAT-102 (Phase 1 feature 1): patient banner PAT-S02, print after registration, reprint with reason,
# printed documents, ABHA number search. Conservative rules (owner-delegated): identity numbers only masked; a flag the
# viewer may not see (VIP, medico-legal) is left out, never greyed; age without a date of birth reads "(est.)"; print and
# reprint need PAT.CARD.PRINT; a reprint needs a reason, is free and is audited; the banner never shows an address.
def banner(name, uhid, agesex, mobile, blood, flags, extra=()):
    initials = "".join(w[0] for w in name.split()[:2])
    fl = "".join(f'<span class="status {c}">{t}</span>' for c, t in flags) or '<span class="muted">No flags</span>'
    return f"""<section class="banner card" aria-label="Patient {name}"><div class="ph" aria-hidden="true">{initials}</div>
<div class="who"><b>{name}</b><span class="uhid">UHID {uhid}<button class="icon-btn sm" aria-label="Copy UHID {uhid}">{ic("copy")}</button></span></div>
<dl>{"".join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in [("Age / Sex", agesex), ("Mobile", mobile), ("Blood group", blood)] + list(extra))}</dl>
<div class="flags" aria-label="Flags">{fl}</div></section>"""


banner_main = banner("Imran Shaikh", "100322", "58 Y / M", "99XXXXXX43", "A negative", [("s-err", "Allergy: penicillin"), ("s-wait", "Emergency")])
docs_rows = [("24 Dec 2026, 10:42", "Registration card", "Reprint 1", "Rekha Patil", "Lost"),
             ("19 Dec 2026, 09:31", "Registration slip", "Original", "Rekha Patil", "-"),
             ("19 Dec 2026, 09:31", "Registration card", "Original", "Rekha Patil", "-")]
actions_menu = f"""<div class="popover act-menu" role="menu" aria-label="Patient actions">
<div class="menu-item" role="menuitem">{ic("print")}Reprint card</div><div class="menu-item" role="menuitem">{ic("print")}Reprint slip</div></div>"""
banner_body = f'<div class="crumb"><a href="#">Home</a> / <a href="#">Patients</a> / Imran Shaikh</div>{banner_main}' + f"""
<div class="page-head slim"><div class="tabs"><a href="#">Details</a><a href="#">Visits</a><a href="#" class="on">Printed documents</a><a href="#">History</a></div>
<div class="actions"><button class="btn btn-secondary">Edit</button><button class="btn btn-secondary" aria-expanded="true">More actions{ic("chev")}</button></div></div>
<section class="card"><div class="card-head"><h2>Printed documents</h2></div>
{table(["Printed", "Document", "Print", "Printed by", "Reason"], docs_rows)}
<div class="pager">Every print and reprint is recorded in the audit log. Reprints are free.</div></section>
<section class="card"><div class="card-head"><h2>The same banner on other screens</h2></div><div class="banner-demo">
<p class="picker-meta">OPD, billing and pharmacy screens add the encounter number and payer when they have them.</p>
{banner("Sunita Pawar", "100340", "34 Y (est.) / F", "97XXXXXX08", "Not recorded", [("s-err", "Allergy: sulfa drugs")], [("Encounter", "OP-2026-004512"), ("Payer", "Self pay")])}
<p class="picker-meta">Seen by a nurse without restricted-records access: the allergy flag shows; a VIP or medico-legal flag is not shown at all. Age is estimated because no date of birth was recorded.</p></div></section>"""

printed_panel = f"""<div class="scrim"></div><aside class="drawer wide" role="dialog" aria-label="Patient registered"><header><h2>Patient registered</h2><button class="icon-btn" aria-label="Close">{ic("x")}</button></header>
<div class="body done-panel"><div class="state"><span class="ic">{ic("check")}</span><h3>Imran Shaikh is registered</h3><p class="big-uhid">UHID 100322</p>
<p class="picker-meta">Print the registration card (UHID and verification code) and the registration slip for the patient.</p></div>
<div class="notice" role="status">{ic("alert")}<div><b>Identity numbers are printed masked</b><small>Aadhaar shows as XXXX XXXX 4321 and ABHA as XX-XXXX-XXXX-9012. The verification code on the card shows no patient details.</small></div></div></div>
<footer><button class="btn btn-secondary">Close</button><button class="btn btn-secondary">Print slip</button><button class="btn btn-primary" autofocus>Print card</button></footer></aside>"""

reprint_dlg = f"""<div class="scrim top"></div><div class="picker narrow" role="dialog" aria-modal="true" aria-labelledby="rp-t"><header><h2 id="rp-t">Reprint registration card</h2><button class="icon-btn" aria-label="Close">{ic("x")}</button></header>
<div class="body"><p class="picker-meta">Imran Shaikh, UHID 100322. The card was last printed on 19 Dec 2026. This will be reprint 1.</p>
<fieldset class="field"><legend>Reason <span class=req>*</span></legend>
<label class="radio-row"><input type="radio" name="r"> Lost</label><label class="radio-row"><input type="radio" name="r"> Damaged</label><label class="radio-row"><input type="radio" name="r" checked> Other</label></fieldset>
<div class="field"><label>Describe the reason <span class=req>*</span></label><input class="input" value="Name corrected after registration"><div class="hint">Required for Other; up to 200 characters</div></div>
<p class="hint">The reprint is free, marked "REPRINT 1" on the card and recorded in the audit log with your name, the time and the reason.</p></div>
<footer><span class="spacer"></span><button class="btn btn-secondary">Cancel</button><button class="btn btn-primary">Reprint card</button></footer></div>"""

abha_rows = [("100322", "Imran Shaikh<span class=sub>S/O Yusuf Shaikh</span>", "58 Y / M", "99XXXXXX43", "A negative", "19 Dec 2026", st("s-ok", "Active"), "", rowmenu("Imran Shaikh"))]
abha_body = f'<div class="crumb"><a href="#">Home</a> / Patients</div><div class="page-head"><div><h1>Patients</h1><p>Find, register and update patients of City Care Hospital, Pune.</p></div><div class="actions"><button class="btn btn-primary">{ic("plus")}Register patient</button></div></div>' + f"""
<section class="card"><div class="toolbar"><select class="input" aria-label="Search by" style="width:auto"><option>ABHA number</option><option>All fields</option><option>UHID</option><option>Mobile</option></select><input class="input" value="91-1234-5678-9012" aria-label="ABHA number" placeholder="14 digits, with or without dashes"></div>
{table(["UHID", "Name", "Age / Sex", "Mobile", "Blood group", "Registered", "Status", "Flags", ""], abha_rows, sorted_col=5)}
<div class="pager">ABHA number search finds an exact match on all 14 digits only; the number itself is never listed. Restricted patients are not listed.</div></section>"""
# 13-13c. OPD front desk and nurse (OPD-102): token console OPD-S05, create visit OPD-S01, vitals OPD-S03.
# Conservative rules (owner-delegated): the console lists only the chosen doctor's queue at the current facility;
# no identity numbers, address or diagnosis on queue screens; a red vital is saved only after "value confirmed";
# payer class is cash only in Phase 1; VIP and emergency priority need a reason; every action is audited.
pbanner = lambda name, sub: f'<div class="pbanner"><div class="pb-av" aria-hidden="true">{"".join(w[0] for w in name.split()[:2])}</div><div><b>{name}</b><small>{sub}</small></div></div>'
q = [("<b class=tok>12</b>", "Kavita Rao<span class=sub>67 Y / F</span>", "Follow-up", st("s-info", "Senior citizen"), st("s-ok", "Vitals done"), "34 min", "10:05", rowmenu("Kavita Rao")),
     ("<b class=tok>13</b>", "Imran Shaikh<span class=sub>58 Y / M</span>", "Follow-up", "", st("s-wait", "Waiting"), "21 min", "Not yet", rowmenu("Imran Shaikh")),
     ("<b class=tok>14</b>", "Sunita Pawar<span class=sub>29 Y / F</span>", "Review", "", st("s-ok", "Vitals done"), "12 min", "10:21", rowmenu("Sunita Pawar")),
     ("<b class=tok>9</b>", "Ravi Kulkarni<span class=sub>42 Y / M</span>", "New", "", st("s-off", "Skipped once"), "48 min", "Not yet", rowmenu("Ravi Kulkarni"))]
console_body = '<div class="crumb"><a href="#">Home</a> / OPD queue</div><div class="page-head"><div><h1>OPD queue</h1><p>Tokens for one doctor today at City Care Hospital, Pune.</p></div><div class="actions"><button class="btn btn-primary">' + ic("plus") + 'Create OPD visit</button></div></div>' + f"""
<section class="card"><div class="toolbar">{sel("Doctor", "Dr Neha Kulkarni, General Medicine")}{field("Date", "24-12-2026")}
<button class="chip-filter on">Waiting<b>4</b></button><button class="chip-filter">In consultation<b>1</b></button><button class="chip-filter">Done<b>11</b></button></div></section>
<div class="opd-console">
<section class="card"><div class="card-head"><h2>Queue</h2><span class="spacer"></span><span class="muted">Priority tokens are called first. Row menu: Open vitals, Transfer, Left without being seen</span></div>
{table(["Token", "Patient", "Visit type", "Priority", "Status", "Waiting", "Vitals", ""], q, sorted_col=-1)}</section>
<section class="card opd-now" aria-label="Current token"><div class="card-head"><h2>Now calling</h2></div>
<div class="now-tok"><small>Token</small><b>11</b><span>Meera Joshi &middot; 35 Y / F &middot; New</span>{st("s-info", "Called 2 min ago")}</div>
<div class="now-act"><button class="btn btn-secondary">Skip</button><button class="btn btn-secondary">Recall</button><button class="btn btn-secondary">Open vitals</button><button class="btn btn-primary" disabled aria-describedby="busy">Call next <kbd>F2</kbd></button></div>
<p class="muted" id="busy">Token 11 is with the doctor. Call next is available once it is finished or skipped. A token skipped twice is called only by Recall.</p></section>
</div>"""
visit_drawer = f"""<div class="scrim"></div><aside class="drawer opd" role="dialog" aria-label="Create OPD visit"><header><h2>Create OPD visit</h2><button class="icon-btn" aria-label="Close">{ic("x")}</button></header>
<div class="body">{pbanner("Imran Shaikh", "UHID 100322 &middot; 58 Y / M &middot; 99XXXXXX43")}<button class="btn btn-quiet">Change patient</button>
<div class="form-grid">{sel("Department", "General Medicine", True)}{sel("Doctor", "Dr Neha Kulkarni", True, "4 waiting &middot; doctors of this department working today")}{sel("Visit type", "Follow-up", True, "Free follow-up: last visit with Dr Kulkarni 5 days ago")}{sel("Payer", "Cash", True, "Insurance and corporate payers come later")}{sel("Priority", "None", hint="Senior citizen needs age 60 or more; VIP and emergency need a reason")}</div>
<div class="notice" role="status">{ic("alert")}<div><b>Already waiting today</b><small>Imran Shaikh has a waiting visit with Dr Kulkarni (token 13). Enter a reason to create another visit. <a href="#">Open it</a></small></div></div>
<div class="field"><label>Reason for another visit <span class=req>*</span></label><textarea class="input" rows="2" aria-label="Reason for another visit"></textarea><div class="hint">5 to 200 characters; kept with the visit</div></div></div>
<footer><button class="btn btn-secondary">Cancel</button><button class="btn btn-secondary">Save and print token slip</button><button class="btn btn-primary">Create visit</button></footer></aside>"""
vit = lambda label, value, unit, hint, cls="", note="": f'<div class="field vit {cls}"><label>{label}</label><span class="unit"><input class="input" value="{value}" aria-label="{label}"> {unit}</span><div class="hint">{note or hint}</div></div>'
vitals_drawer = f"""<div class="scrim"></div><aside class="drawer wide opd" role="dialog" aria-label="Record vitals"><header><h2>Record vitals</h2><button class="icon-btn" aria-label="Close">{ic("x")}</button></header>
<div class="body">{pbanner("Kavita Rao", "67 Y / F &middot; Token 12 &middot; Dr Neha Kulkarni")}
<div class="notice" role="note">{ic("alert")}<div><b>Reference ranges are not yet confirmed</b><small>No value is flagged as high or low until the medical director signs off the ranges. A value without a flag is not a normal value; read every reading.</small></div></div>
<div class="form-grid">{vit("Height", "158", "cm", "Accepted 30 to 250")}{vit("Weight", "71", "kg", "Accepted 0.5 to 350")}{vit("BMI", "28.4", "kg/m&sup2;", "Calculated from height and weight")}{vit("Temperature", "98.6", "&deg;F", "Saved in &deg;C (37.0)")}{vit("Pulse", "88", "/min", "Accepted 20 to 300")}{vit("Respiratory rate", "18", "/min", "Accepted 4 to 80")}{vit("Blood pressure, systolic", "190", "mm Hg", "Accepted 50 to 300")}{vit("Blood pressure, diastolic", "110", "mm Hg", "Accepted 20 to 200, below systolic")}{vit("SpO2", "97", "%", "Accepted 50 to 100")}{vit("Pain score", "2", "of 10", "0 to 10")}{vit("Blood glucose", "", "mg/dL", "Accepted 10 to 1000")}{sel("Glucose taken", "Random")}</div>
<div class="field vit red"><label>Pulse (example of a value outside the accepted range)</label><span class="unit"><input class="input" value="310" aria-label="Pulse example" aria-invalid="true"> /min</span><div class="hint">Pulse must be between 20 and 300</div></div>
<h3 class="sec">Earlier today</h3>{table(["Recorded", "By", "BP", "Pulse", "SpO2"], [("24-12-2026 10:05", "Nurse Priya Nair", "186 / 108", "90", "96")], sorted_col=0)}
<div class="hint">Corrections add a new entry; earlier entries are kept and the latest is used. At least one vital is needed to save.</div></div>
<footer><button class="btn btn-secondary">Cancel</button><button class="btn btn-primary">Save vitals <kbd>Ctrl+S</kbd></button></footer></aside>"""

# 14-14b. Billing cashier desk BILL-S02 and Collect BILL-S01 (BILL-103). Conservative rules (owner-delegated):
# the desk works only inside an open cash session; amounts in rupees with Indian grouping; mobile masked; card
# numbers never captured beyond the last 4 digits; no partial payment in Phase 1; a discount above the cashier
# limit needs approval before finalising; no invoice is issued while tax rates are unconfirmed.
bbanner = lambda name, sub: f'<div class="pbanner"><div class="pb-av" aria-hidden="true">{"".join(w[0] for w in name.split()[:2])}</div><div><b>{name}</b><small>{sub}</small></div></div>'
waiting = [("Imran Shaikh<span class=sub>OPD visit &middot; 6 min</span>", "&#8377; 700.00"),
           ("Kavita Rao<span class=sub>OPD visit &middot; 11 min</span>", st("s-info", "Free follow-up")),
           ("Sunita Pawar<span class=sub>Registration &middot; 14 min</span>", "&#8377; 200.00"),
           ("Ravi Kulkarni<span class=sub>OPD visit &middot; 19 min</span>", st("s-err", "Price missing"))]
lines = [("1", "Consultation, Dr Neha Kulkarni<span class=sub>SAC 999312 &middot; 24-12-2026</span>", "1", "&#8377; 500.00", "&#8377; 0.00", "&#8377; 500.00"),
         ("2", "Registration fee<span class=sub>SAC 999312 &middot; 24-12-2026</span>", "1", "&#8377; 200.00", "&#8377; 0.00", "&#8377; 200.00")]
tot = lambda k, v, cls="": f'<div class="bt-row {cls}"><span>{k}</span><b>{v}</b></div>'
def desk(state):
    return '<div class="crumb"><a href="#">Home</a> / Billing</div><div class="page-head"><div><h1>Cashier desk</h1><p>Bills and payments at City Care Hospital, Pune.</p></div><div class="actions"><button class="btn btn-secondary">Bill search</button><button class="btn btn-secondary">Close session</button></div></div>' + f"""
<section class="card bill-session" aria-label="Cash session"><div><small>Counter</small><b>Main reception 1</b></div><div><small>Session opened</small><b>24-12-2026 08:00</b></div><div><small>Cash so far</small><b>&#8377; 18,450.00</b></div><div><small>Receipts</small><b>37</b></div>{st("s-ok", "Session open")}</section>
<div class="bill-desk">
<section class="card"><div class="card-head"><h2>Waiting to pay</h2></div>{table(["Patient", "Amount"], waiting, sorted_col=-1)}</section>
<section class="card"><div class="card-head"><h2>Bill</h2><span class="spacer"></span>{st("s-bill", "Bill of supply")}</div>
<div class="section">{bbanner("Imran Shaikh", "UHID 100322 &middot; 58 Y / M &middot; 99XXXXXX43 &middot; OPD visit OP-2026-000451")}</div>
{table(["#", "Service", "Qty", "Rate", "Discount", "Amount"], lines, sorted_col=-1)}
<div class="section"><button class="btn btn-quiet">{ic("plus")}Add line</button></div>
<div class="bill-foot"><div class="hint">Both services are exempt in the tax category master, so this is a bill of supply and carries no tax. A tax invoice adds taxable value, CGST and SGST per line and in the totals. No bill is issued while the tax adviser has not confirmed the rates. A discount above the cashier limit is sent for approval before the bill can be finalised.</div>
<div class="bill-totals">{tot("Gross", "&#8377; 700.00")}{tot("Discount", "&#8377; 0.00")}{tot("Value of exempt supply", "&#8377; 700.00")}{tot("Round off", "&#8377; 0.00")}{tot("Net payable", "&#8377; 700.00", "net")}<small>Rupees Seven Hundred Only</small></div></div>
{state}</section>
</div>"""
desk_body = desk('<div class="savebar"><span>Draft, not yet numbered</span><button class="btn btn-secondary">Discount</button><button class="btn btn-secondary">Finalise <kbd>Ctrl+Enter</kbd></button><button class="btn btn-primary">Finalise and collect <kbd>F9</kbd></button></div>')
desk_final = desk('<div class="savebar"><span>Bill of supply BS/2627/000318, finalised</span><button class="btn btn-secondary">Print</button><button class="btn btn-primary">Collect <kbd>F9</kbd></button></div>')
pay = lambda mode, amt, extra: f'<div class="pay-row"><b>{mode}</b>{field("Amount", amt)}{extra}</div>'
collect_drawer = f"""<div class="scrim"></div><aside class="drawer wide opd" role="dialog" aria-label="Collect payment"><header><h2>Collect payment</h2><button class="icon-btn" aria-label="Close">{ic("x")}</button></header>
<div class="body"><div class="due"><small>Balance due &middot; BS/2627/000318</small><b>&#8377; 700.00</b><span>Imran Shaikh &middot; UHID 100322</span></div>
{pay("Cash", "&#8377; 500.00", field("Cash given", "&#8377; 500.00"))}
{pay("UPI", "&#8377; 100.00", field("UTR number", "412345678901", True, "12 digits from the payer's app"))}
<div class="pay-row card-row"><b>Card</b>{field("Amount", "&#8377; 100.00")}{field("Last 4 digits", "4821", True, "Never the full card number")}{field("Approval code", "A1B2C3", True, "From the card machine slip")}</div>
<div class="bill-totals">{tot("Total received", "&#8377; 700.00")}{tot("Change to return", "&#8377; 0.00", "net")}</div>
{field("Payer name", "Imran Shaikh", hint="Printed on the receipt")}
<div class="hint">Part payment is not allowed: the full balance is collected in one receipt. Cash receipts for one patient in a day must stay below &#8377; 2,00,000.</div></div>
<footer><button class="btn btn-secondary">Cancel</button><button class="btn btn-secondary">Save receipt <kbd>Ctrl+S</kbd></button><button class="btn btn-primary">Save and print</button></footer></aside>"""
# 15-15b. Pharmacy dispense counter PHM-S04 and counter sale PHM-S05 (PHM-103). Conservative rules (owner-delegated):
# batches in FEFO order, expired batches never offered, near-expiry marked; only the same generic, strength and form
# may replace a medicine, with a reason; payment before hand over (Q7); Schedule H and H1 counter lines need the
# prescriber's name, registration number and prescription date (Q5); Schedule X and NDPS items cannot be sold.
ptot = lambda k, v, cls="": f'<div class="pt-row {cls}"><span>{k}</span><b>{v}</b></div>'
waiting_rx = [("Meera Joshi<span class=sub>RX-2026-000812 &middot; Dr Neha Kulkarni &middot; 10:31 &middot; 2 items</span>",),
              ("Kavita Rao<span class=sub>RX-2026-000809 &middot; Dr Neha Kulkarni &middot; 10:02 &middot; 3 items</span>",),
              ("Arjun Desai " + st("s-wait", "Partly given") + "<span class=sub>RX-2026-000771 &middot; Dr Arun Mehta &middot; 22-12-2026 &middot; 1 item left</span>",)]
dl = [("PARACETAMOL 500 mg tablet<span class=sub>Prescribed 10, given 0, remaining 10</span>", "B24817 &middot; exp 08/2027<span class=sub>Earliest expiry, 340 available</span>", "10", "&#8377; 18.40"),
      ("CETIRIZINE 10 mg tablet<span class=sub>Prescribed 5, given 0, remaining 5<br>Other brand of the same generic and strength; reason: prescribed brand out of stock</span>", "C11902 &middot; exp 02/2027 " + st("s-wait", "Near expiry") + "<span class=sub>Earliest expiry, 60 available</span>", "5", "&#8377; 9.50")]
def counter(tab, banner, lines_html, bar, extra=""):
    return '<div class="crumb"><a href="#">Home</a> / Pharmacy</div><div class="page-head"><div><h1>Dispense counter</h1><p>Main pharmacy, City Care Hospital, Pune &middot; licence valid to 31-03-2028</p></div><div class="actions"><button class="btn btn-secondary">Stock</button><button class="btn btn-secondary">Returns</button></div></div>' + f"""
<div class="tabs"><a href="#" class="{"on" if tab == "rx" else ""}">Prescriptions</a><a href="#" class="{"on" if tab == "sale" else ""}">Counter sale</a></div>
<div class="phm-desk{" single" if tab == "sale" else ""}">
{"" if tab == "sale" else '<section class="card"><div class="card-head"><h2>Prescriptions waiting</h2></div><div class="section"><input class="input" placeholder="UHID, mobile or prescription number, or scan the QR" aria-label="Find prescription"></div>' + table(["Patient"], waiting_rx, sorted_col=-1) + '</section>'}
<section class="card"><div class="card-head"><h2>{"Dispensation DS-2026-001245" if tab == "rx" else "Counter sale"}</h2><span class="spacer"></span>{st("s-bill", "Billed") if tab == "rx" else st("s-wait", "Draft")}</div>
<div class="section">{banner}</div>{lines_html}{extra}
{bar}</section></div>"""
rx_lines = table(["Medicine", "Batch", "Qty", "Amount"], dl, sorted_col=-1) + f"""<div class="phm-foot"><div class="hint">Batches are offered earliest expiry first; expired batches are never offered. A different brand of the same generic, strength and form needs a reason. Prices are MRP including GST. Confirm reserves the stock and Bill creates the bill; both are done for this dispensation.</div>
<div class="phm-totals">{ptot("Total (MRP, incl. GST)", "&#8377; 27.90")}{ptot("Round off", "&#8377; 0.10")}{ptot("Net payable", "&#8377; 28.00", "net")}<small>Bill BS/2627/000325 &middot; Rupees Twenty Eight Only</small></div></div>"""
rx_bar = '<div class="savebar phm-bar"><span>Collect &#8377; 28.00 before hand over</span><button class="btn btn-secondary">Cancel</button><button class="btn btn-secondary" disabled>Hand over</button><button class="btn btn-primary">Collect <kbd>F9</kbd></button></div>'
sale_lines = table(["Medicine", "Batch", "Qty", "Amount"], [("CEFIXIME 200 mg tablet " + st("s-info", "Schedule H1") + "<span class=sub>Strip of 10</span>", "F30418 &middot; exp 11/2027<span class=sub>Earliest expiry, 42 available</span>", "10", "&#8377; 109.00")], sorted_col=-1) + f"""<div class="section"><input class="input" placeholder="Add medicine by name, generic or barcode" aria-label="Add medicine">
<h3 class="sec">Prescriber (needed for Schedule H and H1 medicines)</h3><div class="form-grid">{field("Prescriber name", "Dr S Deshpande", True)}{field("Registration number", "MMC 2011/04/1234", True)}{field("Prescription date", "23-12-2026", True, "Within the last 30 days")}<div class="field"><label>Prescription scan</label><button class="btn btn-secondary">Attach file</button><div class="hint">Optional; PDF or image up to 5 MB</div></div></div>
<div class="hint">The sale is entered in the Schedule H1 register at hand over. Schedule H1 items cannot be returned. Schedule X and narcotic or psychotropic (NDPS) items cannot be sold from this counter.</div></div>"""
sale_bar = '<div class="savebar phm-bar"><span>Walk-in sale</span><button class="btn btn-secondary">Cancel</button><button class="btn btn-primary">Confirm <kbd>Ctrl+Enter</kbd></button></div>'
dispense_body = counter("rx", pbanner("Meera Joshi", "UHID 100311 &middot; 35 Y / F &middot; 90XXXXXX17 &middot; RX-2026-000812, Dr Neha Kulkarni, 24-12-2026"), rx_lines, rx_bar)
sale_body = counter("sale", '<div class="form-grid">' + field("Patient or walk-in name", "Rohan Sawant", True, "Pick a registered patient or type a walk-in name") + field("Mobile", "98XXXXXX10", True, "Masked once saved") + '</div>', sale_lines, sale_bar)
# 13d-13e. OPD doctor screens (OPD-103): worklist OPD-S02, consultation OPD-S04. Conservative rules (owner-delegated):
# the worklist lists only the signed-in doctor's visits today at the current facility; earlier visits are shown
# read-only and access-audited only while this visit is open; free-text provisional diagnosis until the ICD-10
# licence is confirmed (Q3); no vitals flags until sign-off (Q5); generic name first in capitals (Q7); a signed
# note never changes, corrections are addenda.
wl = [("<b class=tok>13</b>", "Imran Shaikh<span class=sub>58 Y / M</span>", "Follow-up", "21 min", "Not yet", rowmenu("Imran Shaikh")),
      ("<b class=tok>15</b>", "Farah Khan<span class=sub>41 Y / F</span>", "New", "9 min", "Not yet", rowmenu("Farah Khan")),
      ("<b class=tok>16</b>", "Vijay Patil<span class=sub>63 Y / M</span>", "New", "4 min", "Not yet", rowmenu("Vijay Patil"))]
worklist_body = '<div class="crumb"><a href="#">Home</a> / My patients</div><div class="page-head"><div><h1>My patients today</h1><p>Dr Neha Kulkarni &middot; General Medicine &middot; City Care Hospital, Pune &middot; 24-12-2026</p></div><div class="actions"><button class="btn btn-primary">Call next <kbd>F2</kbd></button></div></div>' + f"""
<div class="tabs"><a href="#" class="on">Waiting <b>3</b></a><a href="#">Vitals done <b>2</b></a><a href="#">In consultation <b>1</b></a><a href="#">Completed <b>11</b></a></div>
<section class="card wl">{table(["Token", "Patient", "Visit type", "Waiting", "Vitals", ""], wl, sorted_col=-1)}
<div class="pager">The list refreshes by itself. Vitals are recorded without high or low flags until the reference ranges are confirmed.</div></section>"""
rx = [("PARACETAMOL<span class=sub>500 mg tablet &middot; oral &middot; take with water</span>", "1 tab", "1-0-1<span class=sub>morning, night</span>", "5 days", "10", "After food"),
      ("CETIRIZINE<span class=sub>10 mg tablet &middot; oral</span>", "1 tab", "0-0-1<span class=sub>night</span>", "5 days", "5", "Any time")]
ta = lambda label, value, rows=3, req=False: f'<div class="field"><label>{label}{" <span class=req>*</span>" if req else ""}</label><textarea class="input" rows="{rows}" aria-label="{label}">{value}</textarea></div>'
consult_body = '<div class="crumb"><a href="#">Home</a> / <a href="#">My patients</a> / Meera Joshi</div>' + f"""
<div class="consult-head">{pbanner("Meera Joshi", "UHID 100311 &middot; 35 Y / F &middot; 90XXXXXX17 &middot; Token 11 &middot; New visit OP-2026-000449")}</div>
<div class="consult">
<aside class="consult-side"><section class="card"><div class="card-head"><h2>Vitals</h2><span class="spacer"></span><span class="muted">10:12</span></div>
<div class="kv-grid one">{kv("Blood pressure", "128 / 84 mm Hg")}{kv("Pulse", "92 /min")}{kv("Temperature", "37.8 &deg;C")}{kv("SpO2", "98 %")}{kv("Weight, BMI", "62 kg, 23.1")}</div>
<div class="pager">Reference ranges are not yet confirmed: no value is flagged; read every reading.</div></section>
<section class="card"><div class="card-head"><h2>Earlier visits</h2></div><div class="kv-grid one">{kv("02-11-2026, Dr Arun Mehta", "Acute gastritis (provisional)")}</div>
<div class="pager">Shown only to the doctor with an open visit or consultation for this patient here, or with audited emergency access and a reason. Every view is recorded in the audit log.</div></section></aside>
<section class="card consult-note"><div class="card-head"><h2>Consultation</h2><span class="spacer"></span>{st("s-wait", "Draft")}</div><div class="section">
{ta("Chief complaints", "Fever and sore throat for 3 days", 2, True)}{ta("History", "No known allergies. No chronic illness.", 2)}{ta("Examination", "Throat congested, no exudate. Chest clear.", 2)}
<h3 class="sec">Diagnosis</h3><div class="dx-row">{field("Diagnosis", "Acute upper respiratory infection", True)}{sel("Certainty", "Provisional")}{chk("Primary", True)}</div>
<button class="btn btn-quiet">{ic("plus")}Add diagnosis</button><div class="hint">Free text until the ICD-10 code list is licensed; up to 10 diagnoses.</div>
{ta("Advice", "Warm saline gargles. Plenty of fluids. Return if fever lasts beyond 3 days.", 2)}
<div class="form-grid">{field("Follow-up after", "7 days", hint="Or pick a date (31-12-2026)")}</div></div></section>
<section class="card consult-rx"><div class="card-head"><h2>Prescription</h2></div>
{table(["Medicine", "Dose", "Frequency", "Duration", "Qty", "Food"], rx, sorted_col=-1)}
<div class="section"><input class="input" placeholder="Add medicine by generic or brand name" aria-label="Add medicine"><div class="hint">Generic name is printed first in capitals. Quantity is calculated for tablets and capsules and can be changed.</div></div></section>
</div>
<div class="savebar consult-bar"><span>Draft saved 10:24. The prescription is numbered and printed once the note is signed.</span><button class="btn btn-primary">Sign and complete <kbd>Ctrl+Enter</kbd></button></div>"""
note_ro = '<section class="card consult-note"><div class="card-head"><h2>Consultation</h2><span class="spacer"></span>' + st("s-ok", "Signed 10:31, Dr Neha Kulkarni") + '</div><div class="kv-grid one">' + kv("Chief complaints", "Fever and sore throat for 3 days") + kv("History", "No known allergies. No chronic illness.") + kv("Examination", "Throat congested, no exudate. Chest clear.") + kv("Diagnosis", "Acute upper respiratory infection (provisional, primary)") + kv("Advice", "Warm saline gargles. Plenty of fluids. Return if fever lasts beyond 3 days.") + kv("Follow-up", "31-12-2026 (after 7 days)") + '</div><div class="pager">The signed note cannot be changed. Corrections are added as signed addenda and printed below the note.</div></section>'
addenda = '<section class="card consult-add"><div class="card-head"><h2>Addenda</h2></div><div class="section">' + kv("24-12-2026 11:05, Dr Neha Kulkarni", "Throat swab sent; review the report at follow-up.") + ta("Add addendum", "", 2) + '<div><button class="btn btn-secondary">Sign addendum</button></div></div></section>'
cs, ce = consult_body.index('<section class="card consult-note">'), consult_body.index('<section class="card consult-rx">')
ev_s = consult_body.index('<section class="card"><div class="card-head"><h2>Earlier visits'); ev_e = consult_body.index('</section>', ev_s) + len('</section>')
signed_body = (consult_body[:ev_s] + consult_body[ev_e:cs] + note_ro + consult_body[ce:]).replace(
    '<input class="input" placeholder="Add medicine by generic or brand name" aria-label="Add medicine"><div class="hint">Generic name is printed first in capitals. Quantity is calculated for tablets and capsules and can be changed.</div>',
    '<div class="hint">Prescription RX-2026-000812, issued 24-12-2026 10:31. Read only after signing.</div>').replace(
    '</div>\n<div class="savebar consult-bar">', addenda + '</div>\n<div class="savebar consult-bar">').replace(
    '<div class="savebar consult-bar"><span>Draft saved 10:24. The prescription is numbered and printed once the note is signed.</span><button class="btn btn-primary">Sign and complete <kbd>Ctrl+Enter</kbd></button></div>',
    '<div class="savebar consult-bar"><span>Completed 10:31 &middot; Prescription RX-2026-000812 issued</span><button class="btn btn-danger-quiet">Withdraw prescription</button><button class="btn btn-primary">Print prescription</button></div>')
withdraw = f"""<div class="scrim top"></div><div class="confirm" role="alertdialog" aria-modal="true" aria-labelledby="wd-t" aria-describedby="wd-d"><h2 id="wd-t">Withdraw prescription RX-2026-000812?</h2>
<p id="wd-d">The pharmacy can no longer dispense it. A prescription the pharmacy has already dispensed cannot be withdrawn.</p>
<div class="field"><label>Reason <span class=req>*</span></label><textarea class="input" rows="2" aria-label="Reason for withdrawal">Wrong medicine strength; new prescription to follow.</textarea><div class="hint">5 to 200 characters; kept with the prescription</div></div>
<div class="row"><button class="btn btn-secondary">Cancel</button><button class="btn btn-danger">Withdraw prescription</button></div></div>"""

# 15c-15k. Pharmacy medicine master, stock and ledger, adjustment, opening stock import, returns, outlet, H1 register
# (PHM-103, part 2). Conservative rules (owner-delegated): stock changes only by opening import or an approved
# adjustment, never by editing a number; a requester never approves their own adjustment or return; expired batches
# are shown to the in-charge for write-off only and never sold; Schedule H1 and cold-chain items are not returnable;
# Schedule X and NDPS items cannot be sold; the H1 register is read-only; no retail brand names in examples.
meds = [("PARACETAMOL 500 mg tablet<span class=sub>MED-000112 &middot; City Pharma Labs</span>", "Tablet", "Strip of 10", "3004 &middot; 5%", "-", st("s-ok", "Active"), rowmenu("PARACETAMOL 500 mg tablet")),
        ("CEFIXIME 200 mg tablet<span class=sub>MED-000148 &middot; Deccan Generics</span>", "Tablet", "Strip of 10", "3004 &middot; 5%", st("s-info", "Schedule H1"), st("s-ok", "Active"), rowmenu("CEFIXIME 200 mg tablet")),
        ("AMOXICILLIN 250 mg/5 mL syrup<span class=sub>MED-000163 &middot; Deccan Generics</span>", "Syrup", "Bottle 60 mL", "3004 &middot; 5%", st("s-info", "Schedule H"), st("s-ok", "Active"), rowmenu("AMOXICILLIN 250 mg/5 mL syrup")),
        ("INSULIN REGULAR 40 IU/mL injection<span class=sub>MED-000171 &middot; Sahyadri Biotech</span>", "Injection", "Vial 10 mL", "3004 &middot; 5%", st("s-info", "Schedule H") + " " + st("s-wait", "Cold chain"), st("s-ok", "Active"), rowmenu("INSULIN REGULAR injection")),
        ("CETIRIZINE 10 mg tablet<span class=sub>MED-000120 &middot; City Pharma Labs</span>", "Tablet", "Strip of 10", "3004 &middot; 5%", "-", st("s-off", "Inactive"), rowmenu("CETIRIZINE 10 mg tablet"))]
phm_tabs = lambda on: '<div class="tabs">' + "".join(f'<a href="#" class="{"on" if t == on else ""}">{t}</a>' for t in ["Medicines", "Stock", "Opening stock", "Returns", "H1 register", "Outlet"]) + "</div>"
phm_head = lambda title, sub, actions="": f'<div class="crumb"><a href="#">Home</a> / <a href="#">Pharmacy</a> / {title}</div><div class="page-head"><div><h1>{title}</h1><p>{sub}</p></div><div class="actions">{actions}</div></div>'
meds_body = phm_head("Medicines", "Medicine master for every outlet of the hospital.", f'<button class="btn btn-secondary">Import</button><button class="btn btn-primary">{ic("plus")}New medicine</button>') + phm_tabs("Medicines") + f"""
<section class="card"><div class="toolbar"><input class="input" placeholder="Generic, brand, code or barcode" aria-label="Search medicines">
<button class="chip-filter on">All<b>5</b></button><button class="chip-filter">Schedule H and H1<b>3</b></button><button class="chip-filter">Cold chain<b>1</b></button><button class="chip-filter">Inactive<b>1</b></button></div>
{table(["Medicine", "Form", "Pack", "HSN and GST", "Controls", "Status", ""], meds, sorted_col=0)}{pager(5)}</section>"""
med_drawer = f"""<div class="scrim"></div><aside class="drawer wide" role="dialog" aria-label="Edit medicine"><header><h2>CEFIXIME 200 mg tablet</h2><button class="icon-btn" aria-label="Close">{ic("x")}</button></header>
<div class="body"><div class="form-grid">{field("Generic name", "CEFIXIME", True, "Capital letters; matches the generic name on prescriptions")}{field("Brand name", "", hint="Optional")}{field("Manufacturer", "Deccan Generics")}{sel("Dosage form", "Tablet", True)}{field("Strength", "200 mg", True)}{sel("Dispensing unit", "Tablet (TAB)", True)}{field("Pack size", "10", True, "Units per strip or pack")}{field("Barcode", "8901234567012", hint="GTIN or EAN-13; unique")}{field("HSN code", "3004", True, "4, 6 or 8 digits")}{sel("Tax category", "Goods at 5%", True, "Rate confirmed by the tax adviser before any sale")}{sel("Schedule", "H1", True)}</div>
{chk("Loose units can be sold", True, "Off for bottles, tubes and vials")}{chk("Narcotic or psychotropic (NDPS)", False, "Cannot be sold from the counter")}{chk("Cold chain", False, "Cold-chain items cannot be returned")}
<div class="notice" role="note">{ic("alert")}<div><b>Schedule H1: not returnable, prescriber needed</b><small>Counter sales need the prescriber's name, registration number and prescription date, and each sale is entered in the H1 register. Schedule X items cannot be sold.</small></div></div>
<div class="hint">The code MED-000148 is given by the system. Changes are recorded in the audit log; stock and bills already made are not changed.</div></div>
<footer><button class="btn btn-danger-quiet">Deactivate</button><span class="spacer"></span><button class="btn btn-secondary">Cancel</button><button class="btn btn-primary">Save</button></footer></aside>"""

batches = [("B22715", "11/2026", "&#8377; 17.90 per strip", "20", "0", "0", st("s-err", "Expired, not sold"), rowmenu("Batch B22715")),
           ("B24817", "08/2027", "&#8377; 18.40 per strip", "340", "10", "330", st("s-ok", "In date"), rowmenu("Batch B24817")),
           ("B25102", "01/2028", "&#8377; 19.10 per strip", "500", "0", "500", st("s-ok", "In date"), rowmenu("Batch B25102"))]
stock_body = phm_head("Stock", "Main pharmacy, City Care Hospital, Pune &middot; batches earliest expiry first.", '<button class="btn btn-secondary">Export</button><button class="btn btn-primary">Request adjustment</button>') + phm_tabs("Stock") + f"""
<section class="card"><div class="toolbar"><input class="input" value="PARACETAMOL 500 mg tablet" aria-label="Search medicine"><button class="chip-filter on">All batches<b>3</b></button><button class="chip-filter">Near expiry<b>0</b></button><button class="chip-filter">Expired<b>1</b></button></div>
{table(["Batch", "Expiry", "MRP", "On hand", "Reserved", "Available", "Status", ""], batches, sorted_col=1)}
<div class="section"><div class="hint">Quantities in tablets. Batches expiring within 90 days are marked near expiry. Expired batches are never offered at the counter; the in-charge writes them off by an approved adjustment. Purchase rates are not shown here.</div></div></section>"""
ledger_drawer = f"""<div class="scrim"></div><aside class="drawer wide" role="dialog" aria-label="Batch B24817"><header><h2>Batch B24817, PARACETAMOL 500 mg tablet</h2><button class="icon-btn" aria-label="Close">{ic("x")}</button></header>
<div class="body" style="align-content:start"><dl class="acct-facts"><dt>Expiry</dt><dd>08/2027</dd><dt>MRP</dt><dd>&#8377; 18.40 per strip of 10 (&#8377; 1.84 per tablet)</dd><dt>On hand</dt><dd>340, of which 10 reserved</dd></dl>
<h3 class="sec">Movements</h3>{table(["When", "Movement", "Quantity", "Balance", "Reference"], [("23-12-2026 16:02", "Returned", "+ 10", "340", "PR-2026-000051"), ("22-12-2026 18:10", "Dispensed", "- 20", "330", "DS-2026-001231"), ("20-12-2026 09:00", "Opening stock", "+ 350", "350", "Import of 20-12-2026")], sorted_col=0)}
<div class="hint">10 tablets are reserved for DS-2026-001245 until hand over; a reservation is not a movement. Movements are never edited or deleted. A wrong count is corrected by an approved adjustment.</div></div>
<footer><button class="btn btn-secondary">Close</button><button class="btn btn-primary">Request adjustment</button></footer></aside>"""
adjust_drawer = f"""<div class="scrim"></div><aside class="drawer" role="dialog" aria-label="Request stock adjustment"><header><h2>Request stock adjustment</h2><button class="icon-btn" aria-label="Close">{ic("x")}</button></header>
<div class="body" style="align-content:start">{field("Medicine and batch", "PARACETAMOL 500 mg tablet, B22715 (expired 11/2026)", True)}{sel("Change", "Decrease", True)}{field("Quantity", "20", True, "Tablets; on hand 20")}{sel("Reason", "Expired write-off", True)}{field("Note", "Expired on the shelf, separated for disposal", True, "5 to 200 characters")}
<div class="hint">Stock changes only when the pharmacist-in-charge approves; you cannot approve your own request. The request and the decision are recorded in the batch movements and the audit log.</div></div>
<footer><button class="btn btn-secondary">Cancel</button><button class="btn btn-primary">Send for approval</button></footer></aside>"""

op_errors = [("14", "expiry", "Must be later than the current month"), ("37", "medicine_code", "No active medicine with this code"), ("212", "loose_units", "Must be 0 to 9 for a strip of 10"), ("418", "batch_no", "Already in stock at this outlet")]
opening_body = phm_head("Opening stock", "Load the stock on the shelves once, when the pharmacy starts using the system.") + phm_tabs("Opening stock") + f"""
<section class="card imp"><div class="section" style="display:grid;gap:14px">
<ol class="steps" aria-label="Import steps">{step(1, "Template", "done")}{step(2, "Upload", "done")}{step(3, "Check", "on")}{step(4, "Load", "")}</ol>
<div class="file-row">{ic("list")}<div><b>opening-stock-main-pharmacy.xlsx</b><small>1,246 rows &middot; for Main pharmacy, City Care Hospital, Pune</small></div><button class="btn btn-quiet">Replace file</button></div>
<div class="tiles">{"".join(f'<div class="tile {c}"><small>{l}</small><b>{v}</b></div>' for l, v, c in [("Rows checked", "1,246", "ok"), ("Errors", "4", "err")])}</div>
<div class="notice" role="status">{ic("alert")}<div><b>Nothing is loaded while the file has errors</b><small>The whole file is checked first. Fix the 4 rows in the file and upload it again; then all rows load together.</small></div></div>
<h3 class="sec">Errors</h3>{table(["Row", "Column", "Problem"], op_errors, sorted_col=0)}
<div class="hint">Up to 20,000 rows per file. Expiry as MM/YYYY; MRP per pack including GST. Every load is recorded with the file name and row counts.</div></div>
<div class="savebar" style="position:static"><span>4 errors to fix</span><button class="btn btn-secondary">Download error report</button><button class="btn btn-primary" disabled>Load 1,246 rows</button></div></section>"""

ret_lines = [("PARACETAMOL 500 mg tablet<span class=sub>B24817 &middot; exp 08/2027</span>", "20", "0", '<input class="input" value="10" aria-label="Return quantity, PARACETAMOL">', "&#8377; 18.40"),
             ("CEFIXIME 200 mg tablet " + st("s-info", "Schedule H1") + "<span class=sub>F30418 &middot; exp 11/2027</span>", "10", "0", "Not returnable", "-")]
returns_body = phm_head("Returns", "Unopened whole strips of the same batch within 7 days of the sale.") + phm_tabs("Returns") + f"""
<div class="phm-desk">
<section class="card"><div class="card-head"><h2>Waiting for approval</h2></div>{table(["Return"], [("Meera Joshi<span class=sub>PR-2026-000052 &middot; &#8377; 18.40 &middot; asked by Farah Khan</span>",), ("Rohan Sawant<span class=sub>PR-2026-000050 &middot; &#8377; 36.80 &middot; asked by you</span>",)], sorted_col=-1)}</section>
<section class="card"><div class="card-head"><h2>Return PR-2026-000052</h2><span class="spacer"></span>{st("s-wait", "Needs approval")}</div>
<div class="section">{pbanner("Meera Joshi", "UHID 100311 &middot; 35 Y / F &middot; 90XXXXXX17 &middot; bill INV/2627/000097, 22-12-2026")}</div>
{table(["Medicine", "Sold", "Returned before", "Return now", "Amount"], ret_lines, sorted_col=-1)}
<div class="section"><dl class="acct-facts"><dt>Reason</dt><dd>Doctor changed the medicine</dd><dt>Asked by</dt><dd>Farah Khan, pharmacist</dd></dl>{field("Comment", "", hint="Required when you reject")}
<div class="hint">On approval the strip goes back to the same batch, billing issues a credit note with CGST and SGST reversed, and a refund is requested in the original payment mode. Schedule H1 and cold-chain items are not returnable. You cannot approve a return you asked for.</div></div>
<div class="savebar phm-bar"><span>Refund &#8377; 18.40 to UPI</span><button class="btn btn-reject">Reject</button><button class="btn btn-primary">Approve</button></div></section></div>"""

outlet_body = phm_head("Outlet", "The pharmacy of this facility as printed on every pharmacy bill.", '<button class="btn btn-primary">Save</button>') + phm_tabs("Outlet") + f"""
<div class="notice" role="status" style="margin-bottom:16px">{ic("alert")}<div><b>Drug licence expires on 15-01-2027, in 22 days</b><small>Sales are refused from the day after expiry. Enter the renewed licence and its new validity here once received.</small></div></div>
<section class="card"><div class="section"><div class="form-grid">{field("Outlet name", "Main pharmacy", True, "Printed on the bill")}{field("Facility", "City Care Hospital, Pune")}{field("Drug licence numbers", "MH-PZ1-123456, MH-PZ1-123457", True, "Retail licences, forms 20 and 21; up to 4, separated by commas")}{field("Licence valid to", "15-01-2027", True)}{sel("Pharmacist-in-charge", "Sanjay Patil, MSPC 12345", True, "Registered pharmacist mapped to this facility")}{sel("Status", "Active", True)}</div>
<div class="hint">One active outlet per facility. Changes are recorded in the audit log.</div></div></section>"""

h1_rows = [("24-12-2026", "Rohan Sawant", "Dr S Deshpande<span class=sub>MMC 2011/04/1234</span>", "CEFIXIME 200 mg tablet", "F30418", "10", "INV/2627/000101", "Sanjay Patil"),
           ("23-12-2026", "Kavita Rao", "Dr Neha Kulkarni<span class=sub>MMC 2015/02/0456</span>", "CEFIXIME 200 mg tablet", "F30418", "10", "INV/2627/000096", "Sanjay Patil")]
h1_body = phm_head("Schedule H1 register", "Main pharmacy, City Care Hospital, Pune &middot; read only, kept at least 3 years.", '<button class="btn btn-secondary">Export</button><button class="btn btn-primary">Print</button>') + phm_tabs("H1 register") + f"""
<section class="card"><div class="toolbar" style="align-items:end">{field("From", "01-12-2026")}{field("To", "24-12-2026")}</div>
{table(["Date", "Patient", "Prescriber", "Medicine", "Batch", "Quantity", "Bill", "Pharmacist"], h1_rows, sorted_col=0)}
<div class="section"><div class="hint">Entries are made at hand over and can never be changed or deleted. Prints on A4 landscape. Each print and export is recorded in the audit log.</div></div></section>"""


ret_find = [("PARACETAMOL 500 mg tablet<span class=sub>B24817 &middot; exp 08/2027 &middot; strip of 10</span>", "20", "0", '<input class="input" value="10" aria-label="Return quantity, PARACETAMOL">', "&#8377; 18.40"),
            ("CEFIXIME 200 mg tablet " + st("s-info", "Schedule H1") + "<span class=sub>F30418 &middot; exp 11/2027</span>", "10", "0", "Not returnable", "-")]
return_req_body = phm_head("Returns", "Unopened whole strips of the same batch within 7 days of the sale.") + phm_tabs("Returns") + f"""
<section class="card"><div class="toolbar" style="align-items:end"><div class="field"><label for="rt-q">Find the sale</label><input class="input" id="rt-q" value="INV/2627/000097" placeholder="Bill number, UHID or mobile"></div><button class="btn btn-secondary">Find</button></div>
<div class="section">{pbanner("Meera Joshi", "UHID 100311 &middot; 35 Y / F &middot; 90XXXXXX17 &middot; bill INV/2627/000097, 22-12-2026 &middot; 2 days ago, returnable until 29-12-2026")}</div>
{table(["Medicine", "Sold", "Returned before", "Return now", "Amount"], ret_find, sorted_col=-1)}
<div class="section"><div class="form-grid">{sel("Reason", "Doctor changed the medicine", True, "Not needed, doctor changed the medicine, wrong item, adverse reaction or other")}{field("Note", "", hint="Required for other; 5 to 200 characters")}</div>
<div class="hint" style="margin-top:12px">Only unopened whole strips of the batch sold, up to the quantity sold less earlier returns. A sale older than 7 days, Schedule H1 and cold-chain items cannot be returned. The pharmacist-in-charge approves; you cannot approve your own request. Stock and money change only on approval.</div></div>
<div class="savebar phm-bar"><span>Return &#8377; 18.40</span><button class="btn btn-secondary">Cancel</button><button class="btn btn-primary">Request return</button></div></section>"""
# 14c-14i. Billing masters, tariff, bill search, credit notes and refunds, cash session and day-end, GST register
# (BILL-103, part 2). Conservative rules (owner-delegated): rates live only in the tax category master and are
# marked unconfirmed until the tax adviser confirms them; a rate change is a new effective-dated version, never an
# edit of the rate billed; prices take an effective date and past prices never change; a finalised bill is never
# edited (cancel the same day with approval, otherwise a credit note); a requester never approves their own request;
# mobile numbers masked; card numbers never beyond the last 4 digits; variances need a reason and a supervisor.
inr = lambda v: f"&#8377; {v}"
svc_rows = [("REG_FEE", "Registration fee", "Front office", "999312", "Healthcare, exempt", "Registration", st("s-ok", "Active"), rowmenu("Registration fee")),
            ("OPD_CONSULT_NEW", "Consultation, new visit", "All OPD", "999312", "Healthcare, exempt", "Consultation", st("s-ok", "Active"), rowmenu("Consultation, new visit")),
            ("OPD_CONSULT_FOLLOWUP", "Consultation, follow-up", "All OPD", "999312", "Healthcare, exempt", "Consultation", st("s-ok", "Active"), rowmenu("Consultation, follow-up")),
            ("OPD_AFTER_HOURS", "After-hours charge", "All OPD", "999312", "Healthcare, exempt", "Consultation", st("s-ok", "Active"), rowmenu("After-hours charge")),
            ("MED_CERT", "Medical certificate", "All OPD", "998399", "Taxable 18%", "Other income", st("s-ok", "Active"), rowmenu("Medical certificate")),
            ("CARD_REPRINT", "Card reprint", "Front office", "999312", "Healthcare, exempt", "Registration", st("s-off", "Inactive"), rowmenu("Card reprint"))]
svc_rows = [(f"{r[1]}<span class=sub>{r[0]}</span>",) + r[2:] for r in svc_rows]
services_body = head("Billing services", "What can be billed, its SAC or HSN code and tax category.",
                     f'<button class="btn btn-secondary">Import</button><button class="btn btn-primary">{ic("plus")}New service</button>') + f"""
<div class="tabs"><a href="#" class="on">Services</a><a href="#">Tax categories</a><a href="#">Tariff</a></div>
<section class="card"><div class="toolbar"><input class="input" placeholder="Search by code or name" aria-label="Search services">
<button class="chip-filter on">All<b>6</b></button><button class="chip-filter">Active<b>5</b></button><button class="chip-filter">Inactive<b>1</b></button></div>
{table(["Service", "Department", "SAC / HSN", "Tax category", "Revenue head", "Status", ""], svc_rows, sorted_col=0)}{pager(6)}</section>"""
svc_drawer = f"""<div class="scrim"></div><aside class="drawer" role="dialog" aria-label="Edit service"><header><h2>Medical certificate</h2><button class="icon-btn" aria-label="Close">{ic("x")}</button></header>
<div class="body">{field("Code", "MED_CERT", True, "Capital letters and underscores; cannot be changed after the first bill")}{field("Name", "Medical certificate", True, "Printed on the bill")}{field("Name in local language", "&#2357;&#2376;&#2342;&#2381;&#2351;&#2325;&#2368;&#2351; &#2346;&#2381;&#2352;&#2350;&#2366;&#2339;&#2346;&#2340;&#2381;&#2352;", hint="Optional, printed below the name")}
{sel("Department", "All OPD")}{field("SAC or HSN code", "998399", True, "SAC: 6 digits starting 99. HSN: 4, 6 or 8 digits")}{sel("Tax category", "Taxable 18%", True, "Rates come from the tax category; the rate in force on the bill date is used")}{sel("Revenue head", "Other income", True)}
{chk("Cashier can add it to a bill", True)}{chk("Quantity can be changed", False)}
<div class="hint">Changes apply to bills finalised from now on. Finalised bills keep the code, name and rate they were billed with.</div></div>
<footer><button class="btn btn-danger-quiet">Deactivate</button><span class="spacer"></span><button class="btn btn-secondary">Cancel</button><button class="btn btn-primary">Save</button></footer></aside>"""

tax_rows = [("Healthcare services, exempt<span class=sub>EXEMPT_HEALTHCARE</span>", "Exempt", "0%", "12/2017-CT(Rate) entry 74", "01-04-2026", st("s-wait", "Not confirmed"), rowmenu("Healthcare services, exempt")),
            ("Nil rated<span class=sub>NIL</span>", "Nil", "0%", "-", "01-04-2026", st("s-wait", "Not confirmed"), rowmenu("Nil rated")),
            ("Goods at 5%<span class=sub>GST_5</span>", "Taxable", "5%", "1/2017-CT(Rate)", "01-04-2026", st("s-wait", "Not confirmed"), rowmenu("Goods at 5%")),
            ("Services at 18%<span class=sub>GST_18</span>", "Taxable", "18%", "11/2017-CT(Rate)", "01-04-2026", st("s-wait", "Not confirmed"), rowmenu("Services at 18%")),
            ("Goods at 40%<span class=sub>GST_40</span>", "Taxable", "40%", "1/2017-CT(Rate)", "01-04-2026", st("s-wait", "Not confirmed"), rowmenu("Goods at 40%"))]
tax_body = head("Tax categories", "GST treatment and rate per category, with the date each rate applies from.",
                f'<button class="btn btn-primary">{ic("plus")}New category</button>') + f"""
<div class="tabs"><a href="#">Services</a><a href="#" class="on">Tax categories</a><a href="#">Tariff</a></div>
<div class="notice" role="note" style="margin-bottom:16px">{ic("alert")}<div><b>Rates are not yet confirmed by your tax adviser</b><small>No bill can be finalised until each category in use is confirmed. CGST and SGST are each half of the rate; the rate in force on the bill date is used and kept on the bill.</small></div></div>
<section class="card">{table(["Category", "Treatment", "GST rate", "Notification", "Applies from", "Status", ""], tax_rows, sorted_col=0)}</section>"""
tax_drawer = f"""<div class="scrim"></div><aside class="drawer bill-act" role="dialog" aria-label="New version of Services at 18%"><header><h2>New version: Services at 18%</h2><button class="icon-btn" aria-label="Close">{ic("x")}</button></header>
<div class="body">{sel("Treatment", "Taxable", True)}{field("GST rate", "18", True, "Total rate in %; CGST and SGST are each half")}{field("Notification reference", "11/2017-CT(Rate)")}{field("Applies from", "01-01-2027", True, "Not before the last bill with this category (24-12-2026)")}
{chk("Confirmed by the tax adviser", False, "Record who confirmed it in the note below")}{field("Note", "", hint="5 to 200 characters; kept in the audit log")}
<h3 class="sec">History</h3>{table(["Applies from", "Rate", "Confirmed", "By"], [("01-04-2026", "18%", "No", "Seeded")], sorted_col=0)}
<div class="hint">A rate is never edited in place: each change is a new version from a date. Bills already finalised keep the rate they were billed with.</div></div>
<footer><button class="btn btn-secondary">Cancel</button><button class="btn btn-primary">Save version</button></footer></aside>"""

tariff_rows = [("Consultation, new visit<span class=sub>OPD_CONSULT_NEW</span>", inr("500.00"), "Dr Neha Kulkarni " + inr("600.00") + "<span class=sub>Dr Arun Mehta " + inr("700.00") + "</span>", inr("550.00") + " from 01-01-2027", rowmenu("Consultation, new visit")),
               ("Consultation, follow-up<span class=sub>OPD_CONSULT_FOLLOWUP</span>", inr("300.00"), "-", "-", rowmenu("Consultation, follow-up")),
               ("After-hours charge<span class=sub>OPD_AFTER_HOURS</span>", inr("200.00"), "-", "-", rowmenu("After-hours charge")),
               ("Registration fee<span class=sub>REG_FEE</span>", inr("200.00"), "-", "-", rowmenu("Registration fee")),
               ("Medical certificate<span class=sub>MED_CERT</span>", inr("1,000.00"), "-", "-", rowmenu("Medical certificate"))]
tariff_body = head("Tariff", "Cash prices per service at a facility; a doctor's own price wins over the general price.",
                   '<button class="btn btn-secondary">Export</button><button class="btn btn-secondary">Bulk revise %</button>') + f"""
<div class="tabs"><a href="#">Services</a><a href="#">Tax categories</a><a href="#" class="on">Tariff</a></div>
<section class="card"><div class="toolbar bill-filters">{sel("Facility", "City Care Hospital, Pune")}{field("Prices on", "24-12-2026")}{sel("Payer", "Cash")}<div class="field"><label for="tf-q">Service</label><input class="input" id="tf-q" placeholder="Search service"></div></div>
{table(["Service", "General price", "Doctor prices", "Next change", ""], tariff_rows, sorted_col=0)}
<div class="section"><div class="hint">Prices exclude tax. A new price applies from the date you choose (tomorrow by default) and closes the earlier one; past prices never change. A service without a price shows red on the cashier desk and cannot be billed.</div></div></section>"""
tariff_drawer = f"""<div class="scrim"></div><aside class="drawer bill-act" role="dialog" aria-label="Bulk revise prices"><header><h2>Bulk revise prices</h2><button class="icon-btn" aria-label="Close">{ic("x")}</button></header>
<div class="body">{sel("Services", "All consultation services (4)", True)}{field("Change by", "10", True, "% up; use a minus sign to lower")}{sel("Rounding", "To the nearest &#8377; 10")}{field("Applies from", "01-01-2027", True, "Tomorrow or later")}
<h3 class="sec">Preview</h3>{table(["Service", "Now", "From 01-01-2027"], [("Consultation, new visit", inr("500.00"), inr("550.00")), ("Dr Neha Kulkarni", inr("600.00"), inr("660.00")), ("Consultation, follow-up", inr("300.00"), inr("330.00"))], sorted_col=-1)}
<div class="hint">New price rows are created; current prices stay in force until the date. Recorded in the audit log.</div></div>
<footer><button class="btn btn-secondary">Cancel</button><button class="btn btn-primary">Create 6 new prices</button></footer></aside>"""

bills = [("BS/2627/000318<span class=sub>Bill of supply</span>", "24-12-2026", "Imran Shaikh<span class=sub>UHID 100322</span>", inr("700.00"), "Priya Nair", st("s-ok", "Paid"), rowmenu("BS/2627/000318")),
         ("INV/2627/000094<span class=sub>Tax invoice</span>", "24-12-2026", "Kavita Rao<span class=sub>UHID 100298</span>", inr("1,680.00"), "Priya Nair", st("s-ok", "Paid"), rowmenu("INV/2627/000094")),
         ("BS/2627/000317<span class=sub>Bill of supply</span>", "24-12-2026", "Sunita Pawar<span class=sub>UHID 100340</span>", inr("200.00"), "Rahul Verma", st("s-wait", "Due"), rowmenu("BS/2627/000317")),
         ("BS/2627/000312<span class=sub>Bill of supply</span>", "23-12-2026", "Ravi Kulkarni<span class=sub>UHID 100245</span>", inr("500.00"), "Rahul Verma", st("s-off", "Cancelled"), rowmenu("BS/2627/000312")),
         ("CN/2627/000004<span class=sub>Credit note</span>", "23-12-2026", "Arjun Desai<span class=sub>UHID 100356</span>", "- " + inr("300.00"), "Priya Nair", st("s-bill", "Issued"), rowmenu("CN/2627/000004"))]
search_body = '<div class="crumb"><a href="#">Home</a> / <a href="#">Billing</a> / Bill search</div><div class="page-head"><div><h1>Bill search</h1><p>Find bills, receipts and credit notes; reprint, cancel or correct.</p></div><div class="actions"><button class="btn btn-secondary">Cashier desk</button></div></div>' + f"""
<section class="card"><div class="toolbar bill-filters"><div class="field"><label for="bs-q">Search</label><input class="input" id="bs-q" placeholder="Bill number, UHID or mobile"></div>{field("From", "23-12-2026")}{field("To", "24-12-2026")}{sel("Type", "All types")}{sel("Status", "All")}{sel("Cashier", "All cashiers")}</div>
{table(["Number", "Date", "Patient", "Amount", "Cashier", "Status", ""], bills, sorted_col=1)}{pager(5)}</section>"""
reprint = f"""<div class="scrim"></div><div class="confirm" role="alertdialog" aria-modal="true" aria-labelledby="rp-t" aria-describedby="rp-d"><h2 id="rp-t">Reprint INV/2627/000094?</h2>
<p id="rp-d">The copy is marked "Duplicate for recipient" and the reprint is recorded with your reason.</p>
{sel("Reason", "Patient lost the copy", True)}
<div class="row"><button class="btn btn-secondary">Cancel</button><button class="btn btn-primary">Reprint</button></div></div>"""
bill_detail = f"""<div class="scrim"></div><aside class="drawer wide bill-act" role="dialog" aria-label="Bill INV/2627/000094"><header><h2>Tax invoice INV/2627/000094</h2><button class="icon-btn" aria-label="Close">{ic("x")}</button></header>
<div class="body"><dl class="acct-facts"><dt>Patient</dt><dd>Kavita Rao, UHID 100298, 98XXXXXX56</dd><dt>Date</dt><dd>24-12-2026 10:42</dd><dt>GSTIN</dt><dd>27ABCDE1234F1Z5, place of supply 27-Maharashtra</dd><dt>Status</dt><dd>{st("s-ok", "Paid")} Receipt RC-2026-004512, UPI</dd></dl>
{table(["Service", "Taxable", "CGST + SGST", "Total"], [("Consultation, Dr Neha Kulkarni<span class=sub>SAC 999312 &middot; exempt</span>", inr("500.00"), "-", inr("500.00")), ("Medical certificate<span class=sub>SAC 998399 &middot; 18%</span>", inr("1,000.00"), inr("90.00") + " + " + inr("90.00") + "<span class=sub>9% + 9%</span>", inr("1,180.00"))], sorted_col=-1)}
<div class="bill-totals" style="margin-top:12px">{tot("Value of exempt supply", inr("500.00"))}{tot("Taxable value", inr("1,000.00"))}{tot("CGST", inr("90.00"))}{tot("SGST", inr("90.00"))}{tot("Net", inr("1,680.00"), "net")}<small>Rupees One Thousand Six Hundred Eighty Only</small></div>
<div class="hint">A finalised bill is never edited. It can be cancelled with a supervisor's approval only on the bill date while the session that finalised it is open; after that, issue a credit note.</div></div>
<footer><button class="btn btn-secondary">Request cancel</button><button class="btn btn-secondary">Credit note</button><button class="btn btn-secondary">Request refund</button><button class="btn btn-primary">Reprint</button></footer></aside>"""

refunds = [("Refund request &middot; RC-2026-004498<span class=sub>Against BS/2627/000312</span>", "Ravi Kulkarni<span class=sub>UHID 100245</span>", inr("500.00"), "UPI paid, refund in cash", "Rahul Verma", st("s-wait", "Needs approval"), rowmenu("Refund for Ravi Kulkarni"))]
refund_body = '<div class="crumb"><a href="#">Home</a> / <a href="#">Billing</a> / Credit notes and refunds</div><div class="page-head"><div><h1>Credit notes and refunds</h1><p>Requests wait for a supervisor; approved refunds are paid from an open cash session.</p></div></div>' + f"""
<div class="tabs"><a href="#" class="on">Requests <b>1</b></a><a href="#">Approved <b>1</b></a><a href="#">Paid <b>1</b></a></div>
<section class="card">{table(["Request", "Patient", "Amount", "Mode", "Requested by", "Status", ""], refunds, sorted_col=-1)}</section>"""
refund_drawer = f"""<div class="scrim"></div><aside class="drawer" role="dialog" aria-label="Refund request"><header><h2>Refund &#8377; 500.00 to Ravi Kulkarni</h2><button class="icon-btn" aria-label="Close">{ic("x")}</button></header>
<div class="body"><dl class="wf-facts"><dt>Bill</dt><dd>BS/2627/000312, 23-12-2026, cancelled</dd><dt>Receipt</dt><dd>RC-2026-004498, UPI, UTR ending 8901</dd><dt>Refundable</dt><dd>&#8377; 500.00</dd><dt>Refund mode</dt><dd>Cash (paid by UPI)</dd><dt>Reason</dt><dd>Visit cancelled before consultation</dd><dt>Asked by</dt><dd>Rahul Verma, cashier</dd></dl>
<div class="notice" role="note">{ic("alert")}<div><b>Needs approval</b><small>A cash refund of a UPI or card payment, or any cash refund above &#8377; 5,000, needs a supervisor. You cannot approve a request you made.</small></div></div>
{field("Comment", "", hint="Required when you reject")}</div>
<footer><button class="btn btn-reject">Reject</button><button class="btn btn-primary">Approve</button></footer></aside>"""

den = [("&#8377; 500", "29", "14,500.00"), ("&#8377; 200", "12", "2,400.00"), ("&#8377; 100", "20", "2,000.00"), ("&#8377; 50", "11", "550.00"), ("&#8377; 20", "5", "100.00"), ("&#8377; 10", "6", "60.00"), ("Coins", "", "40.00")]
den_fields = "".join(field(f"{d} {'(amount)' if not n else 'notes'}", n or a, hint=("" if not n else inr(a))) for d, n, a in den)
close_drawer = f"""<div class="scrim"></div><aside class="drawer wide bill-act" role="dialog" aria-label="Close cash session"><header><h2>Close cash session</h2><button class="icon-btn" aria-label="Close">{ic("x")}</button></header>
<div class="body"><dl class="acct-facts"><dt>Counter</dt><dd>Main reception 1</dd><dt>Opened</dt><dd>24-12-2026 08:00, float &#8377; 2,000.00</dd><dt>Cashier</dt><dd>Priya Nair</dd></dl>
<h3 class="sec">Cash count</h3><div class="form-grid">{den_fields}</div>
<div class="bill-totals" style="margin-top:12px">{tot("Opening float", inr("2,000.00"))}{tot("Cash received", inr("18,450.00"))}{tot("Cash refunds", "- " + inr("300.00"))}{tot("Expected cash", inr("20,150.00"))}{tot("Counted cash", inr("19,650.00"))}{tot("UPI received", inr("9,300.00"))}{tot("Card received", inr("4,150.00"))}{tot("Variance", "- " + inr("500.00"), "net")}</div>
{field("Reason for the variance", "Change given twice at 11:20, patient to return", True, "Required when counted cash differs; 5 to 200 characters")}
<div class="hint">With a variance the session waits for a supervisor's approval (not yours) and then closes. A closed session cannot be changed.</div></div>
<footer><button class="btn btn-secondary">Cancel</button><button class="btn btn-primary">Close and send for approval</button></footer></aside>"""
open_body = '<div class="crumb"><a href="#">Home</a> / Billing</div><div class="page-head"><div><h1>Cashier desk</h1><p>Bills and payments at City Care Hospital, Pune.</p></div></div>' + f"""
<section class="card" style="max-width:560px"><div class="card-head"><h2>Open your cash session</h2></div><div class="section">
<div class="form-grid">{field("Counter name", "Main reception 1", True, "Last used counter")}{field("Opening float", inr("2,000.00"), True, "Cash in the drawer now; 0 or more")}</div>
<div class="hint">Bills, receipts and refunds need an open session. You can have one open session at this facility.</div></div>
<div class="savebar" style="position:static"><span></span><button class="btn btn-primary">Open session</button></div></section>"""

day_kpis = "".join(f'<div class="card kpi"><small>{a}</small><b>{b}</b><em class="muted">{c}</em></div>' for a, b, c in
                   [("Collected", inr("36,100"), "2 sessions closed, 1 open"), ("Cash", inr("22,650"), "Less refunds: " + inr("22,350")), ("UPI", inr("9,300"), "28 receipts"), ("Card", inr("4,150"), "6 receipts")])
dayend_body = '<div class="crumb"><a href="#">Home</a> / <a href="#">Billing</a> / Day-end</div><div class="page-head"><div><h1>Day-end summary</h1><p>City Care Hospital, Pune &middot; 24-12-2026</p></div><div class="actions"><button class="btn btn-secondary">Print day-end</button></div></div>' + f"""
<div class="kpis">{day_kpis}</div>
<section class="card" style="margin-bottom:16px"><div class="card-head"><h2>Cash sessions</h2></div>
{table(["Cashier", "Counter", "Opened", "Closed", "Expected", "Counted", "Variance", "Status", ""], [("Priya Nair", "Main reception 1", "08:00", "17:05", inr("20,150.00"), inr("19,650.00"), "- " + inr("500.00"), st("s-wait", "Needs approval"), rowmenu("Session of Priya Nair")), ("Rahul Verma", "Main reception 2", "09:00", "17:10", inr("4,200.00"), inr("4,200.00"), inr("0.00"), st("s-ok", "Closed"), rowmenu("Session of Rahul Verma")), ("Pharmacy counter", "Main pharmacy", "08:30", "-", "-", "-", "-", st("s-info", "Open"), rowmenu("Pharmacy session"))], sorted_col=-1)}</section>
<section class="card" style="margin-bottom:16px"><div class="card-head"><h2>Numbers issued</h2></div>
{table(["Series", "First", "Last", "Count", "Cancelled"], [("Bill of supply", "BS/2627/000281", "BS/2627/000318", "38", "-"), ("Tax invoice", "INV/2627/000091", "INV/2627/000094", "4", "-"), ("Credit note", "-", "-", "0", "-"), ("Receipt", "RC-2026-004475", "RC-2026-004512", "38", "-")], sorted_col=-1)}</section>
<section class="card"><div class="card-head"><h2>Discounts, cancellations and refunds</h2></div>
{table(["Type", "Number", "Amount", "Reason", "Approved by"], [("Discount", "BS/2627/000301", inr("100.00"), "Senior citizen", "Within cashier limit"), ("Refund", "RF-2026-000031", inr("300.00"), "Service not rendered", "Anil Gupta"), ("Variance", "Main reception 1", "- " + inr("500.00"), "Change given twice", "Waiting")], sorted_col=-1)}</section>"""

gst_rows = [("24-12-2026", "INV/2627/000094", "Tax invoice", "Unregistered", inr("500.00"), inr("1,000.00"), "18%", inr("90.00"), inr("90.00")),
            ("24-12-2026", "BS/2627/000318", "Bill of supply", "Unregistered", inr("700.00"), inr("0.00"), "-", "-", "-"),
            ("23-12-2026", "CN/2627/000004", "Credit note", "Unregistered", "- " + inr("300.00"), inr("0.00"), "-", "-", "-")]
gst_body = '<div class="crumb"><a href="#">Home</a> / <a href="#">Reports</a> / GST outward register</div><div class="page-head"><div><h1>GST outward register</h1><p>Bills and credit notes with taxable value and tax by rate.</p></div><div class="actions"><button class="btn btn-secondary">Export CSV</button></div></div>' + f"""
<section class="card"><div class="toolbar bill-filters">{sel("GSTIN", "27ABCDE1234F1Z5 (Maharashtra)")}{field("From", "01-12-2026")}{field("To", "24-12-2026")}</div>
{table(["Date", "Number", "Type", "Recipient GSTIN", "Exempt value", "Taxable value", "Rate", "CGST", "SGST"], gst_rows, sorted_col=0)}
<div class="bill-foot"><div class="hint">Credit notes show as negative entries. The recipient GSTIN is shown only when a registered business paid; the register and its export carry no patient names, mobile numbers or addresses.</div><div class="bill-totals">{tot("Exempt value", inr("2,48,600.00"))}{tot("Taxable value", inr("12,000.00"))}{tot("CGST", inr("1,080.00"))}{tot("SGST", inr("1,080.00"))}</div></div></section>"""


# 14q-14t. Money-moving requests from the bill (BILL-103). Conservative rules (owner-delegated): cancel only on the bill
# date while the finalising session is open, with a supervisor's approval; a credit note and a refund are requests that
# a supervisor approves (never the requester); a refund is paid only from the payer's open cash session.
cancel_req = f"""<div class="scrim"></div><div class="confirm" role="alertdialog" aria-modal="true" aria-labelledby="cx-t" aria-describedby="cx-d"><h2 id="cx-t">Request cancel of INV/2627/000094?</h2>
<p id="cx-d">A supervisor approves it. The number is kept and shown as cancelled in the day-end; the paid amount becomes refundable. Allowed only today while the session that finalised it is open; after that, request a credit note.</p>
{sel("Charges after cancel", "Keep for a new bill", True, "Or cancel the charges as well")}{field("Reason", "", True, "5 to 200 characters")}
<div class="row"><button class="btn btn-secondary">Back</button><button class="btn btn-primary">Send for approval</button></div></div>"""
cn_lines = [(chk("Medical certificate", True, "Billed 1 &middot; &#8377; 1,000.00 + 18% GST"), '<input class="input" value="1" aria-label="Quantity to credit, Medical certificate">', inr("1,180.00")),
            (chk("Consultation, Dr Neha Kulkarni", False, "Billed 1 &middot; exempt"), "-", "-")]
credit_drawer = f"""<div class="scrim"></div><aside class="drawer wide bill-act" role="dialog" aria-label="Request credit note"><header><h2>Request credit note against INV/2627/000094</h2><button class="icon-btn" aria-label="Close">{ic("x")}</button></header>
<div class="body"><dl class="acct-facts"><dt>Patient</dt><dd>Kavita Rao, UHID 100298</dd><dt>Bill</dt><dd>Tax invoice, 24-12-2026, paid</dd></dl>
{table(["Line", "Quantity to credit", "Total with tax"], cn_lines, sorted_col=-1)}
{sel("Reason", "Service not rendered", True)}{field("Note", "Certificate not issued, patient left", True, "5 to 200 characters")}
<div class="bill-totals">{tot("Taxable value reversed", inr("1,000.00"))}{tot("CGST reversed", inr("90.00"))}{tot("SGST reversed", inr("90.00"))}{tot("Credit note total", inr("1,180.00"), "net")}</div>
<div class="notice" role="note">{ic("alert")}<div><b>Needs a supervisor's approval</b><small>The credit note number is taken from the credit note series of the same GSTIN only when it is approved. Tax is reversed at the rate billed. You cannot approve a request you made. A refund is requested separately.</small></div></div></div>
<footer><button class="btn btn-secondary">Cancel</button><button class="btn btn-primary">Send for approval</button></footer></aside>"""
refund_req = f"""<div class="scrim"></div><aside class="drawer bill-act" role="dialog" aria-label="Request refund"><header><h2>Request refund</h2><button class="icon-btn" aria-label="Close">{ic("x")}</button></header>
<div class="body"><dl class="wf-facts"><dt>Receipt</dt><dd>RC-2026-004512, UPI, UTR ending 2210</dd><dt>Paid</dt><dd>&#8377; 1,680.00</dd><dt>Refundable</dt><dd>&#8377; 1,180.00 (credit note CN/2627/000005)</dd></dl>
{field("Amount", inr("1,180.00"), True, "Up to the refundable amount")}{sel("Refund mode", "UPI, same as paid", True, "Cash for a UPI or card payment, or any cash refund above &#8377; 5,000, needs a supervisor")}{field("Reason", "Certificate not issued, patient left", True, "5 to 200 characters")}
<div class="hint">Every refund is approved by a supervisor other than you before it is paid. Nothing is paid from this screen.</div></div>
<footer><button class="btn btn-secondary">Cancel</button><button class="btn btn-primary">Send for approval</button></footer></aside>"""
pay_drawer = f"""<div class="scrim"></div><aside class="drawer bill-act" role="dialog" aria-label="Pay refund"><header><h2>Pay refund &#8377; 300.00 to Arjun Desai</h2><button class="icon-btn" aria-label="Close">{ic("x")}</button></header>
<div class="body"><dl class="wf-facts"><dt>Request</dt><dd>Against CN/2627/000004, service not rendered</dd><dt>Approved by</dt><dd>Anil Gupta, 24-12-2026 12:10</dd><dt>Mode</dt><dd>Cash, same as paid</dd><dt>Paid from</dt><dd>Your session, Main reception 1 (open)</dd></dl>
{field("Amount", inr("300.00"), hint="The approved amount; cannot be changed")}{field("Received by", "Arjun Desai", True, "Printed on the refund voucher")}
<div class="hint">A refund voucher number is taken when you pay, and the cash leaves your session's expected cash. For a UPI or card refund, enter the reversal reference. With no open session, pay is refused: open your cash session first.</div></div>
<footer><button class="btn btn-secondary">Cancel</button><button class="btn btn-primary">Pay and print voucher</button></footer></aside>"""
approved_rows = [("CN/2627/000004 &middot; RC-2026-004470<span class=sub>Service not rendered</span>", "Arjun Desai<span class=sub>UHID 100356</span>", inr("300.00"), "Cash, same mode", "Priya Nair", st("s-ok", "Approved"), rowmenu("Refund for Arjun Desai"))]
approved_body = '<div class="crumb"><a href="#">Home</a> / <a href="#">Billing</a> / Credit notes and refunds</div><div class="page-head"><div><h1>Credit notes and refunds</h1><p>Requests wait for a supervisor; approved refunds are paid from an open cash session.</p></div></div>' + f"""
<div class="tabs"><a href="#">Requests <b>1</b></a><a href="#" class="on">Approved <b>1</b></a><a href="#">Paid <b>1</b></a></div>
<section class="card">{table(["Request", "Patient", "Amount", "Mode", "Requested by", "Status", ""], approved_rows, sorted_col=-1)}</section>"""


# 16. CRUD template (WEB-036, standard 04 sections 5 to 8): list, view drawer with History, export progress
depts = [("Cardiology<span class=sub>CARD</span>", "City Care Hospital, Pune", "Dr Asha Sharma", "18", st("s-ok", "Active"), rowmenu("Cardiology")),
         ("Dermatology<span class=sub>DERM</span>", "City Care Hospital, Pune", "Dr Neel Rao", "6", st("s-ok", "Active"), rowmenu("Dermatology")),
         ("Emergency medicine<span class=sub>EMER</span>", "City Care Hospital, Pune", "Dr Kavya Iyer", "24", st("s-ok", "Active"), rowmenu("Emergency medicine")),
         ("General medicine<span class=sub>GENM</span>", "City Care Clinic, Baner", "Dr Asha Sharma", "12", st("s-ok", "Active"), rowmenu("General medicine")),
         ("Neurology<span class=sub>NEUR</span>", "City Care Hospital, Pune", "-", "0", st("s-off", "Inactive"), rowmenu("Neurology")),
         ("Orthopaedics<span class=sub>ORTH</span>", "City Care Hospital, Pune", "Dr Neel Rao", "9", st("s-ok", "Active"), rowmenu("Orthopaedics"))]
crud_tools = (f'<button class="btn btn-secondary">Export{ic("chev")}</button><button class="btn btn-quiet">Columns</button>'
              '<button class="btn btn-quiet" aria-label="Smaller text">A-</button><button class="btn btn-quiet" aria-label="Larger text">A+</button>'
              f'<button class="icon-btn" aria-label="Refresh">{ic("refresh")}</button>')
crud_body = ('<div class="crumb"><a href="#">Administration</a> / <a href="#">Organisation</a> / Departments</div>'
             f'<div class="page-head"><div><h1>Departments <span class="count-badge">64</span></h1><p>Clinical and support departments of each facility.</p></div>'
             f'<div class="actions"><button class="btn btn-primary">{ic("plus")}Add department</button></div></div>'
             f"""<section class="card"><div class="toolbar"><input class="input" placeholder="Search by name or code" aria-label="Search departments">
<button class="chip-filter on">Active<b>58</b></button><button class="chip-filter">Inactive<b>6</b></button><button class="chip-filter">Facility</button><span class="spacer"></span>{crud_tools}</div>
{table(["Department", "Facility", "Head", "Staff", "Status", ""], depts)}
<div class="pager"><span>1-50 of 64</span><span class="spacer"></span><label>Rows per page <select class="input" style="width:auto"><option>50</option></select></label><button class="btn btn-quiet">Previous</button><button class="btn btn-quiet">Next</button></div></section>""")
hist = [("06-12-2026 15:45", "Ravi Kumar", "Changed", ["Name: Cardiology unit -> Cardiology", "Head: Dr Neel Rao -> Dr Asha Sharma"], ""),
        ("02-12-2026 10:12", "Ravi Kumar", "Changed", ["Contact mobile changed"], ""),
        ("28-11-2026 18:30", "", "Reactivated", [], "System"),
        ("27-11-2026 09:05", "Asha Sharma", "Deactivated", [], ""),
        ("14-11-2026 11:20", "Priya Nair", "Exported", ["64 rows, Excel"], ""),
        ("01-11-2026 09:30", "Priya Nair", "Created", [], "Import")]
hist_html = "".join(
    f'<li><div class="hist-head"><b>{a}</b>{f"<span>{w}</span>" if w else ""}{f"<em class=src>{src}</em>" if src else ""}<time>{t}</time></div>'
    + "".join(f'<div class="chg">{c}</div>' for c in ch) + "</li>" for t, w, a, ch, src in hist)
crud_view = f"""<div class="scrim"></div><aside class="drawer wide" role="dialog" aria-label="Cardiology"><header><h2>Cardiology</h2><button class="icon-btn" aria-label="Close">{ic("x")}</button></header>
<div class="body"><div class="tabs"><a href="#">Details</a><a href="#" class="on">History</a></div>
<ol class="hist" aria-label="History of Cardiology">{hist_html}</ol>
<button class="btn btn-quiet load-more">Load more</button>
<div class="hint">Sensitive fields show only that they changed. Views are recorded in the audit log, not here.</div></div>
<div class="record-foot">Created by Priya Nair on 01-11-2026 09:30 &middot; Last changed by Ravi Kumar on 06-12-2026 15:45</div>
<footer><button class="btn btn-secondary">Deactivate</button><button class="btn btn-primary">Edit</button></footer></aside>"""
export_menu = """<div class="popover export-menu" role="menu" aria-label="Export">
<div class="menu-item" role="menuitem">Current page as CSV</div><div class="menu-item" role="menuitem">Current page as Excel (.xlsx)</div>
<div class="menu-item" role="menuitem">All matching rows (64) as CSV</div><div class="menu-item" role="menuitem">All matching rows (64) as Excel (.xlsx)</div></div>"""
export_btn = f'<button class="btn btn-secondary">Export{ic("chev")}</button>'
crud_body_menu = crud_body.replace(export_btn, f'<span class="menu-anchor">{export_btn.replace("btn-secondary", "btn-secondary open")}{export_menu}</span>', 1)
export_progress = f"""<div class="scrim"></div><div class="confirm" role="dialog" aria-modal="true" aria-labelledby="exp-t"><h2 id="exp-t">Exporting</h2>
<p>500 of 1,234 rows</p><div class="progress" role="progressbar" aria-label="Export progress" aria-valuemin="0" aria-valuemax="1234" aria-valuenow="500"><i style="width:41%"></i></div>
<p class="hint">The file downloads when every row has arrived. Cancel downloads nothing.</p>
<div class="row"><button class="btn btn-secondary">Cancel</button></div></div>"""



# 16e-16f. Audit log on the CRUD template (WEB-037): filters, view drawer with before and after
aud2 = [("26-12-2026 14:20", "Asha Sharma", "Changed", "Setting", "Maximum counter discount<span class=sub>5% -> 10%</span>"),
        ("26-12-2026 11:02", "Asha Sharma", "Created", "User", "Rahul Verma<span class=sub>Billing officer</span>"),
        ("25-12-2026 17:45", "Neel Rao", "Changed", "Department", "Cardiology<span class=sub>Name, Head</span>"),
        ("25-12-2026 16:10", "Priya Nair", "Exported", "Patient", "Patients<span class=sub>1,234 rows, Excel</span>"),
        ("24-12-2026 18:10", "Asha Sharma", "Deactivated", "Facility", "City Care Nashik"),
        ("24-12-2026 09:30", "System", "Changed", "Patient", "UHID 100245<span class=sub>Mobile changed</span>")]
aud_filters = ('<div class="field compact"><label>From</label><input class="input" value="20-12-2026" aria-label="From"></div>'
               '<div class="field compact"><label>To</label><input class="input" value="26-12-2026" aria-label="To"></div>'
               '<div class="field compact"><label>Module</label><select class="input" aria-label="Module"><option>All modules</option></select></div>'
               '<div class="field compact"><label>User</label><select class="input" aria-label="User"><option>Anyone</option></select></div>'
               '<div class="field compact"><label>Action</label><select class="input" aria-label="Action"><option>All actions</option></select></div>'
               '<div class="field compact"><label>Record</label><input class="input" placeholder="Record id" aria-label="Record"></div>')
audit2_body = ('<div class="crumb"><a href="#">Administration</a> / Audit log</div>'
               '<div class="page-head"><div><h1>Audit log <span class="count-badge">128</span></h1><p>Who changed what, and when. Entries cannot be edited or deleted. Up to 92 days at a time.</p></div></div>'
               f"""<section class="card"><div class="toolbar filters">{aud_filters}<span class="spacer"></span><button class="btn btn-secondary">Export{ic("chev")}</button><button class="btn btn-quiet">Columns</button><button class="icon-btn" aria-label="Refresh">{ic("refresh")}</button></div>
{table(["When", "Who", "Action", "Record type", "Record"], aud2)}
<div class="pager"><span>1-50 of 128</span><span class="spacer"></span><button class="btn btn-quiet">Load more</button></div></section>""")
audit_view = f"""<div class="scrim"></div><aside class="drawer" role="dialog" aria-label="Audit entry"><header><h2>Changed Cardiology</h2><button class="icon-btn" aria-label="Close">{ic("x")}</button></header>
<div class="body"><dl class="acct-facts"><dt>When</dt><dd>25-12-2026 17:45</dd><dt>Who</dt><dd>Neel Rao</dd><dt>Source</dt><dd>Screen</dd><dt>Module</dt><dd>Organisation</dd><dt>Record</dt><dd>Department, Cardiology</dd></dl>
<h3 class="sec">Changes</h3><dl class="chg-list"><dt>Name</dt><dd>Cardiology unit <span aria-label="changed to">-&gt;</span> Cardiology</dd><dt>Head</dt><dd>Dr Neel Rao <span aria-label="changed to">-&gt;</span> Dr Asha Sharma</dd><dt>Contact mobile</dt><dd><i>Changed, values not shown</i></dd></dl>
<div class="hint">Sensitive fields show only that they changed.</div></div>
<footer><button class="btn btn-secondary">Close</button></footer></aside>"""


PAGES = {
    "01-app-shell": shell("Home", home_body, "Home", avatar=True, overlay=avatar_menu),
    "01b-preferences": shell("Preferences", home_body, "Home", overlay=preferences),
    "02-administration-panel": shell("Administration", home_body, "Home", gear=True, overlay=mega),
    "03-organisation": shell("Organisation", org_body),
    "03b-organisation-add-facility": shell("Add facility", org_body, overlay=fac_drawer),
    "04-users-and-roles": shell("Users and roles", users_body),
    "04b-invite-user": shell("Invite user", users_body, overlay=invite),
    "04c-user-account-actions": shell("User account", users_body, overlay=account),
    "04d-disable-user": shell("Disable user", users_body, overlay=disable),
    "05-settings": shell("Settings", settings_body),
    "06-masters-global-indicators": shell("Masters", masters_body),
    "07-table-states-and-toasts": shell("States", states_body),
    "08-workflows": shell("Workflows", workflows_body),
    "08b-workflow-editor": shell("Workflow editor", editor_body),
    "08c-workflow-publish": shell("Publish workflow", editor_body, overlay=publish_confirm),
    "08d-workflow-runs": shell("Workflow runs", runs_body),
    "08e-workflow-run-detail": shell("Workflow run", run_body),
    "08f-my-tasks": shell("My tasks", tasks_body),
    "08g-my-tasks-approve": shell("Approve task", tasks_body, overlay=task_drawer),
    "09-security-and-sign-in": shell("Security and sign-in", security_body),
    "09b-security-identity-providers": shell("Identity providers", idp_body),
    "09c-security-add-provider": shell("Provider test passed", idp_body, overlay=idp_drawer(idp_ok)),
    "09d-security-provider-test-failed": shell("Provider test failed", idp_body, overlay=idp_drawer(idp_fail)),
    "09e-security-delete-provider": shell("Delete provider", idp_body, overlay=idp_delete),
    "10-licences": shell("Licences", licences_body),
    "11-audit-log": shell("Audit log", audit_body),
    "12-patients": shell("Patients", patients_body, "Patients"),
    "12b-register-patient": shell("Register patient", patients_body, "Patients", overlay=reg_drawer),
    "12c-patient-details": shell("Patient details", detail_body, "Patients"),
    "12d-patient-import": shell("Import patients", patients_body, "Patients", overlay=import_drawer),
    "12e-patient-selector": shell("Select patient", home_body, "Home", overlay=selector),
    "12f-patient-banner": shell("Patient details", banner_body, "Patients", overlay=actions_menu),
    "12g-registration-print": shell("Patient registered", patients_body, "Patients", overlay=printed_panel),
    "12h-reprint-card": shell("Reprint card", banner_body, "Patients", overlay=reprint_dlg),
    "12i-patient-search-abha": shell("Patients", abha_body, "Patients"),
    "13-opd-token-console": shell("OPD queue", console_body, "OPD queue"),
    "13b-opd-create-visit": shell("Create OPD visit", console_body, "OPD queue", overlay=visit_drawer),
    "13c-opd-vitals": shell("Record vitals", console_body, "OPD queue", overlay=vitals_drawer),
    "14-billing-cashier-desk": shell("Cashier desk", desk_body, "Billing"),
    "14b-billing-collect": shell("Collect payment", desk_final, "Billing", overlay=collect_drawer),
    "14c-billing-services": shell("Billing services", services_body),
    "14d-billing-service-edit": shell("Edit service", services_body, overlay=svc_drawer),
    "14e-billing-tax-categories": shell("Tax categories", tax_body),
    "14f-billing-tax-version": shell("New tax category version", tax_body, overlay=tax_drawer),
    "14g-billing-tariff": shell("Tariff", tariff_body),
    "14h-billing-tariff-revise": shell("Bulk revise prices", tariff_body, overlay=tariff_drawer),
    "14i-billing-bill-search": shell("Bill search", search_body, "Billing"),
    "14j-billing-bill-detail": shell("Bill detail", search_body, "Billing", overlay=bill_detail),
    "14k-billing-reprint": shell("Reprint bill", search_body, "Billing", overlay=reprint),
    "14l-billing-refunds": shell("Credit notes and refunds", refund_body, "Billing", overlay=refund_drawer),
    "14m-billing-open-session": shell("Open cash session", open_body, "Billing"),
    "14n-billing-close-session": shell("Close cash session", desk_final, "Billing", overlay=close_drawer),
    "14o-billing-day-end": shell("Day-end summary", dayend_body, "Billing"),
    "14p-billing-gst-register": shell("GST outward register", gst_body, "Reports"),
    "14q-billing-request-cancel": shell("Request cancel", search_body, "Billing", overlay=cancel_req),
    "14r-billing-credit-note": shell("Request credit note", search_body, "Billing", overlay=credit_drawer),
    "14s-billing-request-refund": shell("Request refund", search_body, "Billing", overlay=refund_req),
    "14t-billing-pay-refund": shell("Pay refund", approved_body, "Billing", overlay=pay_drawer),
    "15-pharmacy-dispense-counter": shell("Dispense counter", dispense_body, "Pharmacy"),
    "15b-pharmacy-counter-sale": shell("Counter sale", sale_body, "Pharmacy"),
    "13d-opd-doctor-worklist": shell("My patients", worklist_body, "OPD queue"),
    "13e-opd-consultation": shell("Consultation", consult_body, "OPD queue"),
    "13f-opd-consultation-signed": shell("Consultation", signed_body, "OPD queue"),
    "13g-opd-withdraw-prescription": shell("Withdraw prescription", signed_body, "OPD queue", overlay=withdraw),
    "15c-pharmacy-medicines": shell("Medicines", meds_body, "Pharmacy"),
    "15d-pharmacy-medicine-edit": shell("Edit medicine", meds_body, "Pharmacy", overlay=med_drawer),
    "15e-pharmacy-stock": shell("Stock", stock_body, "Pharmacy"),
    "15f-pharmacy-batch-ledger": shell("Batch movements", stock_body, "Pharmacy", overlay=ledger_drawer),
    "15g-pharmacy-stock-adjustment": shell("Request stock adjustment", stock_body, "Pharmacy", overlay=adjust_drawer),
    "15h-pharmacy-opening-stock": shell("Opening stock", opening_body, "Pharmacy"),
    "15i-pharmacy-returns": shell("Returns", returns_body, "Pharmacy"),
    "15j-pharmacy-outlet": shell("Outlet", outlet_body, "Pharmacy"),
    "15k-pharmacy-h1-register": shell("Schedule H1 register", h1_body, "Pharmacy"),
    "15l-pharmacy-return-request": shell("Request return", return_req_body, "Pharmacy"),
    "16-crud-template": shell("Departments", crud_body),
    "16b-crud-history": shell("Cardiology history", crud_body, overlay=crud_view),
    "16c-export-menu": shell("Export", crud_body_menu),
    "16d-export-progress": shell("Exporting", crud_body, overlay=export_progress),
    "16e-audit-log": shell("Audit log", audit2_body),
    "16f-audit-entry": shell("Audit entry", audit2_body, overlay=audit_view),
}

if __name__ == "__main__":
    for name, html in PAGES.items():
        (HERE / f"{name}.html").write_text(html)
    print("\n".join(PAGES))

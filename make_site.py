"""Sales page + guide pages for the Charitable Deduction Tracker 2026. BASE = public address (one place)."""
import html, json, os

BASE = os.environ.get("BASE", "https://charitable.macappkit.com/")
BUY = "https://buy.polar.sh/polar_cl_MJFOkvccYfIeYwRVFOy2NAkbJlnjPQdCuufIR2kEMRq"
DOCS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "docs")
NAME = "Charitable Deduction Tracker 2026"

CSS = """:root{--sky:#e9f5fd;--sky0:#f6fbff;--sky2:#cfe8f8;--blue:#2f86c6;--blue2:#1c5f94;--navy:#17324d;--gold:#f6b93b;--gold2:#fde6b0;--cream:#fff8e8;--ink:#233547;--mute:#5a6e80;--line:#d3e4f1;--rose:#e9788a}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:var(--sky0);color:var(--ink);font:17px/1.7 ui-rounded,"SF Pro Rounded","Avenir Next","Trebuchet MS","Segoe UI",system-ui,sans-serif}
.w{max-width:1040px;margin:0 auto;padding:0 20px}main{overflow-wrap:anywhere}
a{color:var(--blue2)}
header.top{background:rgba(246,251,255,.92);backdrop-filter:blur(8px);position:sticky;top:0;z-index:20}
header.top .w{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:12px 20px}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--navy);font-weight:800;font-size:16px;line-height:1.2}
.brand svg{width:34px;height:34px;flex:none}
header.top a.buy{background:var(--gold);color:var(--navy);padding:9px 18px;border-radius:999px;font-weight:800;text-decoration:none;font-size:15px;white-space:nowrap}
h1{font-size:clamp(32px,6vw,54px);line-height:1.1;color:var(--navy);margin:.4em 0 .4em;font-weight:800;letter-spacing:-.02em}
h1 span{color:var(--blue)}
h2{font-size:clamp(25px,3.8vw,36px);line-height:1.15;color:var(--navy);margin:0 0 .5em;font-weight:800;letter-spacing:-.01em}
h3{font-size:19px;line-height:1.3;margin:0 0 .3em;color:var(--navy)}
.lead{font-size:clamp(18px,2.2vw,21px);color:#2d4256}
.eyebrow{display:inline-block;background:var(--gold2);color:#7a4e00;font-weight:800;font-size:13px;letter-spacing:.06em;padding:6px 14px;border-radius:999px;text-transform:uppercase}
.btn{display:inline-block;background:linear-gradient(180deg,#3b96d9,#2478b8);color:#fff;text-decoration:none;font-weight:800;padding:16px 30px;border-radius:20px;box-shadow:0 8px 22px rgba(47,134,198,.35);font-size:17px;line-height:1.2;transition:transform .12s}
.btn:hover,.btn:focus-visible{transform:translateY(-2px);background:linear-gradient(180deg,#2f86c6,#1c5f94)}
.small{font-size:.9rem;color:var(--mute)}
img{max-width:100%;height:auto;display:block}
.shot{background:#fff;border-radius:24px;padding:10px;box-shadow:0 14px 40px rgba(28,95,148,.16);border:1px solid var(--line)}
.shot img{border-radius:16px;width:100%}
.hero{background:linear-gradient(180deg,var(--sky) 0%,var(--sky0) 100%);position:relative;overflow:hidden}
.hero .w{display:grid;gap:30px;padding-top:36px;padding-bottom:50px;position:relative}
.hero .ill{max-width:420px;width:100%;margin:0 auto}
.blob{position:absolute;border-radius:50%;background:var(--gold2);opacity:.6;z-index:0}
.hero .w>*{position:relative;z-index:1}
.new{background:linear-gradient(135deg,var(--cream),#fff1cd);border:2px solid var(--gold);border-radius:28px;padding:22px 24px;margin:26px 0 0;display:grid;grid-template-columns:auto 1fr;gap:16px;align-items:start;box-shadow:0 10px 28px rgba(246,185,59,.25)}
.new .bd{background:var(--gold);color:var(--navy);font-weight:800;border-radius:16px;padding:8px 12px;font-size:13px;line-height:1.2;text-align:center;text-transform:uppercase;letter-spacing:.05em}
.new p{margin:0}.new b{color:var(--navy)}
section.s{padding:58px 0 4px}
.steps{list-style:none;margin:28px 0 0;padding:0;position:relative;display:grid;gap:0}
.steps li{position:relative;padding:0 0 28px 70px}
.steps li:before{content:"";position:absolute;left:23px;top:48px;bottom:0;width:4px;border-radius:2px;background:repeating-linear-gradient(180deg,var(--sky2) 0 8px,transparent 8px 14px)}
.steps li:last-child:before{display:none}
.steps .n{position:absolute;left:0;top:0;width:50px;height:50px;border-radius:50%;background:var(--blue);color:#fff;font-weight:800;font-size:22px;display:grid;place-items:center;box-shadow:0 0 0 6px var(--sky)}
.steps li:nth-child(3) .n{background:var(--gold);color:var(--navy)}
.steps h3{margin-top:4px}.steps p{margin:0;color:#3b5064}
.grid{display:grid;gap:18px}
.card{background:#fff;border:1px solid var(--line);border-radius:24px;padding:22px;box-shadow:0 6px 20px rgba(28,95,148,.08)}
.card .ic{width:54px;height:54px;border-radius:18px;background:var(--sky);display:grid;place-items:center;margin-bottom:12px}
.card .ic svg{width:32px;height:32px}
.card p{margin:0;font-size:16px;color:#3b5064}
.card.warm{background:var(--cream);border-color:#f3d899}
.chk{list-style:none;margin:.4em 0 0;padding:0}.chk li{position:relative;padding:5px 0 5px 34px}
.chk li:before{content:"";position:absolute;left:0;top:9px;width:22px;height:22px;border-radius:50%;background:var(--sky2)}
.chk li:after{content:"";position:absolute;left:7px;top:15px;width:8px;height:4px;border-left:3px solid var(--blue2);border-bottom:3px solid var(--blue2);transform:rotate(-45deg)}
.chk.x li:before{background:#fbe0e4}.chk.x li:after{border:0;left:6px;top:11px;width:10px;height:10px;background:linear-gradient(45deg,transparent 42%,var(--rose) 42% 58%,transparent 58%),linear-gradient(-45deg,transparent 42%,var(--rose) 42% 58%,transparent 58%);transform:none}
table{border-collapse:separate;border-spacing:0;width:100%;background:#fff;font-size:.95rem;margin:.6em 0}
th,td{padding:11px 14px;text-align:left;vertical-align:top;border-bottom:1px solid var(--line)}
th{background:var(--blue2);color:#fff;font-size:13px;letter-spacing:.04em;text-transform:uppercase}
tr:last-child td{border-bottom:0}td:first-child{font-weight:700;color:var(--navy)}
.tw{overflow-x:auto;border-radius:20px;border:1px solid var(--line);box-shadow:0 6px 20px rgba(28,95,148,.08)}.tw table{margin:0;min-width:520px}
.buybox{text-align:center;background:linear-gradient(180deg,#fff,var(--sky));border:2px solid var(--sky2);border-radius:32px;padding:34px 22px;margin:1em 0;box-shadow:0 14px 40px rgba(28,95,148,.14)}
.price{font-size:clamp(54px,11vw,84px);font-weight:800;color:var(--blue2);margin:0;line-height:1;letter-spacing:-.03em}
.price sup{font-size:.4em;vertical-align:top;position:relative;top:.2em;margin-right:2px}
details{background:#fff;border:1px solid var(--line);border-radius:18px;padding:0 20px;margin:0 0 12px}
summary{cursor:pointer;font-weight:800;color:var(--navy);padding:16px 30px 16px 0;list-style:none;position:relative}
summary::-webkit-details-marker{display:none}
summary:after{content:"";position:absolute;right:2px;top:50%;width:10px;height:10px;border-right:3px solid var(--blue);border-bottom:3px solid var(--blue);transform:translateY(-70%) rotate(45deg);transition:transform .15s}
details[open] summary:after{transform:translateY(-30%) rotate(-135deg)}
details p{margin:0 0 16px;color:#3b5064}
footer{margin-top:64px;background:var(--sky);padding:26px 0 40px;font-size:.9rem;color:var(--mute);border-radius:40px 40px 0 0}
.article{max-width:760px;margin:0 auto;padding:34px 20px 0}.article h1{font-size:clamp(29px,5vw,42px)}
.article h2{margin-top:1.8em}.article .shot{margin:22px 0}
.back{font-weight:700;text-decoration:none;font-size:14px}
.glist{list-style:none;margin:.4em 0 0;padding:0}.glist li{margin:0 0 10px}
.glist a{display:block;background:#fff;border:1px solid var(--line);border-radius:18px;padding:14px 18px;text-decoration:none;font-weight:700;color:var(--blue2)}
.glist a:hover{background:var(--sky)}
@media(min-width:720px){.grid.two{grid-template-columns:1fr 1fr}.grid.three{grid-template-columns:repeat(3,minmax(0,1fr))}.steps{grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}.steps li{padding:70px 0 0}.steps li:before{left:60px;right:-20px;top:23px;bottom:auto;width:auto;height:4px;background:repeating-linear-gradient(90deg,var(--sky2) 0 8px,transparent 8px 14px)}.steps li:nth-child(3):before{display:none}}
@media(min-width:900px){.hero .w{grid-template-columns:1.15fr .85fr;align-items:center}}
"""

GUIDES = [
    ("itsdeductible-alternative.html", "ItsDeductible alternative: a one-time charitable gift spreadsheet"),
    ("non-itemizer-charitable-deduction-2026.html", "The 2026 charitable deduction for people who don't itemize"),
    ("charitable-receipt-rules.html", "Charitable receipt rules: $250 letters, Form 8283 and appraisals"),
]


LOGO = '<svg viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="20" fill="#e9f5fd"/><path d="M20 30c-7-5-10-8.500-10-12a5.500 5.500 0 0 1 10-3 5.500 5.500 0 0 1 10 3c0 3.500-3 7-10 12z" fill="#f6b93b"/><path d="M8 27c4 1 7 3 12 3" stroke="#2f86c6" stroke-width="3" stroke-linecap="round" fill="none"/></svg>'


def tw(body):
    import re
    return re.sub(r"(<table>.*?</table>)", r'<div class="tw">\1</div>', body, flags=re.S)


def shell(slug, title, desc, body, ld="", article=True):
    url = BASE + slug
    nav = "".join(f'<li><a href="{s}">{html.escape(t)}</a></li>' for s, t in GUIDES if s != slug)
    guides = f'<h2>Guides</h2><ul class="glist">{nav}</ul>'
    inner = f'<main class="article"><a class="back" href="./">&larr; {NAME}</a>{tw(body)}{guides}</main>' if article else f"<main>{body}<div class=\"w\"><section class=\"s\"><h2>Guides</h2><ul class=\"glist\">{nav}</ul></section></div></main>"
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}"><link rel="icon" href="favicon.ico" sizes="any"><link rel="stylesheet" href="style.css">
<meta property="og:type" content="website"><meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}img/og.jpg"><meta name="twitter:card" content="summary_large_image">
{ld}</head><body>
<header class="top"><div class="w"><a class="brand" href="./">{LOGO}<span>{NAME}</span></a><a class="buy" href="{BUY}">Buy $9</a></div></header>
{inner}
<footer><div class="w"><p>More spreadsheet templates: <a href="https://sheets.macappkit.com/">project, rental property, wedding and trip planners</a>.</p><p>{NAME} &middot; <a href="privacy.html">Privacy</a> &middot; Not tax advice. Payments are handled by Polar as merchant of record. Made with AI help (Claude).</p></div></footer>
<script>if(new URLSearchParams(location.search).get("thanks")){{var b=document.createElement("div");b.setAttribute("role","status");b.style.cssText="position:sticky;top:0;z-index:30;background:#2f6b3a;color:#fff;padding:14px 18px;font:600 16px/1.4 system-ui,sans-serif;text-align:center";b.textContent="Thank you! Your download link is in the Polar receipt email (check spam too). Open READ-ME-FIRST.pdf first.";document.body.prepend(b)}}</script>
</body></html>
"""


def faq_ld(faq):
    items = ",".join('{"@type":"Question","name":%s,"acceptedAnswer":{"@type":"Answer","text":%s}}' % (json.dumps(q), json.dumps(a)) for q, a in faq)
    return f'<script type="application/ld+json">{{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{items}]}}</script>'


def faq_html(faq):
    return "<h2>Questions</h2>" + "".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in faq)


CTA = f"""<div class="buybox"><p class="price"><sup>$</sup>9</p><p style="margin:.6em 0 1em">One-time &middot; Excel .xlsx &middot; Blank + Sample workbook + READ-ME PDF</p>
<p><a class="btn" href="{BUY}">Buy now &ndash; $9</a></p><p class="small">Digital download. Polar emails your link right after purchase. Refunds within 14 days &ndash; reply to the receipt.</p></div>"""

HOME_FAQ = [
    ("Who is it for?", "People who file a US federal return and give to charity – whether you take the standard deduction or itemize."),
    ("What changed in 2026?", "From tax year 2026, people who take the standard deduction can deduct up to $1,000 ($2,000 married filing jointly) of cash gifts to qualifying charities (IRS IR-2026-135). Itemizers can deduct only the part of their gifts above 0.5% of AGI."),
    ("Does it work in Google Sheets or Numbers?", "It was built and tested in desktop Microsoft Excel (Windows and Mac). It only uses common functions, but it has not been tested in Google Sheets or Numbers."),
    ("Does it value my used items?", "No. You enter the fair market value (what a buyer would pay today, e.g. thrift-store prices for similar items) and note how you valued it. IRS Publication 561 explains valuation."),
    ("Does it file anything or connect to tax software?", "No. It gives you totals and a checklist. You copy the numbers into your tax software or give them to your preparer."),
    ("Is this tax advice?", "No. It is a record-keeping workbook with estimates. It does not apply every limit (for example the 60%/30%/20% AGI limits)."),
]


def _ic(p):
    return f'<span class="ic"><svg viewBox="0 0 32 32" fill="none" stroke="#1c5f94" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{p}"/></svg></span>'


ILL = """<svg class="ill" viewBox="0 0 420 380" role="img" aria-label="Illustration: a hand holding a heart above a receipt with a checkmark">
<ellipse cx="210" cy="330" rx="170" ry="26" fill="#cfe8f8"/>
<g transform="rotate(-6 150 200)"><rect x="70" y="80" width="160" height="230" rx="18" fill="#fff" stroke="#2f86c6" stroke-width="5"/>
<path d="M70 296l16 14 16-14 16 14 16-14 16 14 16-14 16 14 16-14 16 14V300H70z" fill="#e9f5fd"/>
<rect x="94" y="110" width="80" height="12" rx="6" fill="#cfe8f8"/><rect x="94" y="140" width="112" height="10" rx="5" fill="#e3f0f9"/><rect x="94" y="164" width="96" height="10" rx="5" fill="#e3f0f9"/><rect x="94" y="188" width="104" height="10" rx="5" fill="#e3f0f9"/>
<circle cx="190" cy="248" r="26" fill="#f6b93b"/><path d="M177 248l9 9 17-19" stroke="#17324d" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none"/></g>
<path d="M300 100c-26-20-52-42-52-70a28 28 0 0 1 52-14 28 28 0 0 1 52 14c0 28-26 50-52 70z" transform="translate(0 44)" fill="#e9788a"/>
<path d="M232 270c0-22 12-34 28-42l36-16c14-6 28 6 22 20l-12 26c-4 10-10 20-10 32v28h-64z" fill="#fde6b0" stroke="#17324d" stroke-width="5" stroke-linejoin="round"/>
<path d="M262 226c4-14 14-24 26-26" stroke="#17324d" stroke-width="5" stroke-linecap="round" fill="none"/>
<circle cx="360" cy="70" r="9" fill="#f6b93b"/><circle cx="52" cy="60" r="7" fill="#2f86c6" opacity=".5"/><circle cx="390" cy="200" r="6" fill="#f6b93b" opacity=".7"/></svg>"""


def home():
    cards = [
        ("M6 24V10l10-6 10 6v14M4 24h24M11 24v-8h10v8", "Two paths, side by side", "Path A: the new standard-deduction amount (cash gifts to qualifying charities, capped at $1,000/$2,000). Path B: the itemized total after the 0.5%-of-AGI floor. Pick your filing status once."),
        ("M16 28s-10-6-10-14a6 6 0 0 1 10-4 6 6 0 0 1 10 4c0 8-10 14-10 14z", "Knows which gifts count", "Gifts to donor-advised funds and supporting organizations do not count for the non-itemizer deduction; gifts to individuals never count. Set the charity type once and every gift follows."),
        ("M9 4h14v24l-3-2-4 2-4-2-3 2zM13 11h6M13 16h6M13 21h3", "Paperwork checklist", "Flags gifts of $250+ without a written acknowledgment, items over $500 (Form 8283), items over $5,000 (qualified appraisal) and cash gifts with no record."),
        ("M5 12h22v14H5zM11 12V8h10v4M5 18h22", "Items and volunteer miles", "Clothes, furniture, electronics with condition and how you valued them. Volunteer driving at the IRS charity rate (14¢ a mile) plus out-of-pocket costs; reimbursed costs are excluded."),
    ]
    ch = "".join(f'<div class="card">{_ic(p)}<h3>{t}</h3><p>{d}</p></div>' for p, t, d in cards)
    body = f"""<section class="hero"><span class="blob" style="width:300px;height:300px;right:-90px;top:-100px"></span><span class="blob" style="width:120px;height:120px;left:-40px;bottom:40px;background:#cfe8f8"></span><div class="w"><div>
<span class="eyebrow">Excel spreadsheet &middot; US tax year 2026 &middot; digital download</span>
<h1>Track every charitable gift for your 2026 taxes &ndash; <span>and see what you can deduct</span></h1>
<p class="lead">One Excel workbook for cash gifts, donated items and volunteer miles. It shows <b>both</b> deduction paths side by side and tells you what paperwork is missing before you file.</p>
<p style="margin:24px 0 8px"><a class="btn" href="{BUY}">Buy now &ndash; $9 one-time</a></p>
<p class="small">No subscription, no account, your data stays in your file.</p></div>{ILL}</div></section>
<div class="w"><div class="new"><span class="bd">New for<br>2026</span><p><b>If you take the standard deduction you can still deduct up to $1,000 of cash gifts to qualifying charities ($2,000 married filing jointly).</b> The IRS asks you to keep records of these gifts (IR-2026-135, 10 Nov 2026).</p></div>

<section class="s"><h2>How it works</h2>
<ol class="steps"><li><span class="n">1</span><h3>Log a gift</h3><p>Add each charity once, then type cash gifts, donated items and volunteer miles as they happen.</p></li>
<li><span class="n">2</span><h3>See both deduction paths</h3><p>The Summary shows the standard-deduction amount and the itemized total after the 0.5% floor, side by side.</p></li>
<li><span class="n">3</span><h3>Know what paperwork is missing</h3><p>A Check column on every row says what to get before you file, such as a letter from the charity.</p></li></ol>
<div class="shot" style="margin-top:34px"><img src="img/01-summary.jpg" width="1400" height="904" alt="Summary tab: totals, standard-deduction amount, itemized total after the 0.5% floor and a giving-by-month chart"></div></section>

<section class="s"><h2>What it does</h2><div class="grid two">{ch}</div></section>

<section class="s"><h2>See the real file</h2>
<div class="grid">
<div class="shot"><img loading="lazy" src="img/02-cash-gifts.jpg" width="1600" height="380" alt="Cash Gifts tab with a Check column that explains what is missing"></div>
<div class="shot"><img loading="lazy" src="img/03-item-donations.jpg" width="1600" height="259" alt="Item Donations tab"></div>
</div></section>

<section class="s"><h2>What is in the download</h2><div class="grid two">
<div class="card"><ul class="chk"><li>Blank workbook (.xlsx) &ndash; 7 tabs: Start Here, Summary, Settings, Charities, Cash Gifts, Item Donations, Volunteer</li>
<li>Sample workbook with made-up gifts so you can see every tab filled in</li><li>READ-ME-FIRST.pdf (1 page)</li>
<li>Room for 200 charities, 600 cash gifts, 400 item rows and 400 volunteer rows</li></ul></div>
<div class="card warm"><h3>What it does not do</h3><ul class="chk x"><li>No bank import and no item valuation database &ndash; you type the value.</li><li>Does not apply the 60%/30%/20% AGI limits or the cap on itemized deductions for the top bracket.</li><li>Not tax software and not tax advice.</li></ul></div></div></section>

<section class="s" id="buy"><h2>Get it</h2>{CTA}</section>
<section class="s"><h2>Questions</h2>{"".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in HOME_FAQ)}</section></div>"""
    ld = ('<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "Product", "name": NAME,
          "description": "Excel workbook to track charitable gifts for the 2026 US tax year: cash, items, volunteer miles, non-itemizer and itemized deduction estimates.",
          "image": BASE + "img/og.jpg", "url": BASE, "offers": {"@type": "Offer", "price": "9.00", "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": BASE}}) + "</script>" + faq_ld(HOME_FAQ))
    return shell("", f"{NAME} – Excel Spreadsheet for Charitable Gifts (Non-Itemizer + Schedule A)",
                 "Excel spreadsheet to track 2026 charitable gifts: cash, items, volunteer miles. Shows the new $1,000/$2,000 non-itemizer deduction and the itemized total after the 0.5% AGI floor. $9 one-time.", body, ld, article=False)


def guide_alt():
    faq = [("Did Intuit discontinue ItsDeductible?", "Users on the TurboTax community forum reported that ItsDeductible ended in October 2025. We have not found an official Intuit replacement."),
           ("Can I import this into TurboTax?", "There is no direct import. The Summary gives totals by type and the Charities tab totals per charity, which you type into your tax software."),
           ("Does it include item values like ItsDeductible did?", "No. You enter what a buyer would pay today and note how you valued it. IRS Publication 561 explains how.")]
    body = f"""<h1>An ItsDeductible alternative you pay for once</h1>
<p class="lead">Users on the TurboTax community forum reported that Intuit's ItsDeductible donation tracker ended in October 2025, in the middle of the tax year. If you used it to log gifts through the year, you need another place to keep those records – and 2026 is a year when that matters more than usual.</p>
<h2>Why 2026 is different</h2><p>From tax year 2026, people who take the standard deduction can deduct up to <b>$1,000</b> of cash gifts to qualifying charities (<b>$2,000</b> married filing jointly). Itemizers keep their deduction, but only the part above <b>0.5% of AGI</b> counts. Either way you need dated records.</p>
<h2>What you need from a replacement</h2>
<table><tr><th>Need</th><th>Charitable Deduction Tracker 2026</th></tr>
<tr><td>Log cash gifts with the record you kept</td><td>Yes – method, record type and written-acknowledgment status</td></tr>
<tr><td>Log donated items</td><td>Yes – category, condition, quantity, fair market value, how you valued it</td></tr>
<tr><td>Volunteer miles</td><td>Yes – 14¢ a mile plus parking, tolls and other costs</td></tr>
<tr><td>Per-charity totals for year-end letters</td><td>Yes – and a count of $250+ gifts still missing a letter</td></tr>
<tr><td>Item value lookup</td><td>No – you type the value</td></tr>
<tr><td>Price</td><td>$9 once, no account</td></tr></table>
<h2>Moving your old records</h2><ol><li>Export or copy last year's list from wherever you kept it.</li><li>Add each charity once on the Charities tab.</li><li>Paste dates, amounts and descriptions into Cash Gifts or Item Donations and pick from the lists.</li><li>Check the Summary and fix anything the Check column flags.</li></ol>
{CTA}{faq_html(faq)}"""
    return shell(GUIDES[0][0], "ItsDeductible Alternative 2026 – One-Time Excel Donation Tracker ($9)",
                 "ItsDeductible ended in 2025. A one-time Excel alternative to track cash gifts, donated items and volunteer miles for 2026, with the new non-itemizer deduction built in.", body, faq_ld(faq))


def guide_nonitem():
    faq = [("How much can I deduct without itemizing in 2026?", "Up to $1,000 of qualifying cash gifts, or $2,000 if married filing jointly, according to the IRS (IR-2026-135)."),
           ("Do donated clothes count?", "No. The IRS says only qualifying cash contributions count; noncash gifts do not."),
           ("Does a gift to my donor-advised fund count?", "No. The IRS says cash given to supporting organizations or to establish or maintain a donor-advised fund does not qualify."),
           ("Can I take this and also itemize?", "No. It is only for people who do not itemize.")]
    body = f"""<h1>The 2026 charitable deduction for people who don't itemize</h1>
<p class="lead">Starting with tax year 2026, you can deduct some charitable giving even if you take the standard deduction. Here is what the IRS says, in plain words.</p>
<table><tr><th>Rule</th><th>What the IRS says (IR-2026-135, Topic 506)</th></tr>
<tr><td>Who</td><td>Only taxpayers who do <b>not</b> itemize.</td></tr>
<tr><td>How much</td><td>Up to <b>$1,000</b> of qualifying cash contributions; <b>$2,000</b> for married filing jointly.</td></tr>
<tr><td>What counts</td><td>Cash gifts (money, check, card, bank transfer…) to qualified charitable organizations.</td></tr>
<tr><td>What does not</td><td>Noncash gifts (clothes, furniture); cash to donor-advised funds or supporting organizations; gifts to individuals.</td></tr>
<tr><td>Records</td><td>Receipts, canceled checks, bank records or a letter from the charity with its name, the date and the amount. More documentation may apply for larger gifts.</td></tr></table>
<h2>Itemizers: the new 0.5% floor</h2><p>If you itemize, from 2026 only the part of your charitable gifts above 0.5% of your AGI is deductible. With an AGI of $84,000 that is the first $420.</p>
<h2>How the tracker handles it</h2><ul><li>You set each charity's type once; cash gifts to public charities and churches are marked as counting, donor-advised funds and supporting organizations are not.</li><li>The Summary shows Path A (capped at $1,000/$2,000) and Path B (itemized, after the floor) side by side.</li><li>Gifts dated outside 2026 are listed but not counted.</li></ul>
<div class="shot"><img loading="lazy" src="img/01-summary.jpg" width="1400" height="904" alt="Summary tab with Path A and Path B"></div>
{CTA}{faq_html(faq)}"""
    return shell(GUIDES[1][0], "2026 Charitable Deduction for Non-Itemizers ($1,000 / $2,000) – Rules + Tracker",
                 "From 2026 you can deduct up to $1,000 ($2,000 joint) of cash gifts without itemizing. What counts, what doesn't (DAFs, items), records to keep, and a $9 Excel tracker.", body, faq_ld(faq))


def guide_receipts():
    faq = [("When do I need a letter from the charity?", "For any single contribution of $250 or more, cash or property, you need a contemporaneous written acknowledgment (IRS Topic 506)."),
           ("When do I need Form 8283?", "When your deduction for noncash contributions is more than $500. Over $5,000 per item or group of similar items needs a qualified appraisal and Section B."),
           ("Is a bank statement enough for small cash gifts?", "For cash gifts under $250, a bank record or a written communication from the charity showing its name, the date and the amount is required.")]
    body = f"""<h1>Charitable receipt rules: what to keep for each gift</h1>
<p class="lead">The IRS documentation rules depend on the size and type of the gift. This table summarises IRS Topic no. 506.</p>
<table><tr><th>Gift</th><th>What to keep</th></tr>
<tr><td>Any cash gift</td><td>A bank record, or a written communication from the charity with its name, the date and the amount.</td></tr>
<tr><td>$250 or more (cash or property), one contribution</td><td>A contemporaneous written acknowledgment from the charity: the amount (or a description of the property) and whether you got goods or services back, with a good-faith estimate of their value.</td></tr>
<tr><td>Got something back (dinner, ticket)</td><td>You can deduct only the amount above the value of what you received.</td></tr>
<tr><td>Noncash deduction over $500</td><td>Form 8283, Section A.</td></tr>
<tr><td>Over $5,000 per item or group of similar items</td><td>A qualified appraisal and Form 8283, Section B.</td></tr>
<tr><td>Vehicles, inventory, securities</td><td>Special rules – see IRS Publication 526.</td></tr></table>
<h2>Let the spreadsheet check it for you</h2><p>Every row in the Charitable Deduction Tracker has a Check column. It reads the amount, the record you kept and whether you have the charity's letter, and tells you what is missing – for example "$250 or more: get a written acknowledgment from the charity before you file". The Summary counts what is still open.</p>
<div class="shot"><img loading="lazy" src="img/02-cash-gifts.jpg" width="1600" height="380" alt="Cash Gifts tab with Check column messages"></div>
{CTA}{faq_html(faq)}"""
    return shell(GUIDES[2][0], "Charitable Donation Receipt Rules 2026 – $250 Letters, Form 8283, Appraisals",
                 "What to keep for each charitable gift: bank records, $250+ written acknowledgments, Form 8283 over $500, appraisals over $5,000. Plain-English table from IRS Topic 506.", body, faq_ld(faq))


def clean_urls():
    """Cloudflare serves /name for name.html and 307-redirects the .html form,
    so links, canonical, og:url and the sitemap all use the clean address."""
    import re
    for f in os.listdir(DOCS):
        if f.endswith((".html", ".xml")):
            p = os.path.join(DOCS, f)
            s = open(p).read()
            t = re.sub(r"(%s[a-z0-9-]+)\.html\b" % re.escape(BASE), r"\1", s)
            t = re.sub(r'(href="[a-z0-9-]+)\.html(?=[#"?])', r"\1", t)
            if t != s:
                open(p, "w").write(t)


def main():
    os.makedirs(DOCS, exist_ok=True)
    open(os.path.join(DOCS, "style.css"), "w").write(CSS)
    open(os.path.join(DOCS, "index.html"), "w").write(home())
    for slug, fn in [(GUIDES[0][0], guide_alt), (GUIDES[1][0], guide_nonitem), (GUIDES[2][0], guide_receipts)]:
        open(os.path.join(DOCS, slug), "w").write(fn())
    open(os.path.join(DOCS, "privacy.html"), "w").write(shell("privacy.html", f"Privacy – {NAME}", "Privacy policy.",
        "<h1>Privacy</h1><p>This site has no analytics, no cookies and no forms. Payments are processed by Polar (polar.sh) as merchant of record; Polar receives the details you enter at checkout and emails your download link. The spreadsheet runs on your computer and sends nothing anywhere.</p>"))
    open(os.path.join(DOCS, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
    urls = ["", "privacy.html"] + [s for s, _ in GUIDES]
    open(os.path.join(DOCS, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        + "".join(f"<url><loc>{BASE}{u}</loc></url>" for u in urls) + "</urlset>\n")
    clean_urls()
    print("site ok")


if __name__ == "__main__":
    main()

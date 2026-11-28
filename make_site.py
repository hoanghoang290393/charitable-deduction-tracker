"""Sales page + guide pages for the Charitable Deduction Tracker 2026. BASE = public address (one place)."""
import html, json, os

BASE = os.environ.get("BASE", "https://hoanghoang290393.github.io/charitable-deduction-tracker/")
BUY = "https://buy.polar.sh/polar_cl_MJFOkvccYfIeYwRVFOy2NAkbJlnjPQdCuufIR2kEMRq"
DOCS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "docs")
NAME = "Charitable Deduction Tracker 2026"

CSS = """:root{--plum:#4E2843;--plum2:#6B3A5B;--soft:#F3E9EF;--paper:#FFFDF8;--ink:#2B2233;--line:#D9C8D2;--gold:#B5651D}
*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font:17px/1.65 -apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
.w{max-width:940px;margin:0 auto;padding:0 18px}main{overflow-wrap:anywhere}
header.top{background:var(--plum);color:#fff}header.top .w{display:flex;justify-content:space-between;align-items:center;padding:12px 18px}
header.top a{color:#fff;text-decoration:none;font-weight:700}header.top a.buy{background:#E3B26B;color:var(--plum);padding:6px 14px;border-radius:999px}
h1{font-size:2.1rem;line-height:1.15;color:var(--plum);margin:.6em 0 .3em}h2{font-size:1.45rem;color:var(--plum2);margin:2em 0 .6em}h3{font-size:1.05rem;margin:1.2em 0 .3em}
.lead{font-size:1.15rem}.btn{display:inline-block;background:var(--plum2);color:#fff;text-decoration:none;font-weight:700;padding:14px 26px;border-radius:999px}
.btn:hover,.btn:focus{background:var(--plum)}.small{font-size:.9rem;color:#6A5A66}
img{max-width:100%;height:auto;display:block;border:1px solid var(--line);border-radius:8px;background:#fff}
.grid{display:grid;gap:16px}.card{background:#fff;border:1px solid var(--line);border-radius:10px;padding:4px 16px 12px}
.new{background:var(--soft);border-left:6px solid var(--plum2);padding:10px 16px;border-radius:6px}
table{border-collapse:collapse;width:100%;background:#fff;font-size:.95rem;margin:.6em 0}th,td{border:1px solid var(--line);padding:7px 10px;text-align:left;vertical-align:top}th{background:var(--plum2);color:#fff}
.buybox{text-align:center;background:#fff;border:2px solid var(--plum2);border-radius:12px;padding:20px;margin:1em 0}.price{font-size:3rem;font-weight:800;color:var(--plum);margin:0}
details{border-bottom:1px solid var(--line);padding:.6em 0}summary{cursor:pointer;font-weight:700}
footer{margin-top:3em;background:var(--soft);padding:18px 0 30px;font-size:.9rem}a{color:var(--plum2)}
@media(min-width:720px){h1{font-size:2.7rem}.grid.two{grid-template-columns:1fr 1fr}}
"""

GUIDES = [
    ("itsdeductible-alternative.html", "ItsDeductible alternative: a one-time charitable gift spreadsheet"),
    ("non-itemizer-charitable-deduction-2026.html", "The 2026 charitable deduction for people who don't itemize"),
    ("charitable-receipt-rules.html", "Charitable receipt rules: $250 letters, Form 8283 and appraisals"),
]


def shell(slug, title, desc, body, ld=""):
    url = BASE + slug
    nav = "".join(f'<li><a href="{s}">{html.escape(t)}</a></li>' for s, t in GUIDES if s != slug)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}"><link rel="stylesheet" href="style.css">
<meta property="og:type" content="website"><meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}img/og.jpg"><meta name="twitter:card" content="summary_large_image">
{ld}</head><body>
<header class="top"><div class="w"><a href="./">{NAME}</a><a class="buy" href="{BUY}">Buy $9</a></div></header>
<main class="w">{body}
<h2>Guides</h2><ul>{nav}</ul></main>
<footer><div class="w"><p>{NAME} · <a href="privacy.html">Privacy</a> · Not tax advice. Payments are handled by Polar as merchant of record.</p></div></footer>
<script>if(new URLSearchParams(location.search).get("thanks")){{var b=document.createElement("div");b.setAttribute("role","status");b.style.cssText="position:sticky;top:0;z-index:9;background:#2f6b3a;color:#fff;padding:14px 18px;font:600 16px/1.4 system-ui,sans-serif;text-align:center";b.textContent="Thank you! Your download link is in the Polar receipt email (check spam too). Open READ-ME-FIRST.pdf first.";document.body.prepend(b)}}</script>
</body></html>
"""


def faq_ld(faq):
    items = ",".join('{"@type":"Question","name":%s,"acceptedAnswer":{"@type":"Answer","text":%s}}' % (json.dumps(q), json.dumps(a)) for q, a in faq)
    return f'<script type="application/ld+json">{{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{items}]}}</script>'


def faq_html(faq):
    return "<h2>Questions</h2>" + "".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in faq)


CTA = f"""<div class="buybox"><p class="price">$9</p><p>One-time · Excel .xlsx · Blank + Sample workbook + READ-ME PDF</p>
<p><a class="btn" href="{BUY}">Buy now – $9</a></p><p class="small">Digital download. Polar emails your link right after purchase. Refunds within 14 days – reply to the receipt.</p></div>"""

HOME_FAQ = [
    ("Who is it for?", "People who file a US federal return and give to charity – whether you take the standard deduction or itemize."),
    ("What changed in 2026?", "From tax year 2026, people who take the standard deduction can deduct up to $1,000 ($2,000 married filing jointly) of cash gifts to qualifying charities (IRS IR-2026-135). Itemizers can deduct only the part of their gifts above 0.5% of AGI."),
    ("Does it work in Google Sheets or Numbers?", "It was built and tested in desktop Microsoft Excel (Windows and Mac). It only uses common functions, but it has not been tested in Google Sheets or Numbers."),
    ("Does it value my used items?", "No. You enter the fair market value (what a buyer would pay today, e.g. thrift-store prices for similar items) and note how you valued it. IRS Publication 561 explains valuation."),
    ("Does it file anything or connect to tax software?", "No. It gives you totals and a checklist. You copy the numbers into your tax software or give them to your preparer."),
    ("Is this tax advice?", "No. It is a record-keeping workbook with estimates. It does not apply every limit (for example the 60%/30%/20% AGI limits)."),
]


def home():
    body = f"""<section><p class="small" style="margin-top:1.4em">EXCEL SPREADSHEET · US TAX YEAR 2026 · DIGITAL DOWNLOAD</p>
<h1>Track every charitable gift for your 2026 taxes – and see what you can deduct</h1>
<p class="lead">One Excel workbook for cash gifts, donated items and volunteer miles. It shows <b>both</b> deduction paths side by side and tells you what paperwork is missing before you file.</p>
<div class="new"><b>New for 2026:</b> if you take the standard deduction you can still deduct up to <b>$1,000</b> of cash gifts to qualifying charities (<b>$2,000</b> married filing jointly). The IRS asks you to keep records of these gifts (IR-2026-135, 10 Nov 2026).</div>
<p style="margin-top:1em"><a class="btn" href="{BUY}">Buy now – $9 one-time</a></p>
<p class="small">No subscription, no account, your data stays in your file.</p>
<img src="img/01-summary.jpg" width="1400" height="904" alt="Summary tab: totals, standard-deduction amount, itemized total after the 0.5% floor and a giving-by-month chart"></section>
<h2>What it does</h2>
<div class="grid two">
<div class="card"><h3>Two paths, side by side</h3><p>Path A: the new standard-deduction amount (cash gifts to qualifying charities, capped at $1,000/$2,000). Path B: the itemized total after the 0.5%-of-AGI floor. Pick your filing status once.</p></div>
<div class="card"><h3>Knows which gifts count</h3><p>Gifts to donor-advised funds and supporting organizations do not count for the non-itemizer deduction; gifts to individuals never count. Set the charity type once and every gift follows.</p></div>
<div class="card"><h3>Paperwork checklist</h3><p>Flags gifts of $250+ without a written acknowledgment, items over $500 (Form 8283), items over $5,000 (qualified appraisal) and cash gifts with no record.</p></div>
<div class="card"><h3>Items and volunteer miles</h3><p>Clothes, furniture, electronics with condition and how you valued them. Volunteer driving at the IRS charity rate (14¢ a mile) plus out-of-pocket costs; reimbursed costs are excluded.</p></div>
</div>
<h2>See the real file</h2>
<div class="grid">
<img loading="lazy" src="img/02-cash-gifts.jpg" width="1600" height="380" alt="Cash Gifts tab with a Check column that explains what is missing">
<img loading="lazy" src="img/03-item-donations.jpg" width="1600" height="259" alt="Item Donations tab">
</div>
<h2>What is in the download</h2>
<ul><li>Blank workbook (.xlsx) – 7 tabs: Start Here, Summary, Settings, Charities, Cash Gifts, Item Donations, Volunteer</li>
<li>Sample workbook with made-up gifts so you can see every tab filled in</li><li>READ-ME-FIRST.pdf (1 page)</li>
<li>Room for 200 charities, 600 cash gifts, 400 item rows and 400 volunteer rows</li></ul>
<div class="card"><h3>What it does not do</h3><ul><li>No bank import and no item valuation database – you type the value.</li><li>Does not apply the 60%/30%/20% AGI limits or the cap on itemized deductions for the top bracket.</li><li>Not tax software and not tax advice.</li></ul></div>
<h2 id="buy">Get it</h2>{CTA}{faq_html(HOME_FAQ)}"""
    ld = ('<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "Product", "name": NAME,
          "description": "Excel workbook to track charitable gifts for the 2026 US tax year: cash, items, volunteer miles, non-itemizer and itemized deduction estimates.",
          "image": BASE + "img/og.jpg", "url": BASE, "offers": {"@type": "Offer", "price": "9.00", "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": BASE}}) + "</script>" + faq_ld(HOME_FAQ))
    return shell("", f"{NAME} – Excel Spreadsheet for Charitable Gifts (Non-Itemizer + Schedule A)",
                 "Excel spreadsheet to track 2026 charitable gifts: cash, items, volunteer miles. Shows the new $1,000/$2,000 non-itemizer deduction and the itemized total after the 0.5% AGI floor. $9 one-time.", body, ld)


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
<p><img loading="lazy" src="img/01-summary.jpg" width="1400" height="904" alt="Summary tab with Path A and Path B"></p>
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
<p><img loading="lazy" src="img/02-cash-gifts.jpg" width="1600" height="380" alt="Cash Gifts tab with Check column messages"></p>
{CTA}{faq_html(faq)}"""
    return shell(GUIDES[2][0], "Charitable Donation Receipt Rules 2026 – $250 Letters, Form 8283, Appraisals",
                 "What to keep for each charitable gift: bank records, $250+ written acknowledgments, Form 8283 over $500, appraisals over $5,000. Plain-English table from IRS Topic 506.", body, faq_ld(faq))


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
    print("site ok")


if __name__ == "__main__":
    main()

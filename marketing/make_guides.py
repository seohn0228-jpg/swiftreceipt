import json, html, os
BASE = 'https://seohn0228-jpg.github.io/swiftreceipt/'
OUT = __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "guides") + "/"
os.makedirs(OUT, exist_ok=True)
E = html.escape

ICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%231f6f5c'/%3E%3Cpath d='M20 14h24v34l-6-4-6 4-6-4-6 4V14z' fill='%23fff'/%3E%3C/svg%3E"

CSS = """
:root{--bg:#f4f2ec;--card:#fffefb;--ink:#17150f;--ink-2:#3a372f;--muted:#5f5b52;--line:#e2ddd1;--accent:#1f6f5c;--accent-2:#17594a;--soft:#e4f0eb;color-scheme:light dark}
@media (prefers-color-scheme:dark){:root{--bg:#12130f;--card:#1c1e19;--ink:#f1efe8;--ink-2:#d6d3ca;--muted:#a9a59b;--line:#2e312a;--accent:#5cc3a3;--accent-2:#7dd6ba;--soft:#1d3029}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.7 ui-sans-serif,-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;-webkit-font-smoothing:antialiased}
a{color:var(--accent-2)}
.wrap{max-width:760px;margin:0 auto;padding:0 18px}
header{border-bottom:1px solid var(--line);background:var(--card)}
header .wrap{display:flex;align-items:center;justify-content:space-between;gap:12px;min-height:60px;max-width:960px}
.brand{display:flex;align-items:center;gap:9px;font-weight:800;color:var(--ink);text-decoration:none}
.mark{width:30px;height:30px;border-radius:9px;background:#1f6f5c;display:grid;place-items:center}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:44px;padding:0 18px;border-radius:11px;background:var(--accent);color:#fff;font-weight:700;text-decoration:none;font-size:15px}
@media (prefers-color-scheme:dark){.btn{color:#0b1f19}}
header .btn{white-space:nowrap;min-height:40px;padding:0 14px;font-size:14px}
@media (max-width:360px){header .btn{padding:0 11px;font-size:13px}}
.btn.ghost{background:transparent;color:var(--ink);border:1px solid var(--line)}
main{padding:36px 0 30px}
.crumb{font-size:14px;color:var(--muted)}
h1{font-family:Georgia,"Times New Roman",serif;font-weight:600;font-size:clamp(30px,5vw,42px);line-height:1.15;letter-spacing:-.015em;margin:10px 0 14px}
h2{font-size:23px;line-height:1.3;margin:38px 0 10px;letter-spacing:-.01em}
h3{font-size:18px;margin:24px 0 6px}
p,li{color:var(--ink-2)}
.lede{font-size:19px;color:var(--muted)}
.cta{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:20px;margin:26px 0;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:14px}
.cta p{margin:0;max-width:30em}
.cta b{color:var(--ink)}
.check{list-style:none;padding:0}
.check li{padding-left:28px;position:relative;margin:7px 0}
.check li::before{content:"✓";position:absolute;left:4px;color:var(--accent);font-weight:800}
.paper{background:#fff;color:#1b1914;border:1px solid #e5e1d7;border-radius:10px;padding:22px 22px 18px;font-size:14px;line-height:1.55;box-shadow:0 20px 50px -30px rgba(0,0,0,.45);margin:18px 0}
.paper .row{display:flex;justify-content:space-between;gap:12px}
.paper .t{font-family:Georgia,serif;letter-spacing:.2em;font-size:17px}
.paper .badge{display:inline-block;font-size:10px;font-weight:800;letter-spacing:.08em;padding:3px 7px;border-radius:5px;margin-top:4px}
.paper table{width:100%;border-collapse:collapse;margin-top:12px}
.paper th{font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:#6e6a60;text-align:left;border-bottom:1px solid #efebe2;padding:4px 0}
.paper td{border-bottom:1px solid #efebe2;padding:6px 0}
.paper .n{text-align:right}
.paper .tot{margin-top:10px;font-weight:700}
.muted{color:var(--muted);font-size:15px}
.faq details{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:0 16px;margin:8px 0}
.faq summary{cursor:pointer;font-weight:700;padding:13px 0}
.faq details p{margin:0 0 14px}
.related{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:10px;padding:0;list-style:none}
.related a{display:block;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 14px;text-decoration:none;color:var(--ink);font-weight:650}
footer{border-top:1px solid var(--line);padding:22px 0 40px;font-size:14px;color:var(--muted)}
footer .wrap{display:flex;flex-wrap:wrap;gap:8px 18px;justify-content:space-between;max-width:960px}
footer a{color:var(--muted)}
"""

def paper(status, badge_bg, badge_fg, statement, paid_label, paid, total='$1,200.00', balance=None, ref='INV-0042'):
    bal = f'<div class="row"><span>Balance remaining</span><span>{balance}</span></div>' if balance else ''
    return f'''<div class="paper" role="img" aria-label="Example {E(status.lower())} receipt">
<div class="row"><div><b style="font-family:Georgia,serif;font-size:16px">Mira Chen Studio</b><br><span style="color:#6e6a60;font-size:12px">hello@mirachen.studio · London</span></div>
<div style="text-align:right"><div class="t">RECEIPT</div><span class="badge" style="background:{badge_bg};color:{badge_fg}">● {E(status)}</span><br><span style="color:#6e6a60;font-size:12px">RCPT-0012 · Ref. {ref}</span></div></div>
<p style="margin:14px 0 0;color:#3a372f">{statement}</p>
<table><thead><tr><th>Description</th><th class="n">Amount</th></tr></thead><tbody>
<tr><td>Brand identity — logo, colours, type</td><td class="n">$900.00</td></tr><tr><td>Social media templates (10)</td><td class="n">$300.00</td></tr></tbody></table>
<div class="tot"><div class="row"><span>Total</span><span>{total}</span></div><div class="row"><span>{paid_label}</span><span>{paid}</span></div>{bal}</div>
</div>'''

PAGES = [
 dict(slug='deposit-receipt-template', type='deposit',
  title='Deposit Receipt Template for Freelancers (Free PDF)',
  desc='What to put on a deposit receipt, an example, and a free tool that fills in the remaining balance for you. No account needed.',
  h1='Deposit receipt template for freelancers',
  lede='Took a deposit before starting the work? A deposit receipt confirms what the client has paid so far — and what is still to come.',
  body=lambda: f'''
<h2>What a deposit receipt should include</h2>
<ul class="check">
<li>Your name or business name and contact details</li>
<li>The client’s name</li>
<li>A receipt number and the date the deposit was paid</li>
<li>What the deposit is for — the project or the items it goes toward</li>
<li>The deposit amount and currency</li>
<li>The total price of the job and the <b>balance still due</b></li>
<li>How it was paid (bank transfer, card, PayPal…)</li>
<li>Your tax / VAT ID, if you are registered</li>
</ul>
<h2>Example</h2>
{paper('DEPOSIT RECEIVED','#fdf1e2','#9a4a07','Received a deposit of <b>$360.00</b> from <b>Northwind Studio</b> by bank transfer toward the items below.','Amount received','$360.00',balance='$840.00')}
<p class="muted">A 30% deposit on a $1,200 project. The balance line tells the client exactly what is left to pay.</p>
<h2>Deposit receipt vs. invoice</h2>
<p>An <b>invoice</b> asks for money; a <b>receipt</b> confirms you received it. A common flow is: send an invoice for the deposit, then a deposit receipt once it lands, then a final invoice and a “paid in full” receipt at the end. See <a href="invoice-vs-receipt.html">invoice vs. receipt</a>.</p>
<h2>Make one in a minute</h2>
<ol><li>Open SwiftReceipt — it starts on “Deposit” from the button below.</li><li>Add your business, the client and the items for the whole job.</li><li>Enter the amount you received. The balance is worked out for you.</li><li>Export the PDF and send it.</li></ol>
''',
  faq=[('Is a deposit refundable?','That depends on your agreement with the client. If the deposit is non-refundable, say so in your contract and, if you like, in the receipt note.'),
       ('Should the receipt show the full project price?','It helps. Showing the total and the remaining balance avoids questions later about how much is still owed.'),
       ('Do I need a separate receipt for the final payment?','Yes — issue a new receipt for the final payment, or a “paid in full” receipt that covers the whole job.')]),
 dict(slug='partial-payment-receipt', type='partial',
  title='Partial Payment Receipt: Template & Example (Free)',
  desc='How to write a receipt when a client pays part of an invoice: what to include, an example with the balance due, and a free PDF tool.',
  h1='Partial payment receipt',
  lede='When a client pays an invoice in instalments, each payment deserves its own receipt — showing what was paid and what is still outstanding.',
  body=lambda: f'''
<h2>What to include</h2>
<ul class="check">
<li>Your business details and the client’s name</li>
<li>A receipt number, the payment date and the invoice it relates to</li>
<li>The amount paid in this instalment and the currency</li>
<li>The invoice total and the <b>remaining balance</b></li>
<li>The payment method</li>
</ul>
<h2>Example</h2>
{paper('PARTIAL PAYMENT','#e8eefc','#1e3a8a','Received a partial payment of <b>$600.00</b> from <b>Northwind Studio</b> by card toward the items below.','Amount received','$600.00',balance='$600.00')}
<p class="muted">Half of a $1,200 invoice. Reference the invoice number (here INV-0042) so both of you can match the payment.</p>
<h2>Tips</h2>
<ul><li>Number receipts in order (RCPT-0012, RCPT-0013…) so each instalment has its own record.</li><li>Keep the same items on every receipt for the same invoice — only the amount received changes.</li><li>When the last payment arrives, send a “paid in full” receipt.</li></ul>
<h2>Make one in a minute</h2>
<p>SwiftReceipt has a “Partial” option: enter what you received and the balance is calculated for you. If you invoice with SwiftBill, you can import the invoice instead of retyping it.</p>
''',
  faq=[('Can one receipt cover several partial payments?','You can, but separate receipts per payment are clearer for both sides’ records.'),
       ('What if the client overpays?','Note the overpayment and agree with the client whether you will refund it or credit it to the next invoice.')]),
 dict(slug='refund-receipt', type='refund',
  title='Refund Receipt Template: What to Include (Free PDF)',
  desc='How to document a refund to a client: what a refund receipt should include, an example, and a free tool to make the PDF.',
  h1='Refund receipt template',
  lede='Returned money to a client? A refund receipt records what you sent back, when and why — useful for both of your records.',
  body=lambda: f'''
<h2>What a refund receipt should include</h2>
<ul class="check">
<li>Your business details and the client’s name</li>
<li>A receipt number and the date of the refund</li>
<li>The original payment it relates to (invoice or receipt number)</li>
<li>The amount refunded and the currency</li>
<li>How the refund was sent (bank transfer, card reversal, PayPal…)</li>
<li>A short reason, if helpful (cancelled project, overpayment…)</li>
</ul>
<h2>Example</h2>
{paper('REFUNDED','#fbe9ee','#9f1239','Refunded <b>$300.00</b> to <b>Northwind Studio</b> against the items below.','Amount refunded','$300.00')}
<p class="muted">A partial refund for templates that were cancelled. The original total stays visible for context.</p>
<h2>Make one in a minute</h2>
<p>Choose “Refunded” in SwiftReceipt, add the items from the original job, enter the amount you sent back and export the PDF.</p>
''',
  faq=[('Full or partial refund?','Either works — enter the amount you actually returned. The receipt shows it against the original total.'),
       ('Should I keep the original receipt?','Yes. Keep both: the original receipt and the refund receipt tell the full story.')]),
 dict(slug='freelancer-payment-receipt', type='paid',
  title='How to Write a Payment Receipt as a Freelancer (Checklist)',
  desc='A simple checklist of what to put on a payment receipt for a client, with an example and a free tool that makes the PDF in a minute.',
  h1='How to write a payment receipt as a freelancer',
  lede='Clients — and their accountants — often ask for proof of payment. Here is what a clean receipt contains, and a quick way to make one.',
  body=lambda: f'''
<h2>The checklist</h2>
<ul class="check">
<li><b>Who</b>: your name or business, contact details, and the client’s name</li>
<li><b>When</b>: the date you were paid</li>
<li><b>Which</b>: a unique receipt number, and the invoice number it settles</li>
<li><b>What</b>: the work or items paid for</li>
<li><b>How much</b>: the amount, the currency, and any tax shown separately</li>
<li><b>How</b>: the payment method</li>
<li><b>Status</b>: paid in full — or, if not, what is still due</li>
</ul>
<h2>Example: paid in full</h2>
{paper('PAID IN FULL','#e4f0eb','#17594a','Received the sum of <b>$1,200.00</b> from <b>Northwind Studio</b> by bank transfer in full payment of the items below.','Amount paid','$1,200.00')}
<h2>Common mistakes</h2>
<ul><li>No receipt number — makes the payment hard to find later.</li><li>Missing currency — “1,200” means very different things in USD and JPY.</li><li>Not saying whether a balance is still due.</li><li>Sending an editable document instead of a PDF.</li></ul>
<p>Rules about what a receipt must contain vary by country, especially if you are registered for VAT or sales tax. Treat this as a practical checklist, not tax advice.</p>
''',
  faq=[('Is an invoice enough as proof of payment?','An invoice asks for payment; it doesn’t prove it was made. A receipt confirms the money arrived.'),
       ('Do I need to sign a receipt?','Usually not, but a signature can make it look more official. SwiftReceipt Pro adds a typed or uploaded signature.')]),
 dict(slug='invoice-vs-receipt', type=None,
  title='Invoice vs Receipt: What’s the Difference? (For Freelancers)',
  desc='An invoice asks for payment; a receipt confirms it. When to send each, what goes on them, and free tools for both.',
  h1='Invoice vs. receipt: what’s the difference?',
  lede='They look alike, but they do opposite jobs. An invoice asks to be paid. A receipt says you have been paid.',
  body=lambda: '''
<h2>Side by side</h2>
<table style="width:100%;border-collapse:collapse;background:var(--card);border:1px solid var(--line);border-radius:12px;overflow:hidden;font-size:15.5px">
<thead><tr><th style="text-align:left;padding:10px 12px;border-bottom:1px solid var(--line)"></th><th style="text-align:left;padding:10px 12px;border-bottom:1px solid var(--line)">Invoice</th><th style="text-align:left;padding:10px 12px;border-bottom:1px solid var(--line)">Receipt</th></tr></thead>
<tbody>
<tr><td style="padding:10px 12px;border-bottom:1px solid var(--line)"><b>Purpose</b></td><td style="padding:10px 12px;border-bottom:1px solid var(--line)">Request payment</td><td style="padding:10px 12px;border-bottom:1px solid var(--line)">Confirm payment</td></tr>
<tr><td style="padding:10px 12px;border-bottom:1px solid var(--line)"><b>When</b></td><td style="padding:10px 12px;border-bottom:1px solid var(--line)">Before you are paid</td><td style="padding:10px 12px;border-bottom:1px solid var(--line)">After you are paid</td></tr>
<tr><td style="padding:10px 12px;border-bottom:1px solid var(--line)"><b>Key details</b></td><td style="padding:10px 12px;border-bottom:1px solid var(--line)">Due date, payment terms, how to pay</td><td style="padding:10px 12px;border-bottom:1px solid var(--line)">Date paid, amount received, method, balance left</td></tr>
<tr><td style="padding:10px 12px"><b>Typical name</b></td><td style="padding:10px 12px">INV-0042</td><td style="padding:10px 12px">RCPT-0012 (Ref. INV-0042)</td></tr>
</tbody></table>
<h2>A typical freelance flow</h2>
<ol><li>Quote the job (optional).</li><li>Send an <b>invoice</b> with a due date.</li><li>Get paid.</li><li>Send a <b>receipt</b> — paid in full, or a deposit / partial receipt showing the balance.</li></ol>
<h2>Do I need both?</h2>
<p>Many freelancers only send invoices — until a client asks for proof of payment for their accounts. Sending a receipt is quick, looks professional and closes the loop.</p>
<div class="cta"><p><b>SwiftBill</b> makes invoices and quotes. <b>SwiftReceipt</b> turns a paid invoice into a receipt in one click. Both free to try, no account.</p><span style="display:flex;gap:8px;flex-wrap:wrap"><a class="btn ghost" href="https://seohn0228-jpg.github.io/swiftbill/?utm_source=guide&amp;utm_medium=content&amp;utm_campaign=invoice_vs_receipt">Make an invoice</a><a class="btn" href="../?utm_source=guide&amp;utm_medium=content&amp;utm_campaign=invoice_vs_receipt">Make a receipt</a></span></div>
''',
  faq=[('Can a paid invoice act as a receipt?','Some people mark an invoice “PAID”, but a separate receipt is clearer: it shows when and how the money arrived.'),
       ('Which number goes on the receipt?','Give the receipt its own number and reference the invoice number, so both can be matched.')]),
]

def page(p):
    url = BASE + 'guides/' + p['slug'] + '.html'
    app = '../' + ('?type=' + p['type'] + '&' if p['type'] else '?') + 'utm_source=guide&amp;utm_medium=content&amp;utm_campaign=' + p['slug'].replace('-', '_')
    label = {'deposit': 'Make a deposit receipt', 'partial': 'Make a partial payment receipt', 'refund': 'Make a refund receipt', 'paid': 'Make a receipt'}.get(p['type'])
    cta = '' if not p['type'] else f'''<div class="cta"><p><b>Free, no account.</b> SwiftReceipt fills in the wording and the balance for you and exports a print-ready PDF.</p><a class="btn" href="{app}">{label} →</a></div>'''
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p['faq']]}
    art_ld = {"@context": "https://schema.org", "@type": "Article", "headline": p['h1'], "description": p['desc'], "mainEntityOfPage": url, "datePublished": "2026-12-05", "dateModified": "2026-12-05", "author": {"@type": "Organization", "name": "SwiftReceipt"}, "publisher": {"@type": "Organization", "name": "SwiftReceipt"}}
    others = [x for x in PAGES if x is not p]
    related = ''.join(f'<li><a href="{x["slug"]}.html">{E(x["h1"])}</a></li>' for x in others)
    faq = ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in p['faq'])
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(p['title'])}</title>
<meta name="description" content="{E(p['desc'])}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:title" content="{E(p['title'])}">
<meta property="og:description" content="{E(p['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}marketing/swiftreceipt_cover.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{ICON}">
<link rel="stylesheet" href="guide.css">
<script type="application/ld+json">{json.dumps(art_ld)}</script>
<script type="application/ld+json">{json.dumps(faq_ld)}</script>
</head>
<body>
<header><div class="wrap">
<a class="brand" href="../"><span class="mark" aria-hidden="true"><svg width="15" height="15" viewBox="0 0 24 24"><path d="M6 3h12v18l-3-2-3 2-3-2-3 2V3z" fill="#fff"/></svg></span>SwiftReceipt</a>
<a class="btn" href="../?utm_source=guide&amp;utm_medium=content&amp;utm_campaign=header">Open the app</a>
</div></header>
<main><div class="wrap">
<p class="crumb"><a href="./">Guides</a> › {E(p['h1'])}</p>
<h1>{E(p['h1'])}</h1>
<p class="lede">{p['lede']}</p>
{cta}
{p['body']()}
{cta}
<h2>Questions</h2>
<div class="faq">{faq}</div>
<h2>More guides</h2>
<ul class="related">{related}</ul>
</div></main>
<footer><div class="wrap"><span>SwiftReceipt — payment receipts for freelancers. Practical guidance, not tax or legal advice.</span>
<nav><a href="../privacy.html">Privacy</a> <a href="../terms.html">Terms</a> <a href="mailto:swiftbill26@gmail.com">Contact</a></nav></div></footer>
</body>
</html>
'''

open(OUT + 'guide.css', 'w').write(CSS.strip() + '\n')
for p in PAGES:
    open(OUT + p['slug'] + '.html', 'w', encoding='utf-8').write(page(p))
# hub
items = ''.join(f'<li><a href="{p["slug"]}.html">{E(p["h1"])}</a><p class="muted" style="margin:6px 2px 0">{E(p["desc"])}</p></li>' for p in PAGES)
hub = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Receipt Guides for Freelancers — SwiftReceipt</title>
<meta name="description" content="Practical guides for freelancers: deposit, partial payment and refund receipts, what to put on a payment receipt, and invoice vs. receipt.">
<link rel="canonical" href="{BASE}guides/"><link rel="icon" href="{ICON}"><link rel="stylesheet" href="guide.css"></head>
<body><header><div class="wrap"><a class="brand" href="../"><span class="mark" aria-hidden="true"><svg width="15" height="15" viewBox="0 0 24 24"><path d="M6 3h12v18l-3-2-3 2-3-2-3 2V3z" fill="#fff"/></svg></span>SwiftReceipt</a><a class="btn" href="../?utm_source=guide&amp;utm_medium=content&amp;utm_campaign=hub">Open the app</a></div></header>
<main><div class="wrap"><h1>Receipt guides for freelancers</h1><p class="lede">Short, practical answers to the questions clients and accountants ask about payments.</p>
<ul class="related" style="grid-template-columns:1fr">{items}</ul></div></main>
<footer><div class="wrap"><span>SwiftReceipt — practical guidance, not tax or legal advice.</span><nav><a href="../privacy.html">Privacy</a> <a href="../terms.html">Terms</a></nav></div></footer></body></html>
'''
open(OUT + 'index.html', 'w', encoding='utf-8').write(hub)
print('pages:', [p['slug'] for p in PAGES])

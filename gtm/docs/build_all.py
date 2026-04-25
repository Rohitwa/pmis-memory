"""Builds the three Ohm GTM docs. Run: python3 build_all.py <outdir>"""
import os
import sys
from gtmdoc import (new_doc, contents, h, brief, para, bullets, numbered, table, gap, flow, image)

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
os.makedirs(OUT, exist_ok=True)
DATE = "6 Dec 2026"
H = "(H) = our working estimate, to be replaced with real numbers from the first customers."


# ---------------------------------------------------------------- Doc 1
def doc1():
    d = new_doc("Ohm GTM 1 · Who we sell to",
                f"Draft v1 · {DATE} · Implementation + licence customers and licence-only customers · {H}")
    contents(d, ["Two kinds of customer",
                 "Implementation + licence: the six criteria",
                 "Implementation + licence: other levers",
                 "Paperwork-heavy industries",
                 "Who is not a fit",
                 "Licence-only: the profile",
                 "Licence-only: industries and triggers",
                 "A note on the numbers (₹36k and 36 million)"])

    h(d, "1. Two kinds of customer")
    brief(d, "Same product, two buyers. One buys seats for a finance team plus implementation; the other buys one seat and installs it alone.")
    table(d, ["", "Implementation + licence", "Licence only"], [
        ["Who", "Growing company on Tally with a finance team of 5+", "Small business on Tally with 1–4 people in accounts"],
        ["What they buy", "Implementation (SOW) + one seat per accountant", "One seat, ₹2,999 a month"],
        ["How they buy", "Discovery → pitch → demo → SOW → payment → implementation", "Self-serve install on the Tally computer"],
        ["Who sells", "Rohit and Mohit direct; trained Tally partners later", "Swetak's partners, CA firms, website"],
        ["Decision", "Owner / promoter + CFO", "Owner, often in one sitting"],
        ["Revenue now / later", "Implementation now, licence grows with seats", "Licence only"],
    ], widths=[3, 7, 7])

    h(d, "2. Implementation + licence: the six criteria")
    brief(d, "These are the signals Ohm has already seen in its customers. A strong prospect shows at least four of six.")
    table(d, ["#", "Criterion", "What it looks like", "How to check on the first call"], [
        ["1", "Tally is becoming a bottleneck as they grow",
         "Tally slows down with data; books split into several company files or years; reports rebuilt in Excel; many custom add-ons",
         "“How many Tally companies do you keep? How long does month-end take? Which reports do you rebuild in Excel?”"],
        ["2", "SAP / Oracle is unaffordable",
         "Got a quote and walked away, or tried and dropped it; cannot pay licence + consultants",
         "“Have you looked at an ERP? What stopped you?”"],
        ["3", "5+ accountants",
         "Strongest signal Ohm has seen. Each accountant is a seat",
         "“How many people work in accounts, including branches?”"],
        ["4", "Moving towards an IPO or fundraise",
         "SME / main-board IPO in 12–24 months, PE / VC round, lender due diligence",
         "“Any listing or fundraise planned? Who is your merchant banker / auditor?”"],
        ["5", "Industry full of paperwork",
         "Hundreds or thousands of bills, challans, delivery notes a month (see section 4)",
         "“How many purchase bills a month? How many are on paper?”"],
        ["6", "No ERP, or an ERP not used for operations",
         "Tally is the only system, or an ERP was bought but operations still run on Excel and Tally",
         "“Where do purchase orders, GRNs and stock actually live?”"],
    ], widths=[0.7, 3.5, 6.3, 6.5])

    h(d, "3. Implementation + licence: other levers")
    brief(d, "Ten more signals that make the need urgent. Each one is a reason to buy now rather than next year.")
    table(d, ["Lever", "Why it creates urgency", "How to spot it"], [
        ["Several companies, GSTINs or branches", "Inter-company entries, consolidation, one person cannot see the group", "Number of Tally companies and GSTINs; group structure on MCA"],
        ["Bank loans with monthly reporting", "Monthly stock and book-debt statements to the bank; lender audits", "“Do you file drawing-power statements every month?”"],
        ["Auditor pressure", "Audit qualifications, edit-log (audit trail) requirement since Apr 2023, audits running late", "Ask for last year's audit points"],
        ["Many suppliers, many MSME suppliers", "Sec 43B(h): MSME bills unpaid after 45 days lose the tax deduction", "Number of active vendors; share that are MSMEs"],
        ["Promoter cannot get numbers fast", "MIS arrives weeks late; decisions taken blind", "“When do you see last month's P&L?”"],
        ["Accountants leaving / hard to hire", "Work stops when one person leaves; tier-2/3 towns hard to hire", "Open accountant roles; attrition in last year"],
        ["A leakage incident", "Duplicate payment, fraud, wrong vendor paid", "“Ever paid a bill twice?”"],
        ["New CFO or finance head", "New leader needs a visible win in 90 days", "LinkedIn job change in last 6 months"],
        ["Imports, exports, foreign currency, overseas companies", "Forex entries, withholding tax, IFRS reporting (Acer pattern)", "Overseas entities; export share"],
        ["Heavy GST load (turnover ≥ ₹10 Cr)", "E-invoices inside 30 days; IMS monthly acceptance decides input credit", "Turnover band; e-invoice count"],
    ], widths=[4, 6.5, 6.5])
    para(d, "GST rules marked here come from secondary sources; confirm against the GST portal before using them in customer material. Do not promise GSTR-2B reconciliation as a feature.")

    h(d, "4. Paperwork-heavy industries")
    brief(d, "Industries where documents per accountant are highest. Start where Ohm has a reference.")
    table(d, ["Industry", "The paperwork", "Ohm leg that leads", "Reference we have"], [
        ["Real estate & construction", "Contractor RA bills, material bills, advances, retention, project-wise cost", "Accounts payable controls", "Omaxe"],
        ["Logistics, transport & fuel", "Delivery notes, trip sheets, fuel bills, multi-currency, withholding tax", "Invoices + bank + multi-company", "Acer Logistics, Mount Meru group"],
        ["Pharma distribution & hospitals", "Batch / expiry-wise bills, many suppliers, credit notes", "Invoices + policy checks", "—"],
        ["FMCG & food distribution", "Distributor bills, schemes, claims, credit notes", "Invoices + reconciliation", "—"],
        ["Manufacturing (auto parts, textiles, chemicals)", "GRNs, job-work challans, purchase bills", "Invoices + masters", "—"],
        ["Hotels, restaurants, QSR chains", "Daily supplier bills, many outlets", "Invoices (printed + handwritten)", "—"],
        ["Jewellery", "Job work with karigars, metal movement, hallmarking", "Invoices + policy", "—"],
        ["Agri commodities & mandi traders", "Handwritten bills, commission agents", "Invoices (handwritten)", "—"],
        ["Exporters", "Shipping bills, forex, LUT, refunds", "Bank + policy", "—"],
        ["Retail chains", "Store-wise supplier bills, expenses", "Invoices + bank", "—"],
        ["Education institutions", "Fee collections, vendor bills, grants", "Bank + invoices", "—"],
    ], widths=[4, 6, 3.7, 3.3])

    h(d, "5. Who is not a fit")
    brief(d, "Walk away early from these; they consume founder time without closing.")
    bullets(d, ["Moving from Tally to SAP / Oracle in the next 12 months",
                "Only the accountant is interested; owner and CFO are not involved",
                "Want a custom build rather than the product",
                "Fewer than 3 people in accounts → route to licence-only"])

    h(d, "6. Licence-only: the profile")
    brief(d, "A small business where one person on Tally is drowning in documents. One seat must pay for itself in the first month.")
    table(d, ["Criterion", "What it looks like"], [
        ["On Tally, on one computer or a small office network", "Can install Ohm on the same computer where Tally runs (self-serve condition)"],
        ["1–4 people in accounts", "Often one accountant and the owner"],
        ["Many documents per person", "Purchase bills on paper, PDF and WhatsApp; bank statements; sales invoices"],
        ["Owner decides and pays", "Card / UPI payment, no SOW"],
        ["One sharp job to be done", "Usually: get purchase bills into Tally correctly without typing them"],
    ], widths=[6, 11])

    h(d, "7. Licence-only: industries and triggers")
    brief(d, "Who buys a single seat, and the moment they buy it.")
    table(d, ["Who", "Their daily pain", "Lead use case"], [
        ["Traders & distributors", "Hundreds of purchase bills, many handwritten", "Bill photo → Tally voucher with checks"],
        ["Small manufacturers", "Purchase bills, job-work challans, GRNs", "Bill → voucher; supplier ledger checks"],
        ["E-commerce sellers on Tally", "Marketplace payouts net of fees and returns", "Settlement entries (confirm Ohm supports this before selling it)"],
        ["Restaurants, cafés, caterers", "Daily supplier bills", "Bill → voucher"],
        ["Clinics & pharmacies", "Supplier bills, batch-wise", "Bill → voucher"],
        ["Transporters & contractors", "Fuel, trip, material bills", "Bill → voucher; bank entries"],
        ["CA firms & accounting outsourcers", "Same work for many clients", "One seat per accountant, used across clients"],
    ], widths=[4.5, 6, 6.5])
    para(d, "Triggers that make a single seat urgent:", None)
    bullets(d, ["Crossed ₹5 Cr turnover → e-invoicing becomes mandatory",
                "First tax audit",
                "The accountant left, or one accountant is overloaded",
                "GST notice received, or input credit lost",
                "Tally renewal or new Tally purchase (the partner is already in front of them)",
                "Year-end (31 March) and audit season (Jul–Oct) peaks"])

    h(d, "8. A note on the numbers (₹36k and 36 million)")
    brief(d, "Neither number is a count of CAs.")
    bullets(d, [("₹36,000 ", "is the yearly price of one Ohm seat (₹2,999 × 12). It is a price, not a customer count."),
                ("36.2 million ", "is the number of all US small businesses (SBA, Feb 2026). 82% have no employees; 6.4 million have employees. These are businesses, not accountants."),
                ("Accountants are the channel, not the market: ", "BILL works with 9,500+ accounting firms and Gusto with 23,000+ (company claims); the paying customers are the businesses."),
                ("In India, ", "a CA firm can buy single seats (one per accountant) and use them across clients, but the end customer is still the business.")])
    path = os.path.join(OUT, "Ohm_GTM_1_Who_we_sell_to.docx")
    d.save(path)
    return path


# ---------------------------------------------------------------- Doc 2
def doc2():
    d = new_doc("Ohm GTM 2 · US small businesses that rely on AI accounting",
                f"Draft v1 · {DATE} · Who cannot live without it, why, and the exact use case for Ohm · {H}")
    contents(d, ["The pattern", "Who relies on it, and why", "What they have in common",
                 "The exact use case for Ohm licence-only", "What to check with the first 20 single seats", "Sources"])

    h(d, "1. The pattern")
    brief(d, "AI is not a must-have for every small business. It is a must-have where one person faces more documents than they can type.")
    bullets(d, ["One blog cites a QuickBooks survey: 95% of US small businesses use digital tools, but only ~12% use AI or machine learning (not verified against Intuit's own report).",
                "The tools small businesses truly depend on each do one repetitive job, sit on top of QuickBooks or Xero, and are found through accountants and app stores.",
                "So the question for Ohm is not “who needs AI accounting” but “who has the most documents per person on Tally”."])

    h(d, "2. Who relies on it, and why")
    brief(d, "Five US groups, the tool they use, the one job it does, and their equivalent on Tally in India.")
    table(d, ["Who (US)", "Tool", "The one job", "Why they cannot live without it", "India equivalent on Tally"], [
        ["E-commerce sellers (Shopify, Amazon)", "A2X", "Turns marketplace payouts (sales, fees, refunds, tax) into entries that match the bank deposit", "Thousands of orders, payouts net of fees, spreadsheets break; users report 2–20 hours a month saved", "Amazon / Flipkart / Meesho sellers"],
        ["Restaurants & hospitality", "Ottimate (Plate IQ)", "Photo of supplier invoice → line items → ledger", "Hundreds of invoices a week from many suppliers; vendor claims 450 hours a year saved (reviews are mixed on accuracy)", "Restaurants, hotels, cloud kitchens, caterers"],
        ["Bookkeepers serving many clients", "Dext", "Receipts and bills from all clients into QuickBooks / Xero", "Volume across many clients with a small team", "CA firms, accounting outsourcers"],
        ["Startups with no finance team", "Digits, Pilot", "AI keeps the books; founders ask questions", "No accountant at all; Pilot's AI tier $99/mo vs $300–850/mo with a human", "Funded startups on Tally / Zoho"],
        ["Small and mid businesses paying many vendors", "BILL", "Bill capture, approval, payment", "479,300 businesses; sold heavily through accountants", "Distributors, manufacturers"],
    ], widths=[3, 2.2, 4, 4.5, 3.3])
    para(d, "Price points (third-party, approximate): Digits $65–250 a month; Pilot AI tier $99; Dext ~$25–50; Ottimate from ~$249.")

    h(d, "3. What they have in common")
    brief(d, "Five traits. Ohm's licence-only offer should copy all five.")
    numbered(d, [("One painful job, ", "not “AI accounting” in general."),
                 ("Many documents, few people.", ""),
                 ("Sits on the existing books, ", "does not replace them (A2X and Dext sit on Xero / QuickBooks; Ohm sits on Tally)."),
                 ("Found through accountants and app stores, ", "not field sales."),
                 ("Cheap against the hours saved, ", "priced per month.")])

    h(d, "4. The exact use case for Ohm licence-only")
    brief(d, "Lead with one job: purchase bills into Tally without typing, with checks. Everything else is the second conversation.")
    para(d, "The customer: ", None).runs[0].bold = True
    para(d, "A business on Tally with 1–3 accountants that receives a large number of purchase bills every month on paper, PDF and WhatsApp.")
    para(d, "The job: ", None).runs[0].bold = True
    numbered(d, ["Accountant photographs or forwards the bill",
                 "Ohm reads it (printed or handwritten)",
                 "Ohm checks GST number, duplicate bill, vendor, amounts",
                 "Accountant approves",
                 "Ohm posts the voucher in Tally"])
    para(d, "What we measure: ", None).runs[0].bold = True
    bullets(d, ["Bills a month per accountant", "Minutes per bill before and after", "Errors caught (duplicates, wrong GST)"])
    para(d, "Second use cases by industry: ", None).runs[0].bold = True
    bullets(d, ["Bank statement entries (all industries)",
                "Restaurant and hotel supplier bills",
                "Transporter fuel and trip bills",
                "E-commerce settlement entries — only if Ohm supports marketplace settlements today; confirm before offering"])

    h(d, "5. What to check with the first 20 single seats")
    brief(d, "Turn the use case from a guess into a fact.")
    table(d, ["Question", "Why it matters"], [
        ["How many bills a month, and what share on paper?", "Sets the value of one seat"],
        ["Which document types do they actually send?", "Shows which leg to lead with by industry"],
        ["Did they install without help?", "Proves the self-serve condition works"],
        ["Did they pay after the 100 free credits?", "Proves the price"],
        ["Still using it at day 30?", "Proves it is a habit, not a trial"],
    ], widths=[8, 9])

    h(d, "6. Sources")
    for s in ["A2X on Xero app store: https://apps.xero.com/app/a2x",
              "Ottimate (Plate IQ): https://ottimate.com/plate-iq/ ; reviews https://www.g2.com/products/ottimate/reviews",
              "Dext and Intuit Assist overview: https://agentpedia.codes/blog/best-ai-financial-analysis-accounting-agents-2026 ; QuickBooks history https://en.wikipedia.org/wiki/QuickBooks",
              "AI adoption figure (unverified): https://virtualassistantva.com/news/quickbooks-intuit-assist-ai-bookkeeping-95-percent-small-businesses-digital-tools-2026",
              "Pilot pricing: https://frontdeskreview.com/software/bookkeeping-services/pilot/ ; Digits: https://toolchase.com/tool/digits-ai/",
              "BILL FY26: https://www.bill.com/press-release/bill-reports-fourth-quarter-and-fiscal-year-2026-financial-results",
              "SBA small business count: https://advocacy.sba.gov/wp-content/uploads/2026/02/FINAL_FAQsAboutSmallBusiness_2026_012826.pdf"]:
        para(d, s).runs[0].font.size = 8
    path = os.path.join(OUT, "Ohm_GTM_2_US_small_business_use_cases.docx")
    d.save(path)
    return path


# ---------------------------------------------------------------- Doc 3
def doc3():
    d = new_doc("Ohm GTM 3 · How we sell",
                f"Draft v1 · {DATE} · Direct, through partners, and self-serve · {H}")
    contents(d, ["The sales cycle", "Each step in detail", "Direct sales (Rohit and Mohit)",
                 "Partner sales: first 3–5 customers together, then the partner alone",
                 "Single user: self-serve", "Realistic timelines", "Decisions open"])

    f1 = os.path.join(OUT, "flow_cycle.png")
    flow(f1, ["Understand\nthe problem", "Pitch Ohm", "Demo", "SOW signed", "Initial\npayment", "Implementation", "Go-live +\nbalance"])
    h(d, "1. The sales cycle")
    brief(d, "Seven steps from first call to go-live. Implementation starts only after the SOW is signed and the initial payment is in.")
    image(d, f1)

    h(d, "2. Each step in detail")
    brief(d, "For every step: what happens, what comes out of it, and when it is done.")
    table(d, ["Step", "What happens", "Output", "Done when"], [
        ["1. Understand the problem", "Discovery call with owner / CFO and head accountant. Ask: people in accounts, bills a month, Tally companies, Tally set-up, pain moment, who decides, budget", "Filled discovery sheet; fit against the six criteria", "Four of six criteria met, or route to licence-only"],
        ["2. Pitch Ohm", "Pitch shaped to their industry and trigger (IPO, group, GST load, attrition). Use brochure and deck", "Agreement to see a demo", "Demo date fixed"],
        ["3. Demo", "Show Ohm on 5–10 of their own bills where possible, then the legs that matter to them", "Their reaction; list of legs in scope", "They ask for a proposal"],
        ["4. SOW signed", "SOW in the Omaxe layout: implementation (hours × ₹3,000, any group discount) + seats; 50% at sign-off, 50% at delivery, taxes extra", "Signed SOW", "Signature from owner / CFO"],
        ["5. Initial payment", "Invoice for 50% implementation (+ first licence where applicable)", "Payment received", "Money in bank"],
        ["6. Implementation", "Day plan from the SOW (Meru SOWs: 11–12 days per company): install, masters, policies, legs, training", "Ohm live on their Tally", "First leg used daily by their team"],
        ["7. Go-live + balance", "Sign-off, balance 50% invoiced, licences running", "Go-live sign-off", "Balance received"],
        ["After go-live", "Monthly check: usage, new seats, new legs, next company in the group", "Seats added", "—"],
    ], widths=[3, 6.5, 3.8, 3.7])

    h(d, "3. Direct sales (Rohit and Mohit)")
    brief(d, "Founders run the full cycle for implementation + licence customers until the playbook is proven.")
    table(d, ["Step", "Who"], [
        ["Understand the problem, pitch", "Rohit"],
        ["Demo", "Rohit + Mohit (product depth)"],
        ["SOW, payment", "Rohit"],
        ["Implementation", "Ohm implementation team"],
        ["After go-live reviews", "Rohit"],
    ], widths=[8, 9])

    f2 = os.path.join(OUT, "flow_partner.png")
    flow(f2, ["Customers 1–2\nOhm leads,\npartner watches", "Customer 3\nPartner leads talk,\nOhm demos +\nimplements",
              "Customers 4–5\nPartner leads all,\nOhm checks", "Customer 6+\nPartner alone,\nOhm on call"])
    h(d, "4. Partner sales: first 3–5 customers together, then the partner alone")
    brief(d, "The same seven-step cycle, run with each partner on their first 3–5 customers. By the sixth, the partner runs it without us. Owner: Swetak.")
    image(d, f2, 15)
    table(d, ["Customer", "Understand + pitch", "Demo", "SOW + payment", "Implementation"], [
        ["1–2", "Ohm leads, partner joins", "Ohm", "Ohm drafts, partner present", "Ohm, partner shadows"],
        ["3", "Partner leads, Ohm joins", "Ohm, partner assists", "Partner drafts, Ohm reviews", "Ohm leads, partner does parts"],
        ["4–5", "Partner", "Partner, Ohm present", "Partner, Ohm reviews", "Partner leads, Ohm checks go-live"],
        ["6 onwards", "Partner", "Partner", "Partner", "Partner; Ohm on call, spot checks"],
    ], widths=[2.2, 3.8, 3.4, 3.8, 3.8])
    para(d, "Partner is ready to go alone when they have, without help: ", None).runs[0].bold = True
    bullets(d, ["Run a discovery call and judge fit",
                "Given the demo",
                "Written and priced a SOW",
                "Taken a customer to go-live"])
    para(d, "Partner earnings per user over 3 years (partner proposal): ", None).runs[0].bold = True
    para(d, "Licence ₹21,600 + implementation ₹40,000 + maintenance ₹20,000 = ₹81,600, on top of Tally's ₹57,000.")
    para(d, "Single-seat customers through partners: ", None).runs[0].bold = True
    para(d, "No implementation. Partner introduces, the customer self-installs (section 5), partner earns the licence margin.")

    f3 = os.path.join(OUT, "flow_self.png")
    flow(f3, ["Finds Ohm\n(partner, CA,\nwebsite)", "Downloads on\nthe Tally\ncomputer", "Opens Tally\ncompany", "Signs in\nwith Gmail", "100 free\ncredits", "First bill\nposted", "Pays\nRs 2,999 / month"])
    h(d, "5. Single user: self-serve")
    brief(d, "No call, no SOW. Condition: Ohm is installed on the same computer where Tally runs.")
    image(d, f3)
    para(d, "Before install, the user confirms: ", None).runs[0].bold = True
    bullets(d, ["Tally runs on this computer (not on a hosted or remote server)",
                "Tally version is one Ohm supports (list to be confirmed by product)",
                "The Tally company is open",
                "Permission to install software on the computer",
                "Internet connection"])
    para(d, "Where self-serve will fail, and what to do: ", None).runs[0].bold = True
    table(d, ["Situation", "What to do"], [
        ["Tally runs on a cloud / remote-desktop server", "Partner-assisted install on the server, or not a self-serve case"],
        ["Tally on an office server, accountant on another machine", "Install on the server machine; partner helps"],
        ["Old Tally version", "Partner upgrades Tally first (a sale for the partner)"],
        ["Office IT blocks installs", "Partner or IT installs"],
        ["Several Tally companies", "Works, but check the first company before adding more"],
    ], widths=[7, 10])
    para(d, "After install: ", None).runs[0].bold = True
    bullets(d, ["Day 0: first bill posted", "Day 1: WhatsApp message with their first result",
                "Day 3: suggest bank entries", "Day 7: weekly summary",
                "100 credits used: show what Ohm did, then ask for payment",
                "If the first bill is not posted in 24 hours: partner or Ohm support calls"])

    h(d, "6. Realistic timelines")
    brief(d, "Working estimates (H); replace with actuals after the first 10 customers.")
    table(d, ["Stage", "Estimate (H)"], [
        ["Direct: first call → SOW signed", "4–8 weeks"],
        ["Direct: SOW → go-live, per company", "2–3 weeks (Meru SOWs: 11–12 working days)"],
        ["Partner: first customer with a new partner", "2–3 months"],
        ["Partner: first 5 customers (to go alone)", "4–6 months"],
        ["Self-serve: install → first bill", "Under 15 minutes"],
        ["Self-serve: install → paid", "1–2 weeks (when free credits run out)"],
    ], widths=[8, 9])

    h(d, "7. Decisions open")
    brief(d, "To settle before partners start.")
    numbered(d, ["Who earns the implementation fee on a partner's customers 1–5 (Ohm, partner, or split)?",
                 "Partner payout cycle and term (still “to be agreed” in the partner proposal)",
                 "Tally versions and set-ups Ohm supports for self-serve",
                 "Referral fee when a partner's single-seat account turns into an implementation customer",
                 "Annual or monthly billing for single seats"])
    path = os.path.join(OUT, "Ohm_GTM_3_How_we_sell.docx")
    d.save(path)
    return path


if __name__ == "__main__":
    for f in (doc1(), doc2(), doc3()):
        print(f)

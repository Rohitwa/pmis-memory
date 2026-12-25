"""Ohm GTM v6: v5 plus two urgency signals: imminent fundraise / IPO and an AI-aware founder or next-gen owner (8 Dec 2026).
Run: python3 build_v6.py <outdir>"""
import os
import sys
from gtmdoc2 import (new_doc, contents, h1, h2, brief, para, note, bullets, numbered, table, flow, image)

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
os.makedirs(OUT, exist_ok=True)
META = "Ohm  ·  Go-to-market  ·  v6  ·  8 Dec 2026"


# ------------------------------------------------------------------ A
def doc_a():
    d = new_doc("Implementation + licence customers",
                "Who they are, why they buy now, where to find them, and how we sell",
                META, "Ohm GTM · Implementation + licence")
    contents(d, ["Who they are", "Levers that make it urgent", "Industries to focus on", "Who is not a fit",
                 "How we sell: the cycle", "Direct first, then partners", "Timelines: direct vs partner",
                 "Agreed terms"])

    h1(d, "1. Who they are")
    brief(d, "Growing companies on Tally, ₹100–500 Cr turnover, with 5+ accountants. They buy implementation plus one seat per accountant.")
    table(d, ["#", "Criterion", "What it looks like", "Ask on the first call"], [
        ["1", "Tally is becoming a bottleneck as they grow", "Books split across several Tally companies or years; reports rebuilt in Excel; month-end takes weeks", "“How many Tally companies do you keep? How long is the month-end?”"],
        ["2", "SAP / Oracle is unaffordable", "Got a quote and walked away, or tried and dropped it", "“Have you looked at an ERP? What stopped you?”"],
        ["3", "5+ accountants (₹100–500 Cr turnover)", "The strongest signal. Each accountant is a seat", "“How many people work in accounts, including branches? What is your turnover?”"],
        ["4", "Moving towards an IPO or fundraise", "SME / main-board IPO in 12–24 months, PE / VC round", "“Any listing or fundraise planned?”"],
        ["5", "Industry full of paperwork", "Hundreds or thousands of bills, challans and delivery notes a month", "“How many purchase bills a month? How many on paper?”"],
        ["6", "Using IRA, or not using it for operational reasons", "Tally's own AI invoice tool (Docs by Ira, TallyPrime 7.1, Jun 2026) not switched on, or used only for a few bills", "“Have you tried Ira? How many bills go through it?”"],
    ], widths=[0.7, 4.0, 5.9, 6.0], first_col_bold=False)
    para(d, "A strong prospect meets criterion 3 and at least three others.", lead="Rule of thumb: ")

    h1(d, "2. Levers that make it urgent")
    brief(d, "Each one turns “nice to have” into “needed this year”.")
    h2(d, "Strongest signals")
    table(d, ["Lever", "Why it creates urgency", "How to spot it"], [
        ["Fundraise or IPO is imminent", "Investors, merchant bankers and auditors want clean, timely books and controls before the money comes in; the deadline is fixed", "Often findable online: DRHP filed on NSE Emerge / BSE SME, round announced in the press, merchant banker or PE / VC appointed"],
        ["Founder or next-gen owner who understands AI", "Already believes AI software is valuable and knows which kind would help; decides fast, needs less convincing", "Posts or speaks about AI on LinkedIn; already uses modern SaaS tools; hiring for tech or data roles; second generation running the business"],
        ["Several companies, GSTINs or branches", "Inter-company entries and consolidation; nobody sees the whole group", "Count of Tally companies and GSTINs; group structure on MCA"],
        ["Bank loans with monthly reporting", "Monthly stock and book-debt statements to the bank; lender reviews", "“Do you file drawing-power statements every month?”"],
        ["Accountants leaving a lot", "Work stops each time someone leaves; new hires need months", "Accountant openings; people who left last year"],
        ["Import, export or trading business", "Forex, shipping documents, high purchase and sales volume", "Share of imports / exports; trading vs manufacturing"],
        ["Heavy GST load", "E-invoices within 30 days (turnover ≥ ₹10 Cr); IMS acceptance decides input credit", "Number of GSTINs; e-invoices a month"],
    ], widths=[4.3, 6.4, 5.9])
    h2(d, "Also adds urgency")
    table(d, ["Lever", "Why it creates urgency", "How to spot it"], [
        ["Auditor pressure", "Audit points, edit-log (audit trail) requirement since Apr 2023, audits running late", "Ask for last year's audit points"],
        ["Many suppliers, many of them MSMEs", "Sec 43B(h): MSME bills unpaid after 45 days lose the tax deduction", "Active vendors; share that are MSMEs"],
        ["Promoter cannot get numbers fast", "Monthly P&L arrives weeks late; decisions taken blind", "“When do you see last month's P&L?”"],
        ["A leakage incident", "Duplicate payment, fraud, wrong vendor paid", "“Ever paid a bill twice?”"],
        ["New CFO or finance head", "New leader needs a visible win in the first 90 days", "Job change in the last 6 months"],
    ], widths=[4.3, 6.4, 5.9])
    note(d, "GST details come from secondary sources; confirm on the GST portal before using them with customers.")

    h1(d, "3. Industries to focus on")
    brief(d, "Tally does not publish its customer mix by industry. These are the verticals Tally's own partners build modules for, plus the two where Ohm already has customers.")
    table(d, ["Industry", "Why it fits", "Paperwork Ohm handles", "Reference / example"], [
        ["Trading & distribution (FMCG, pharma, electronics, garments)", "Core of Tally's base; high bill volume; often import / trading lever", "Purchase and sales bills, credit notes, schemes", "US: BILL's mid-market AP customers"],
        ["Manufacturing (auto parts, textiles, chemicals, engineering)", "Large Tally segment; GRNs and job work; often several units", "Purchase bills, job-work challans, GRNs", "—"],
        ["Construction & real estate", "Many contractors and projects; heavy advances", "Contractor bills, material bills, project-wise cost", "Omaxe"],
        ["Logistics, transport & fuel", "Many locations and companies; forex", "Delivery notes, fuel bills, multi-currency", "Acer Logistics, Mount Meru group"],
        ["Import / export houses", "Trading + forex + shipping documents", "Purchase / sales bills, bank, forex", "—"],
    ], widths=[4.4, 4.6, 4.3, 3.3])

    h1(d, "4. Who is not a fit")
    brief(d, "Walk away early.")
    bullets(d, ["Moving to SAP / Oracle within 12 months",
                "Only the accountant is interested; owner and CFO are not involved",
                "Fewer than 5 accountants or below ₹50 Cr → licence-only"])

    h1(d, "5. How we sell: the cycle")
    brief(d, "Seven steps. Implementation starts only after the SOW is signed and the initial payment is in.")
    f = os.path.join(OUT, "v6_cycle.png")
    flow(f, ["Understand\nthe problem", "Pitch Ohm", "Demo", "SOW\nsigned", "Initial\npayment", "Implement-\nation", "Go-live +\nbalance"], highlight=4)
    image(d, f)
    table(d, ["Step", "What happens", "Done when"], [
        ["1. Understand the problem", "Call with owner / CFO and head accountant: people in accounts, turnover, bills a month, Tally companies, Ira use, levers", "Criterion 3 + three others met"],
        ["2. Pitch Ohm", "Shaped to their industry and lever, using brochure and deck", "Demo date fixed"],
        ["3. Demo", "On 5–10 of their own bills where possible, then the legs that matter to them", "They ask for a proposal"],
        ["4. SOW signed", "Omaxe layout: implementation (hours × ₹3,000, any group discount) + one seat per accountant; 50% at sign-off, 50% at delivery, taxes extra", "Signed by owner / CFO"],
        ["5. Initial payment", "Invoice for 50% of implementation", "Money received"],
        ["6. Implementation", "Day plan from the SOW (Meru: 11–12 working days per company): install, masters, policies, legs, training", "Team uses Ohm daily"],
        ["7. Go-live + balance", "Sign-off, balance invoiced, licences running", "Balance received"],
        ["After go-live", "Monthly: usage, more seats, more legs, next company in the group", "—"],
    ], widths=[3.6, 9.0, 4.0])

    h1(d, "6. Direct first, then partners")
    brief(d, "Rohit and Mohit run the cycle directly; partners learn it on their first 3–5 customers with us, then run it alone.")
    f2 = os.path.join(OUT, "v6_partner.png")
    flow(f2, ["Customers 1–2\nOhm leads,\npartner watches", "Customer 3\nPartner talks,\nOhm demos and\nimplements",
              "Customers 4–5\nPartner leads,\nOhm checks", "Customer 6+\nPartner alone,\nOhm on call"], highlight=3, width_cm=12.5)
    image(d, f2, 12.5)
    table(d, ["Customer", "Understand + pitch", "Demo", "SOW + payment", "Implementation"], [
        ["1–2", "Ohm leads, partner joins", "Ohm", "Ohm, partner present", "Ohm, partner shadows"],
        ["3", "Partner leads, Ohm joins", "Ohm, partner assists", "Partner drafts, Ohm reviews", "Ohm leads, partner does parts"],
        ["4–5", "Partner", "Partner, Ohm present", "Partner, Ohm reviews", "Partner leads, Ohm checks go-live"],
        ["6 onwards", "Partner", "Partner", "Partner", "Partner; Ohm on call"],
    ], widths=[2.3, 3.7, 3.3, 3.6, 3.7])
    para(d, "licence ₹21,600 + implementation ₹40,000 + maintenance ₹20,000 = ₹81,600, on top of Tally's ₹57,000.",
         lead="Partner earnings per user over 3 years (partner proposal): ")
    para(d, "run a discovery call, given the demo, written a SOW, and taken a customer to go-live.",
         lead="Partner is ready to go alone when, without help, they have: ")

    h1(d, "7. Timelines: direct vs partner")
    brief(d, "Planning assumption: through the partner ecosystem each cycle is about 10x smaller, because the partner already knows the customer and their Tally.")
    table(d, ["Stage", "Direct (H)", "Through partner, ~10x smaller (H)"], [
        ["First call → SOW signed", "4–8 weeks", "3–6 days"],
        ["SOW → go-live, per company", "11–12 working days (Meru SOWs)", "1–2 days"],
        ["Partner trained to go alone", "—", "after 3–5 customers"],
    ], widths=[5.6, 5.0, 6.0])
    note(d, "(H) = working estimate, to be replaced with actuals from the first customers.")

    h1(d, "8. Agreed terms")
    brief(d, "Settled before the first partner customer.")
    table(d, ["Topic", "Decision"], [
        ["Implementation fee on partner customers", "Split 40 : 60 between partner and Ohm"],
        ["Licence revenue on partner customers", "Split 20 : 80 between partner and Ohm"],
        ["Partner invoicing", "Partner invoices once a month, at month-end"],
        ["Partner payout", "Within 15 days of the invoice being submitted"],
        ["Positioning where the customer already uses Ira", "Higher accuracy, better networked platform and policy controls"],
    ], widths=[6.2, 10.4])

    path = os.path.join(OUT, "Ohm_GTM_Implementation_Licence_v6.docx")
    d.save(path)
    return path


# ------------------------------------------------------------------ B
def moment(d, title, looks, why, backing, who):
    h2(d, title)
    para(d, looks, lead="What it looks like: ", after=2, keep=True)
    para(d, why, lead="Why they buy: ", after=2, keep=True)
    para(d, backing, lead="Backing: ", after=2, keep=True)
    para(d, who, lead="Who spots it: ", after=8)


def doc_b():
    d = new_doc("Licence-only customers",
                "Who they are, when they buy, the use case, and how they buy on their own",
                META, "Ohm GTM · Licence-only")
    contents(d, ["Who they are", "When they buy", "Industries: Tally's core", "The use case, and where Ira already is",
                 "How they buy: self-serve", "Role of partners and CA firms", "First 7 days to paid",
                 "What to check with the first 20 seats", "Agreed terms"])

    h1(d, "1. Who they are")
    brief(d, "A business on Tally below ₹50 Cr with 1–4 people in accounts, where one person faces more documents than they can type. One seat must pay for itself in the first month.")
    table(d, ["Criterion", "What it looks like"], [
        ["On Tally, on one computer or a small office network", "Can install Ohm on the same computer where Tally runs"],
        ["Below ₹50 Cr, 1–4 people in accounts", "Often one accountant and the owner"],
        ["Many documents per person", "Purchase bills on paper, PDF and WhatsApp; bank statements"],
        ["Owner decides and pays", "Card / UPI, no SOW"],
    ], widths=[6.6, 10.0])

    h1(d, "2. When they buy")
    brief(d, "Four moments push a small business to buy a single seat. Each has a reason we can point to.")
    moment(d, "Moment 1 · Tally renewal",
           "Annual renewal, upgrade to the latest TallyPrime, or a new Tally purchase.",
           "The partner is already talking to the owner about Tally; adding Ohm is one more line on the same order.",
           "Tally sells and renews through 28,000+ partners; Tally gives Docs by Ira only to users with an active licence, so renewal is already its upgrade moment. US: BILL and Gusto are added when the accountant sets up the client.",
           "Tally partner")
    moment(d, "Moment 2 · Problems with the accountant",
           "Accountant left, is overloaded, falls behind, or makes repeated mistakes.",
           "Work piles up at once; owner needs a fix this month, not a hire in three months.",
           "Accountants leaving is a signal already seen with larger customers. US: Pilot and Digits sell exactly this — Pilot's AI-only tier is $99 a month against $300–850 with a human bookkeeper.",
           "Partner, CA, owner (self-serve)")
    moment(d, "Moment 3 · Lot of paperwork",
           "Hundreds of purchase bills a month on paper, PDF and WhatsApp; typing backlog every month.",
           "Hours spent typing are visible to the owner every day.",
           "Tally built Docs by Ira for this and claims up to 80% less manual entry (Tally's own claim). US: Ottimate customers process hundreds of invoices a week; A2X users report 2–20 hours saved a month.",
           "Partner, CA, owner")
    moment(d, "Moment 4 · Compliance problems",
           "GST notice, input credit lost or mismatched, e-invoicing newly mandatory, wrong GSTIN on bills.",
           "Money already lost or a deadline from the department.",
           "E-invoicing is mandatory above ₹5 Cr turnover (since Aug 2023). Secondary sources: from 2026 only invoices accepted in IMS count for input credit; GSTR-3B liability can no longer be edited.",
           "CA firm, partner")
    para(d, "posts bills with checks (GSTIN, duplicates, vendor, policy) before they reach Tally, so the accountant's load drops and compliance errors are caught at entry.",
         lead="What Ohm does at each moment: ")
    note(d, "Do not promise GSTR-2B reconciliation; confirm GST rules on the GST portal before using them with customers.")

    h1(d, "3. Industries: Tally's core")
    brief(d, "Start with Tally's biggest small-business groups, then add the industries where US small businesses already depend on an AI tool.")
    table(d, ["Industry", "Daily pain", "US proof", "Why it carries to India"], [
        ["Traders & distributors", "Hundreds of purchase bills, many handwritten", "BILL (479,300 businesses)", "Core of Tally's base"],
        ["Retail stores", "Supplier bills, daily expenses", "—", "Tally partners build retail modules"],
        ["Small manufacturers", "Purchase bills, job-work challans", "—", "Large Tally segment"],
        ["Restaurants, cafés, hotels, caterers", "Daily supplier invoices from many vendors", "Ottimate (Plate IQ): hundreds of invoices a week per customer", "Same supplier-bill flood, mostly paper"],
        ["E-commerce sellers", "Marketplace payouts net of fees and returns", "A2X: 2–20 hours a month saved (user reports)", "Amazon / Flipkart / Meesho sellers on Tally"],
        ["CA firms & accounting outsourcers", "Same work for many clients", "Dext; Digits prices per client for firms", "One seat per accountant, used across clients"],
        ["Startups with no finance team", "Founders keep books themselves", "Digits, Pilot (AI tier $99 / month)", "Funded startups on Tally"],
    ], widths=[3.9, 4.0, 4.4, 4.3])

    h1(d, "4. The use case, and where Ira already is")
    brief(d, "Tally's own Docs by Ira already reads invoices and drafts vouchers. Ohm's single seat must lead with what comes after reading.")
    para(d, "launched with TallyPrime 7.1 on 27 Jun 2026; reads invoices with OCR and AI, extracts vendor, GSTIN, number and date, maps parties and stock items, drafts vouchers for review, supports bulk upload. Available to TallyPrime users with an active licence.",
         lead="What Docs by Ira does (Tally's pages): ")
    para(d, "", lead="So the Ohm single-seat use case is:", after=2, keep=True)
    numbered(d, ["Read any bill, including handwritten",
                 "Check it against the business's own policy (duplicate, wrong GST, vendor, limits) and flag breaks",
                 "Learn from the accountant's corrections until entries need no fixing",
                 "Post to Tally after approval",
                 "Bank entries the same way",
                 "Owner asks questions of the books in plain language"])
    para(d, "Pitch the checks, learning and bank, not only reading. Where a customer already uses Ira, show what Ira leaves to the accountant: higher accuracy, better networked platform and policy controls.")
    para(d, "bills a month per accountant, minutes per bill before and after, errors caught.", lead="What we measure: ")

    h1(d, "5. How they buy: self-serve")
    brief(d, "No call, no SOW. Condition: Ohm is installed on the same computer where Tally runs.")
    f = os.path.join(OUT, "v6_self.png")
    flow(f, ["Finds Ohm\n(partner, CA,\nwebsite)", "Downloads\non the Tally\ncomputer", "Opens Tally\ncompany", "Signs in\nwith Gmail", "100 free\ncredits", "First bill\nposted", "Pays\nmonthly or\nannually"], highlight=5)
    image(d, f)
    para(d, "Tally runs on this computer; a supported Tally version; Tally company open; permission to install; internet.",
         lead="Before install the user confirms: ")
    table(d, ["Where self-serve fails", "What to do"], [
        ["Tally on a cloud / remote-desktop server", "Partner-assisted install, or not a self-serve case"],
        ["Tally on an office server, accountant on another machine", "Install on the server machine with partner help"],
        ["Old Tally version", "Partner upgrades Tally first (a sale for the partner)"],
        ["Office IT blocks installs", "Partner or IT installs"],
    ], widths=[7.0, 9.6])

    h1(d, "6. Role of partners and CA firms")
    brief(d, "They bring the customer; the customer installs alone. Owner: Swetak.")
    table(d, ["Who", "What they do", "Commercials"], [
        ["Tally partner", "Offers Ohm at every Tally renewal and new sale; helps when self-serve fails", "Licence share 20 : 80 (partner : Ohm) — about ₹21,600 per user over 3 years"],
        ["CA firm", "Recommends to clients; uses seats for its own accountants", "Priced by number of invoices, at current pricing"],
    ], widths=[3.0, 7.4, 6.2])

    h1(d, "7. First 7 days to paid")
    brief(d, "The first bill must be posted in the first session.")
    table(d, ["When", "What happens"], [
        ["Day 0", "Install, sign in, first bill posted"],
        ["Day 1", "WhatsApp message with their first result"],
        ["Day 3", "Suggest bank entries"],
        ["Day 7", "Weekly summary of what Ohm did"],
        ["Credits used up", "Show what Ohm did in hours saved and errors caught, then ask for payment"],
        ["No first bill in 24 hours", "Partner or Ohm support calls"],
    ], widths=[4.4, 12.2])

    h1(d, "8. What to check with the first 20 seats")
    brief(d, "Turn the use case from a guess into a fact.")
    table(d, ["Question", "Why it matters"], [
        ["Bills a month, and share on paper?", "Value of one seat"],
        ["Already using Ira? What does it leave undone?", "Our edge against Tally's own tool"],
        ["Installed without help?", "Self-serve condition works"],
        ["Paid after 100 free credits?", "Price is right"],
        ["Still using it at day 30?", "It is a habit, not a trial"],
    ], widths=[8.0, 8.6])

    h1(d, "9. Agreed terms")
    brief(d, "Settled before partners push single seats.")
    table(d, ["Topic", "Decision"], [
        ["CA-firm pricing", "Based on the number of invoices, at current pricing"],
        ["Billing", "Both annual and monthly"],
        ["Tally versions and set-ups for self-serve", "Supported"],
        ["E-commerce settlements", "In the product today"],
    ], widths=[6.6, 10.0])

    path = os.path.join(OUT, "Ohm_GTM_Licence_only_v6.docx")
    d.save(path)
    return path


if __name__ == "__main__":
    for p in (doc_a(), doc_b()):
        print(p)

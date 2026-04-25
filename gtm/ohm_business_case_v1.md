# Ohm business case v1 — lessons from US accounting AI startups

Draft, 6 Dec 2026. Public data only; most figures are company claims or third-party estimates, marked where shaky.

## 1. The US market in four models

| Model | Companies | Sells to | Licence vs implementation | Deal size (reported) |
|---|---|---|---|---|
| Replace the books (AI-native ERP) | Rillet, Campfire, DualEntry | In-house finance team, 1–5 people | Licence is the business. Implementation done by their own CPAs in 4–6 weeks, then handed to certified partner firms | Rillet median ~$28K/yr (Vendr, mid-2026) |
| Layer on top of existing books | Numeric (close), Vic.ai / Stampli (AP) | Controller / CFO, mid-market | Pure licence, light setup | Numeric ~$20–80K/yr (estimate) |
| Sell to accounting firms | Basis | Big CPA firms, who use the agents on many clients | Licence to the firm; firm does the work | Not disclosed |
| AI + human service / self-serve | Pilot, Digits, Puzzle | Small startups | No implementation; AI-only tier cheap, human tier dearer | Pilot $99/mo AI tier vs ~$300–850/mo with a bookkeeper; Digits $65–250/mo |

## 2. Who their ideal customer is, and why

The pattern is the same across Rillet and Campfire:
- **A company at a breaking point.** About half of Rillet's customers came from QuickBooks (outgrown it), 30% from NetSuite/Sage Intacct (too heavy). Too big for the small tool, too small for the big one.
- **Funded and growing**: Series A to pre-IPO. Money to spend, investors and auditors demanding faster, cleaner books.
- **Small finance team** under pressure. Mercor runs past $2B ARR with a finance team of three on Rillet.
- **Simple data.** Rillet's sweet spot is one entity, no inventory, subscription revenue. Simple data = fast go-live = fast reference.

Why these are ideal: the pain is urgent (a trigger event), the buyer has budget and decides alone, the setup is quick, and they sit in networks (investor portfolios) where one win leads to the next.

## 3. How they target them

1. **Work backwards from investors.** Rillet finds the funds backing its best-fit companies and earns intros to their portfolios. One trusted intro replaces a cold sale.
2. **Make accounting firms the channel.** Rillet: official partner of more than half of the top 20 US CPA firms; alliances with EY, KPMG, RSM, Armanino. Basis sells directly to the top firms (company claims 30% of the top 25; another source says 7).
3. **Certify partners slowly.** Armanino's Rillet certification: training → shadow live implementations → lead a project to first close on their own. Partners earn implementation only after they've proven they can do it.
4. **Win the unhappy users of the incumbent.** Campfire's early wins were companies leaving NetSuite.
5. **Self-serve for the small end.** Pilot and Digits: price on volume, AI tier cheap, no sales call.

## 4. Licence vs licence + implementation: how they split energy

- **None of them treat implementation as the profit centre.** It is the conversion and retention tool. Licence (recurring revenue) is the business.
- **Early on, implementation is in-house and fast**, done by their own CPAs and ex-auditors, because a go-live is the proof and the reference.
- **Later, implementation moves to partners**, who make their money on it, while the company keeps the licence.
- **The small end gets no implementation at all.** Self-serve, or a one-off onboarding fee (Pilot charges one month's fee upfront).

## 5. The fastest way they crack customers

Borrowed trust (investor or auditor intro) → a trigger moment → proof on the customer's own data → go-live in weeks, done by their own experts → reference inside the same network → next customer.

## 6. Translating to Ohm in India

| US | Ohm in India |
|---|---|
| Outgrown QuickBooks, NetSuite too heavy | Outgrown Tally, SAP/Oracle too heavy and costly. Ohm sits on Tally (like Numeric, no system replacement), so switching cost is lower than Rillet's |
| Funded, Series A–pre-IPO | PE/VC-backed, SME/main-board IPO prep, promoter groups adding companies |
| Trigger: audit, fundraise, close speed | Trigger: audit findings, GST mismatch/notices, due diligence, new CFO, new group company |
| Investor portfolios | Indian PE/VC portfolio CFOs, SME IPO merchant bankers |
| Big CPA firms (EY, KPMG, RSM) | CA firms doing statutory audit; Deloitte (already in talks — same move as Rillet + EY) |
| Certified implementers (Armanino) | Tally partners (~28,000), certified the Armanino way |
| Pilot/Digits self-serve | Free 22-check audit + 100 free credits for small Tally users |

### Proposed segments for Ohm (hypotheses to test on our live accounts)

1. **Licence + implementation (direct, founder-led):** Tally-run groups or companies with a finance team of 5+, high bill volume, at a trigger moment. Omaxe, Meru group, Acer are this. One deal = several seats + implementation + a reference.
2. **Licence-only via partners:** single-company Tally users with 1–3 accountants. Partner sells and supports; Ohm keeps licence margin.
3. **Licence via accounting firms:** CA firms using Ohm across their clients (Basis model).
4. **Self-serve:** small Tally users, free audit → credits → seat.

### Proposed energy split (to debate)
- Founders: ~70% on segment 1, entered through borrowed trust (auditors, PE portfolios, Deloitte), ~20% building segment 3 (CA firms), ~10% on product/self-serve.
- Swetak: segment 2, starting with a small certified partner batch.
- Implementation: in-house and standard until playbook is written, then hand to certified partners. Price it to cover cost, not to profit.

## 7. Traction, channel and conversion signals (added 6 Dec 2026)

Rohit's rulings: finance team of 5+ is Ohm's strongest fit signal; licence becomes the main revenue over the long run.

**Where US traction is**
- Mid-market in-house finance teams: Rillet ~100 customers at start of 2025 → 350 → 600+ (Aug 2026); Campfire reported ~10x revenue growth in 2025.
- Big accounting firms as customers: Basis (claims ~30% of top 25 US firms).

**Channel: everyone builds one, in this order**
1. Direct first, with in-house implementation (Rillet's first ~100 customers came largely through investor intros).
2. Then big firms as influencers and certified implementers (Rillet: EY, KPMG, RSM, >half of top-20 CPA firms; Armanino certification).
3. Mass accountant referral programmes come later and suit SMB products: BILL 9,500+ firms (98 of top 100), Gusto 23,000+, Ramp 5,000+ (company claims). Tools: revenue share, free software for the firm's own books.

**Conversion behaviour**
- Demo-led, consultative; buyers compare 2–3 vendors (Klarity ran an RFP).
- The milestone that converts is the first month-end close on the new system, done by the vendor's own accountants in weeks.
- Customers do switch if depth is lacking (Decagon moved Rillet → Campfire after ~a year).

**India examples**
- Clear (Cleartax): pivoted from consumers/SMB to enterprise GST and CFO-office software; founder says the strongest fit was large enterprises. FY25 revenue ₹272 Cr, +30%. Claims 3,000+ large enterprises on e-invoicing.
- Zoho: free accounting for CAs for 3 years (seeding the accountant channel); alliances with Grant Thornton Bharat (Feb 2025), Deloitte India (Mar 2025), KPMG India (Aug 2026) for mid-market — the Rillet + EY move in India.
- Tally: 2.7M businesses, 28,000+ partners — channel is India's distribution moat.
- Suvit (now Vyapar TaxOne): AI that pushes vouchers into Tally for CA firms; claims 10,000+ firms at ~₹5–10k/yr; absorbed by Vyapar. Low-price CA-firm channel gives count, not value.

**Implications for Ohm**
- Segment 1 (Tally, 5+ finance team) is where both US and Indian traction sits.
- Order: direct + in-house implementation → Deloitte-type alliance → certified Tally partners → CA firms as seeders. Don't make low-price CA-firm volume the core.
- Licence grows with seats: a 5+ team means 5+ seats from day one, and the 30/60/90 plan should add seats.

Extra sources: https://www.bill.com/partners , https://gusto.com/partner-resources/gusto-partner-program-for-accountants , https://ramp.com/accounting-partnerships , https://entrackr.com/fintrackr/clear-reports-rs-272-crore-revenue-and-rs-96-crore-loss-in-fy25-10808038 , https://cleartax.in/s/e-invoicing-gst , https://www.zoho.com/in/books/accountant/ , https://www.grantthornton.in/en/press-room/grant-thornton-bharat-and-zoho-join-forces-to-drive-digital-transformation-for-indian-mid-market-enterprises , https://www.deloitte.com/in/en/about/press-room/deloitte-india-and-zoho-forge-a-strategic-alliance.html , https://kpmg.com/in/en/media/press-releases/2026/08/kpmg-in-india-and-zoho-announce-strategic-alliance-to-support-enterprise-digital-transformation.html , https://pitchbook.com/profiles/company/517706-83 , https://www.smartledger.ai/compare/smartledger-vs-suvit

## 8. Market size and the two-engine plan (added 6 Dec 2026)

**US mass market (BILL, Gusto, Ramp)**
- 36.2M small businesses; 6.4M have employees (SBA, Feb 2026).
- BILL: FY26 revenue $1.65B, 479,300 businesses (~$3,400 per business a year).
- Gusto: $1B+ trailing revenue, 500,000+ customers (~$2,000 a year).
- Ramp: $2B+ annualised, ~85,000 customers (Sacra estimate; ~$23,000 a year — Ramp moved up to bigger customers).
- Together ~$4.7B from ~1M customers, under a fifth of employer firms. Third-party estimate: SMB financial-operations software >$30B globally.

**India pool**
- 1.67 crore active GST taxpayers (GSTN, Jun 2026); Tally 2.7M businesses; Udyam ~10 crore registrations (self-declared).
- Illustration: every 10,000 single-seat customers = ₹36 Cr licence a year; every 1,000 segment-1 customers at 6 seats = ₹21.6 Cr a year + implementation.

**Why "direct first, then channel" is not the only logic**
The motion follows the price. High-value deals pay for direct sales and implementation; low-value licences (BILL ~$2–3k a year) cannot, so BILL and Gusto used accountants and self-serve from early on. Sequence applies inside one segment, not across the company.

**Two engines, one product**
- Engine 1 — maximum pain (segment 1): direct, founder-led, implementation. Goal: references, product depth, revenue.
- Engine 2 — single licence: no human in the sale. Self-serve install + Tally partner attach + CA seeding, timed to India's finance calendar. Goal: licence volume and leads for Engine 1.
- Bridge: any Engine 2 user whose company shows a 5+ finance team or several companies is routed to Engine 1.
- Gate before scaling Engine 2: a single user can install, sign in and post a first bill with no help; measure activation and 30-day retention on the first 100 paying single seats.

## Open questions
- Real annual value of Omaxe and Meru deals (licence + implementation) — sets the economics of the split.
- Is Deloitte a channel (like EY for Rillet) or a customer?

## Sources
- Rillet fit & pricing: https://erpscorecard.com/erp-systems/rillet , https://zanovoy.com/blog/how-to-choose-an-erp-2026
- Rillet Series C, 600+ customers, CPA-firm partners: https://www.businesswire.com/news/home/20260819978953/en/Rillet-Raises-%24100M-Series-C-at-%241B-Valuation-to-Build-Accounting-Superintelligence
- Rillet–Armanino certification: https://www.tipranks.com/news/private-companies/rillet-expands-erp-reach-through-strategic-partnership-with-armanino
- Rillet sales motion & investor-backward targeting: https://sacra.com/c/rillet/ , https://harmonic.ai/case-study/rillet , https://techcrunch.com/2025/05/28/rillet-raises-25m-from-sequoia-to-automate-general-ledger-systems-using-ai
- Campfire: https://techcrunch.com/2025/06/30/tiny-ai-erp-startup-campfire-is-winning-so-many-startups-from-netsuite-accel-led-a-35m-series-a , https://builtin.com/articles/campfire-raises-65m-series-b-20251017
- Basis: https://www.cpapracticeadvisor.com/2026/02/24/basis-raises-100-million-to-deploy-ai-agents-for-accounting-firms/178759/
- Numeric: https://www.numeric.io/blog/numeric-raises-51m-series-b , https://www.cfoshortlist.com/vendors/numeric
- Pilot: https://frontdeskreview.com/software/bookkeeping-services/pilot/ ; Digits: https://toolchase.com/tool/digits-ai/
- Vic.ai / Stampli: http://www.lumierestrategies.com/news/accounts-payable-on-autopilot-the-ai-native-ap-stack-for-outsourced-firms
- Tally scale: https://tallysolutions.com/business-guides/why-businesses-trust-tallyprime/ , https://tipl.tallysolutions.com/about-us/

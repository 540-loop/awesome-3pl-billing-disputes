# Awesome 3PL Billing Disputes & Invoice Auditing [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

A curated, vendor-neutral reference for ecommerce finance, operations, and supply chain teams auditing third-party logistics (3PL) fulfillment invoices: **published provider dispute deadlines**, **common overcharge formulas**, **copy-paste dispute letter & credit-tracking templates**, **open-source invoice sanity scripts**, and **an objective comparison of audit tools**.

> **Why dispute deadlines matter:** Many 3PL contracts waive billing disputes if not filed in writing within **14 to 45 days**—or before the invoice payment due date—even when the arithmetic or contracted rate is demonstrably wrong.

---

## Contents

- [Published 3PL Dispute Windows (18 Providers)](#published-3pl-dispute-windows-18-providers)
- [Free Templates & Open-Source Scripts](#free-templates--open-source-scripts)
- [10 Common 3PL Overcharge Formulas](#10-common-3pl-overcharge-formulas)
- [Curated Deep-Dive Guides](#curated-deep-dive-guides)
- [7 Real-World Billing Failure Patterns](#7-real-world-billing-failure-patterns)
- [3PL Invoice Audit Software & Calculators](#3pl-invoice-audit-software--calculators)
- [Public MCP Server (AI Assistants)](#public-mcp-server-ai-assistants)
- [Contributing](#contributing)

---

## Published 3PL Dispute Windows (18 Providers)

Compiled from public Terms of Service, Help Center documentation, and published billing policies (checked November 2026). Full downloadable dataset: [`data/3pl-dispute-windows.csv`](data/3pl-dispute-windows.csv).

| Provider | Published Invoice Dispute Window | Other Claim Clocks & Key Billing Rules | Detailed Playbook |
| :--- | :--- | :--- | :--- |
| **Bigblue (UK)** | **6 weeks** from invoice issue (written notice with reason) | Invoice deemed accepted after 6 weeks; undisputed amount stays payable. | [Bigblue audit guide](https://vectornest.space/en/3pl/bigblue-uk) |
| **byrd** | Not published (contract governs) | Visible loss/damage at delivery; hidden loss/damage **3 days**; Art. 6 storage ratio escalators. | [byrd audit guide](https://vectornest.space/en/3pl/byrd) |
| **DCL Logistics** | Not published (pay-first review) | Pay rest of invoice in full during review; unpaid balance can suspend shipping. | [DCL audit guide](https://vectornest.space/en/3pl/dcl-logistics) |
| **Flexport (Deliverr)** | Due on creation; wrong-DIM refunds limited to **last 30 days** | Order claims close 30 days after promised delivery (35 days Nov 15–Jan 15); $5,000/mo min. | [Flexport audit guide](https://vectornest.space/en/3pl/flexport-deliverr) |
| **Fulfillment.com** | Not published (website terms only; contract governs) | Published promises: no Q4 storage premium and no long-term storage penalty. | [FDC audit guide](https://vectornest.space/en/3pl/fulfillment-com) |
| **Fulfyld** | Not published in public terms | Carrier damage **3 days**; non-shipment claims **5 days** (Sec 4.6); SLA **30 days**. | [Fulfyld audit guide](https://vectornest.space/en/3pl/fulfyld) |
| **Hive** | Not published; errors `< 2%` roll onto next bill (Cl. 10.1) | Lost parcels **20 business days**; damaged/wrong items **4 calendar days**; auto-debit 7 days. | [Hive audit guide](https://vectornest.space/en/3pl/hive) |
| **Huboo** | Promptly on presentation (Cl. 5.10; ~3-day target reply) | Lost/damaged notice **10 business days**; weekly direct debit in 7 days, no set-off. | [Huboo audit guide](https://vectornest.space/en/3pl/huboo) |
| **J&J Global Fulfilment** | Pay in full with no set-off; query via compensation policy | Other claims within **14 days** of learning (max **90 days**); verify Jan CPI & Cl. 5 uplifts. | [J&J audit guide](https://vectornest.space/en/3pl/jj-global-fulfilment) |
| **Quiet Logistics** | Website offline (contract governs) | Disbanding reported Jan 2026 (Stord transition); audit final exit bills & open credits. | [Quiet audit guide](https://vectornest.space/en/3pl/quiet-logistics) |
| **Radial** | Not published (contract governs) | Fulfillment, storage, and returns governed strictly by signed rate exhibits. | [Radial audit guide](https://vectornest.space/en/3pl/radial) |
| **Red Stag Fulfillment** | Not published (contract governs) | Zero-shrinkage & SLA guarantees; check 2026 UPS/FedEx size thresholds (48"/96"/50 lb). | [Red Stag audit guide](https://vectornest.space/en/3pl/red-stag-fulfillment) |
| **Ryder E-commerce** | Not published (Account Preferences / contract sets it) | Fixed monthly, weekly carrier, month-end fulfillment billing cadence. | [Ryder audit guide](https://vectornest.space/en/3pl/ryder-whiplash) |
| **ShipBob** | Operational billing corrections within **90 days** | Inventory discrepancies within **48 hours** of delivery; up to 6 separate invoice files. | [ShipBob audit guide](https://vectornest.space/en/3pl/shipbob) |
| **ShipHero** | Not published | Custom per-order quotes; check additional unit picks and custom packaging charges. | [ShipHero audit guide](https://vectornest.space/en/3pl/shiphero) |
| **ShipMonk** | No deadline published (email specific lines to support) | Daily accrual billed twice-monthly; 10 PM daily storage snapshots; review Period Adjustments. | [ShipMonk audit guide](https://vectornest.space/en/3pl/shipmonk) |
| **Simpl Fulfillment** | **30 days** from invoice issue in writing (Sec 5C; waived after) | Disputed invoices accrue no late fees while under review (Sec 3B). | [Simpl audit guide](https://vectornest.space/en/3pl/simpl-fulfillment) |
| **Stord** | **Before invoice due date** in writing with evidence (Sec 4.7) | Lost/damaged goods **60 days**; price increases deemed accepted after **30 days**. | [Stord audit guide](https://vectornest.space/en/3pl/stord) |

---

## Free Templates & Open-Source Scripts

- **Formal Billing Dispute Notice ([`templates/billing-dispute-letter.md`](templates/billing-dispute-letter.md))**: Line-item table, verbatim contract clause citation block, and full-pay vs. short-pay language options.
- **Promised Credit Ledger ([`templates/promised-credit-tracker.csv`](templates/promised-credit-tracker.csv))**: Spreadsheet tracker to ensure credits promised over email or support tickets actually appear on subsequent invoices.
- **Zero-Dependency CSV Sanity Check ([`scripts/invoice_math_check.py`](scripts/invoice_math_check.py))**: Flags line-item arithmetic mismatches (`billed > qty × rate + $0.01`) and same-order duplicate fee rows on any CSV export:
  ```bash
  python3 scripts/invoice_math_check.py scripts/sample-invoice.csv
  ```

---

## 10 Common 3PL Overcharge Formulas

1. **Line-Item Math Variance:** `billed_amount > round(quantity * unit_rate, 2) + 0.01`
2. **Legacy Rate Card Application:** `effective_unit_rate = billed_amount / quantity > contracted_rate` (especially after rate amendments or secondary brand additions)
3. **Duplicate Order Fulfillment:** Same `(order_id, fee_type)` billed twice on one invoice or re-billed across overlapping bi-weekly invoices
4. **Incorrect DIM Weight Divisor:** `dim_weight = ceil((L * W * H) / divisor)` using `139` when contract stipulates `166`, `194`, or `250`
5. **Monthly Minimum Double-Count:** Top-up billed when eligible activity exceeds minimum, or billed as full shortfall plus partial activity instead of `(minimum - eligible_spend)`
6. **Out-of-Window Peak Surcharges:** Peak rates applied to shipments outside contracted peak dates
7. **Uncontracted / Undefined Accessorials:** Catch-all fees (`Misc`, `Admin`, `URO`, `Account Management`) absent from the signed rate exhibit
8. **Missing Free Allowances:** Storage or receiving billed without subtracting free monthly pallets/hours/SKU slots granted in the quote
9. **Missing Volume Tier Discounts:** Order volume crossing a lower pick/pack tier without tier step-down applied
10. **Phantom Storage Inventory:** Storage units billed above actual warehouse snapshots (e.g., pallets or bins already exited)

---

## Curated Deep-Dive Guides

Short, high-signal reading list covering contract conversion, line verification, carrier rules, and dispute escalation:

### Contracts & Rate Architecture
- [How to Turn a 3PL Quote into a Rate Card](https://vectornest.space/en/guides/quote-to-rate-card) — Converting sales quotes into auditable unit rates, tiers, minimums, and exclusions.
- [How 3PL Pricing Works: The Rate Card, Fee by Fee](https://vectornest.space/en/guides/how-3pl-pricing-works-rate-card) — Complete breakdown from receiving and storage to pick/pack and returns.
- [3PL Accessorial Fees: 40+ Warehouse Charges Explained](https://vectornest.space/en/guides/3pl-accessorial-fees-list) — Triggers, billing bases, and validation proof for 40+ common warehouse accessorials.
- [3PL Monthly Minimums & Ramp Periods](https://vectornest.space/en/guides/3pl-monthly-minimums) — What counts toward minimums and how top-up math goes wrong.
- [Price Escalators, CPI Clauses & Carrier GRIs](https://vectornest.space/en/guides/3pl-price-escalators-cpi-clauses) — Auditing annual CPI increases and pass-through carrier rate hikes.

### Invoice Verification & Carrier Rules
- [The 15 Checks of a Complete 3PL Invoice Audit](https://vectornest.space/en/guides/what-is-a-3pl-invoice-audit) — Grouping invoice-only, contract-level, and order-export reconciliation checks.
- [Seven 3PL Billing Errors Visible on the Invoice Alone](https://vectornest.space/en/guides/billing-errors-from-the-invoice) — Catching duplicates, spikes, and math errors even before pulling a contract.
- [Reconciling Billed Orders to Shipped Store Orders](https://vectornest.space/en/guides/reconcile-3pl-billed-orders-to-shipped-orders) — Handling canceled orders, split shipments, and billing cutoffs.
- [DIM Weight Formula & Audit Guide](https://vectornest.space/en/guides/dim-weight-audit) — Detecting oversized carton defaults and wrong dimensional divisors across UPS, FedEx, and USPS.
- [25 Common 3PL Billing Errors and How to Spot Each](https://vectornest.space/en/guides/3pl-billing-errors) — Comprehensive diagnostic checklist for monthly AP review.

### Filing Disputes & Recovering Credits
- [How Long Do You Have to Dispute a 3PL Invoice?](https://vectornest.space/en/guides/3pl-dispute-windows) — When contractual clocks start ticking and what qualifies as timely written notice.
- [Short-Pay or Pay in Full During a Dispute?](https://vectornest.space/en/guides/short-pay-disputed-3pl-invoice) — Weighing no-set-off clauses against cash-flow protection.
- [How to Dispute a 3PL Invoice: Step-by-Step Process](https://vectornest.space/en/guides/how-to-dispute-a-3pl-invoice) — Structuring evidence packs and keeping disputes factual.
- [Tracking Promised Credits & Escalating Stalled Claims](https://vectornest.space/en/guides/track-3pl-disputes-and-credits) — Closing the loop between credit promises and future invoice line reductions.

---

## 7 Real-World Billing Failure Patterns

Real-world failure mechanics documented across multi-brand, parcel, and enterprise warehouse audits ([full breakdowns](https://vectornest.space/en/results)):

1. **Outdated Rate Cards After Amendment (`$68.5K` overcharged):** Secondary storefront left on legacy rates for 5 cycles while total-math still balanced.
2. **Low-Dollar Per-Parcel Surcharge Creep (`$19,420` across `4,414` parcels):** Repeated `$4.40` handling fee invisible to 10-order spot checks.
3. **Unapplied Contracted DIM Divisor (`~4,300` packages misrated):** Negotiated divisor never configured in WMS shipping export.
4. **Re-Issued & Duplicate Invoices (`$38.4K`):** Overlapping billing periods charging the same orders twice.
5. **Bundled Summary Line Items:** Single opaque line masking unverified accessorials without backup CSV detail.
6. **1-lb Weight Rounding & Weekly Invoice Load:** High weekly invoice cadence overwhelming manual AP teams.
7. **Unfiled Credit Backlogs (`$640K` identified, `$0` recovered):** Findings left unsubmitted past contractual dispute windows.

---

## 3PL Invoice Audit Software & Calculators

### Free Standalone Calculators (No Login Required)
- [3PL DIM Weight Calculator](https://vectornest.space/en/tools/dim-weight) — Imperial/metric dimensional & billable weight across FedEx, UPS, USPS, DHL, or custom divisors.
- [3PL Cost-Per-Order Calculator](https://vectornest.space/en/tools/cost-per-order) — Breaks down handling, storage, postage, and returns per shipped order.
- [20-Step 3PL Audit Checklist](https://vectornest.space/en/tools/audit-checklist) — Interactive AP checklist with CSV export.
- [Invoice Quick Check](https://vectornest.space/en/tools/quick-check) — Automated check for duplicates, arithmetic errors, new fees, and spikes from CSV/PDF invoice files.

### Published 3PL Audit Services Landscape
Fact-checked summary of published pricing and workflows (see [full side-by-side comparison](https://vectornest.space/en/guides/3pl-invoice-audit-services-compared) and [2026 published 3PL rates](https://vectornest.space/en/guides/3pl-published-prices-2026)):

| Service | Published Pricing | Fee Share | Input / Integration | Best Fit |
| :--- | :--- | :--- | :--- | :--- |
| **Feeproof** | Free latest invoice; **$59 / $149 / $299** per mo (launch prices) | 0% | CSV/PDF files + contract (no logins) | Brands wanting 15 deterministic contract + order checks & dispute letters |
| **ThreeTracks** | **$150 / $300 / $500** per mo (first month free) | 0% | Files + direct carrier invoices | Brands wanting human-verified dispute sheets (~5 business days) |
| **WareAudit** | **$149 / $299 / $599** per mo (3 invoices free) | 0% | ShipBob/ShipHero API or CSV | ShipBob/ShipHero users wanting optional managed dispute drafting |
| **SpendVerify** | **$99/mo + 20% of credits** (capped at $499/mo) | 20% (capped) | Contract + invoice files | Lower monthly base if recovery volume is low |
| **Implentio** | **From $1,000/mo** ($0 setup) | 0% | API/BI integrations (weeks to onboard) | High-volume enterprises combining parcel + warehouse optimization |
| **FreightOptics** | Custom quote (subscription / transactional / gain share) | Optional | API / EDI / SFTP | Enterprise finance teams uniting freight, parcel, and 3PL in one BI suite |
| **billsharp** | Custom project fee (2x ROI guarantee) | Custom | Discovery call + NDA (3–6 mo projects) | Teams preferring a done-for-you consulting engagement (~17 days) |

*(Parcel-only contingency tools such as LateShipment or Refund Retriever focus on UPS/FedEx late-delivery refunds for 25%–50% of recovered claims and do not audit warehouse pick/pack, storage, URO, or minimum spend fees — see [3PL audit vs. parcel audit](https://vectornest.space/en/guides/3pl-audit-vs-parcel-audit).)*

---

## Public MCP Server (AI Assistants)

Connect Claude Desktop, Cursor, Windsurf, or any Model Context Protocol (MCP) client directly to the live read-only 3PL billing dataset and deterministic calculators—no API key or login required.

- **Official MCP Registry:** `space.vectornest/feeproof`
- **Streamable HTTP Endpoint:** `https://vectornest.space/api/mcp`
- **Documentation & Copyable Snippets:** [vectornest.space/en/mcp](https://vectornest.space/en/mcp)

```json
{
  "mcpServers": {
    "feeproof": {
      "url": "https://vectornest.space/api/mcp"
    }
  }
}
```

Available unauthenticated tools:
- `list_3pl_providers` — Search all 18 3PL dispute clocks and billing summaries (`en` / `zh`).
- `get_3pl_provider_guide` — Fetch full published rate tables, checks, and fee playbook links for a provider.
- `search_3pl_fee_playbooks` — Query 18 x 10 accessorial fee audit formulas, contract defenses, and evidence checklists.
- `compare_3pl_providers` — Compare 12 curated 3PL pairs side by side across cadence, minimums, storage, and clocks.
- `calculate_dim_weight` — Compute dimensional and rounded billable weight using carrier or contract divisors.
- `quick_check_3pl_invoice` — Run deterministic invoice checks (`R1`, `R3`, `MATH`, `R13`) on known CSV/PDF layouts without storing files.

---

## Contributing

Found a newly updated Terms of Service URL or an omitted 3PL dispute clock? Pull requests are welcome—see [`CONTRIBUTING.md`](CONTRIBUTING.md).

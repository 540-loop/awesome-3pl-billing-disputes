# Contributing

Contributions from ecommerce finance, operations, and supply chain teams are welcome!

## What to submit

- **Updated 3PL Terms & Dispute Windows**: If a 3PL publishes a new Terms of Service, Help Center article, or updated claim deadline, submit a PR updating `data/3pl-dispute-windows.csv` and the table in `README.md` with a direct link to the provider's official source page.
- **Additional Audit Scripts or Formulas**: Small, zero-dependency utilities (e.g., dimensional-weight checks, carrier GRI calculators, or WMS export normalizers) for `scripts/`.
- **Sanitized Dispute Templates**: Practical correspondence templates for carrier damage claims, URO penalty waivers, or minimum-spend shortfall disputes.

## Guidelines

1. Cite official public sources (provider Terms of Service, Help Center, or SEC/press filings) for every policy update.
2. Never commit real merchant invoices, PII, tracking numbers, or confidential custom rate cards.
3. Keep tool comparisons factual and based only on published pricing and capabilities.

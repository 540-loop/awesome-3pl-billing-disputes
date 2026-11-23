# Formal 3PL Billing Dispute Notice Template

Use this template to dispute overcharges cleanly in writing before your contract's dispute clock expires. Replace bracketed placeholders `[...]` with exact line IDs and clause citations from your executed agreement.

---

**Subject:** Formal Billing Dispute: Invoice `[INVOICE_NUMBER]` (`[BILLING_PERIOD]`) — `[BRAND_NAME]`

Dear `[3PL_ACCOUNT_MANAGER / BILLING_TEAM]`,

We are submitting a formal billing dispute for **Invoice `[INVOICE_NUMBER]`** dated **`[INVOICE_DATE]`** (total billed: `$[INVOICE_TOTAL]`), pursuant to Section `[DISPUTE_CLAUSE_SECTION]` of our fulfillment agreement dated `[CONTRACT_DATE]`.

Upon line-level reconciliation against our signed rate schedule and store shipment records, we identified the following discrepancies totaling **`$[TOTAL_DISPUTED_AMOUNT]`**:

## Summary of Disputed Line Items

| # | Invoice Line ID | Order / SKU / Ref | Fee Description | Billed | Expected (Per Contract) | Overcharge | Contract Reference & Evidence |
| :--- | :--- | :--- | :--- | ---: | ---: | ---: | :--- |
| 1 | `[LINE_ID_1]` | `[ORDER_ID]` | `[FEE_NAME]` | `$[BILLED_1]` | `$[EXPECTED_1]` | `$[DIFF_1]` | Duplicate charge for Order `[ORDER_ID]` already billed on line `[PRIOR_LINE_ID]` |
| 2 | `[LINE_ID_2]` | `[SKU_OR_GROUP]` | `[FEE_NAME]` | `$[BILLED_2]` | `$[EXPECTED_2]` | `$[DIFF_2]` | Rate billed `$[RATE_BILLED]` exceeds contracted `$[RATE_CONTRACT]` (Exhibit `[X]`: "`[EXACT_QUOTE]`") |
| 3 | `[LINE_ID_3]` | — | `[FEE_NAME]` | `$[BILLED_3]` | `$0.00` | `$[DIFF_3]` | Arithmetic mismatch: `[QTY]` units × `$[RATE]` = `$[EXPECTED_CALC]`, billed `$[BILLED_3]` |

## Supporting Calculation & Documentation

1. **Duplicate Charges (`$[SUBTOTAL_DUP]`):** Attached export highlights identical `(order_id, fee_type)` entries across lines `[LINE_IDs]`.
2. **Contract Rate Variance (`$[SUBTOTAL_RATE]`):** Signed rate card Exhibit `[X]`, Section `[Y]` states: *"[VERBATIM CONTRACT TEXT]"*.
3. **Unapplied / Expired Promised Credits (`$[SUBTOTAL_CREDITS]`):** Credit memo `[CREDIT_REF]` promised on `[PROMISE_DATE]` has not yet appeared on subsequent invoices.

## Payment & Credit Request

- **Total Credit Requested:** `$[TOTAL_DISPUTED_AMOUNT]`
- **Payment Status *(choose based on your contract terms)*:**
  - *Option A (if contract requires pay-in-full / no set-off):* Per Section `[PAYMENT_SECTION]`, we are remitting the invoice balance while this dispute is under review and request an itemized credit memo of `$[TOTAL_DISPUTED_AMOUNT]` on the next billing cycle.
  - *Option B (if contract permits withholding disputed items):* Per Section `[PAYMENT_SECTION]`, we are paying the undisputed balance of `$[NET_PAYABLE]` and holding `$[TOTAL_DISPUTED_AMOUNT]` pending credit memo issuance.

Please confirm receipt within **2 business days** and issue an itemized credit memo or supporting documentation within **10 business days**.

Sincerely,

`[YOUR_NAME]`  
`[YOUR_TITLE]`, `[BRAND_NAME]`  
`[EMAIL]`

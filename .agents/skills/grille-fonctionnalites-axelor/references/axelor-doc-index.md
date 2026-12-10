# Local Axelor documentation router

Use the user-supplied corpus root if given; otherwise use the bundled `axelor-docs/` directory next to this router. Each branch has its own `page-inventory.tsv` and page folders. Use the bundled `10.0/` snapshot by default, or the branch explicitly supplied by the user. The 10.0 snapshot was exported from the unversioned current documentation URLs; those URLs may later point to a newer version. Use documentation and `demo08` as complementary sources; do not lower confidence or add a version-continuity check solely because of source version. Cite sources accurately and qualify actual contradictions. If no applicable local page exists, use Lookup, not the web.

Search only the relevant directories first. Paths below are relative to the selected branch. For the English corpus, always start with English Axelor product terms even if the requirements are in French. Preserve exact acronyms, identifiers, and product names. Open matching pages and read the relevant section; a title or text-search hit is not evidence.

If the workspace helper is available, run `python Work_data/scripts/search-axelor-docs.py .agents/skills/grille-fonctionnalites-axelor/references/axelor-docs/10.0 "stock reservation sale order confirmation" --scope aos/sales --scope aos/stock --scope aos/supplychain` (adjust the branch and scopes). It returns ranked passages with source URLs and local line numbers. The helper needs only Python. If unavailable, search the local files by keyword.

| Business area | Start in | Search terms |
|---|---|---|
| Customers, contacts, opportunities | `aos/base/`, `aos/crm/`, `aos/marketing/` | partner, lead, opportunity, duplicate, campaign |
| Quotes, orders, pricing | `aos/sales/`, `aos/base/` | quotation, sale order, price list, discount |
| Procurement, delivery, reservation, replenishment | `aos/purchases/`, `aos/stock/`, `aos/supplychain/` | purchase order, stock move, reservation, MRP |
| Contracts, recurring services, customer equipment | `aos/contracts/`, `aos/intervention/`, `aos/parc-client/` | contract, consumption, batch, intervention, equipment |
| Invoices, payments, accounting, cash | `aos/invoicing/`, `aos/accounting/`, `aos/treasury/` | invoice, payment, reconciliation, cash forecast |
| Manufacturing and quality | `aos/production/`, `aos/quality/`, `aos/supplychain/` | bill of materials, manufacturing order, routing, quality control |
| Permissions, privacy, administration | `aos/admin/`, `aos/rgpd/`, `aos/base/` | permissions, role, audit, consent |
| Mobile or Enterprise features | `aom/`, `enterprise/`, `category/` | offline, synchronization, connector, module name |

For a cross-module workflow, search both sides (e.g. sales + stock for quote-to-order reservation). If the route is unclear, search the branch inventory by title or path, then search the local body text. The table is a routing aid, not a feature list. Before concluding that no relevant local page was found for a material need, try at least two distinct English queries: one using the business outcome and one using Axelor terminology, a synonym, or the likely setting/action. If both miss, widen to an adjacent module or the full branch inventory. Record the search as inconclusive, not as evidence that the feature is absent; proceed to Lookup. Cite the official URL stored in the local page, not the router or inventory.

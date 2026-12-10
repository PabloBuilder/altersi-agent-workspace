Source: https://docs.axelor.com/aos/en/aos/purchases/internal-purchase-requests

Version: 10.0

Retrieved: 2026-12-08

# Internal Purchase Request

## Create an internal purchase request

An internal purchase request can be made from the menu Purchases → Internal Purchase Requests.

On the internal purchase request form, you will find:

1. By default, the stock location and the company are automatically filled in.
2. It is possible to select a product from the repository or request a new non-existent product by indicating the product label. Click on +New to add a purchase request line.
3. Determine the unit of the product and its quantity.
4. Determine the stock location which will be retrieved in the quotation.
5. Define the desired supplier.
6. **Request** : once you have entered the necessary information, you can make a request by clicking the “Request” button. The request changes to “Requested” status. The Requester field is automatically filled in by the user who initiated the request.
7. In the “Requested” status, you still have the possibility to modify your purchase request lines.
8. **Accept**: subsequently, the responsible person must accept your request by clicking the “Accept” button.
9. Once the request is accepted, you can create a quotation from this internal purchase request. The Validator field is automatically filled in by the user who accepted the request.

info

**Request**: changes to “Requested” status to ask for validation of your request.

**Cancel**: changes to “Canceled” status (it is possible to cancel in the following statuses).

**Accept** : changes to "Accepted" status.

1.1. Access : Purchases → Internal Purchase Requests.

![1.1. Access : Purchases → Internal Purchase Requests.](https://docs.axelor.com/aos/en/img/en/version-8.5/purchasesEN/internal-purchaseEN/01InternalPurchaseRequest.png)

## Generate a supplier quotation from an internal purchase request

Only requests in “Accepted” status that are not yet linked to a purchase order can be processed. Each supplier quotation is created for the supplier of the request or, failing that, for the supplier chosen in the wizard described below.

### From a request form

In “Accepted” status, click the **Generate purchase order** button. A supplier quotation is created for the request and for the supplier entered in the **Supplier** field of the request (this field must be filled in). The button disappears as soon as the request is linked to an order, and the **Follow-up** panel of the form shows the order, its status and its receipt state.

### From the list of requests

You can also process several requests at once with the **Generate PO** button in the toolbar of the purchase requests list view:

1. Select the purchase requests to be processed.
2. Click the **Generate PO** button. The **Generate PO** window opens.
3. Choose how the quotations to generate are grouped:

   * with no box checked, one quotation is created per request;
   * **Group by supplier**: one quotation is created per supplier (and, with the Supply Chain app, per stock location). Lines of the same product in the same unit are added up on a single quotation line;
   * **Group by product**: one quotation is created per product and per company (and, with the Supply Chain app, per stock location), with the lines of this product from all the selected requests. Quantities in the same unit are added up. Lines for new products are grouped by product title. This option takes precedence over **Group by supplier**.
4. **Supplier**: this field appears, and becomes required, when at least one of the selected requests has no supplier or when **Group by product** is checked. The chosen supplier is used for requests without a supplier. With **Group by product**, the quotation for a product is created for the common supplier of the requests concerned and, if these requests have different suppliers or none, for the supplier chosen in the wizard.
5. Click the **Generate PO** button of the window. The supplier quotations created are displayed in a new tab. Requests that are not in “Accepted” status or that are already linked to an order are skipped, and a message lists them.

Generate PO window opened from the internal purchase requests list: Group by supplier and Group by product boxes, and Supplier field.

![Generate PO window opened from the internal purchase requests list: Group by supplier and Group by product boxes, and Supplier field.](https://docs.axelor.com/aos/en/img/en/version-9.2/purchases/purchase-request-generate-po-wizard.png)

In the lines table of the request, the **Purchase order** column shows the quotation or order generated for each line. With **Group by product**, the lines of a single request can therefore be spread over several quotations.

### Switch to “Purchased” status

The request automatically switches to “Purchased” status when all the purchase orders linked to it are validated. If a linked order is canceled, the request is no longer linked to this order and, if it was in “Purchased” status, it returns to “Accepted” status: you can then generate a new quotation.

1.1. Access : Purchases → Internal Purchase Requests → click on Generate PO button in the view list in order to generate a supplier quotation.

![1.1. Access : Purchases → Internal Purchase Requests → click on Generate PO button in the view list in order to generate a supplier quotation.](https://docs.axelor.com/aos/en/img/en/version-8.5/purchasesEN/internal-purchaseEN/02GeneratePO.png)

## Workflow of an internal purchase request

**In the “Requested” status**

1. Enter a requester in the associated field.
2. You have the option to accept / refuse / cancel the request.
3. You have the option to modify the content of the purchase request lines.

**In the “Accepted” status**

1. You have the option to generate the supplier quotation or cancel the request.

**In the “Purchased” status**

1. The request switches to this status automatically, when the purchase orders linked to it are validated.

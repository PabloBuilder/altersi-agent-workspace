Source: https://docs.axelor.com/aos/en/enterprise/yousign/

Version: 10.0

Retrieved: 2026-12-08

# Yousign

### Create a signature account

**Access**: Electronic signature → Configurations → Signature accounts

1. Create a new signature account and fill in the required information.
2. **Type**: select Yousign.
3. **Name**: give it a name.
4. **Base URL**: enter the base URL.
5. **API key**: enter the API key you retrieved from the SIREN API website.

**Access**: Electronic signature → Configuration → Signature accounts → Signature request statuses.

In the signature request statuses, create and modify different statuses. For example, you can have 9 different statuses, ranging from Draft to Approved/Rejected.

### Signature request settings

**Access**: Electronic signature → Configuration → Signature accounts → Signature request settings

1. **Signature account**: in the “Other” box on your right, enter the signature account that you configured beforehand.
2. **Name**: give it a name.
3. **Meta-model**: write a meta-model. For example, EmploymentContract.
4. **Name template**: write a name template. For example, employment contract signature request $employee.name$
5. **Email subject template**: select the email subject template.
6. **Document settings**: here you can add and configure a new document. In the pop-up window, configure the signature request document.

* **Name template**: enter the name template.
* **Document type**: enter the document type, for example, the signable document.

7. **Signers settings**: the “Signers settings” pop-up window will open. Configure the fields.

* **Name**: enter a name.
* **Signer partner getter script**: enter the signer partner retrieval script.
* **Sequence**: enter the sequence.

### Signing a contract with Yousign

**Access**: HR → Employees management → Employment contracts

In the example, the contract has two signatories, the employee and the employer.

1. Open the relevant employment contract file.
2. **Create a signature request**: click on the button at the top.
3. **Signature request**: the new “Signature request” window will open. Here, add the necessary documents.

* **Documents**: add a document. For example, a contract.
* **Signers**: select signers.

4. **Send signature request**: click on the button to send the request.
5. **Activate signature request**: click on the button to activate the signature request.
6. **In progress**: the status will change to “In progress.”

Next, open the Yousign application.

1. **Access document**: you will receive an email from Yousign. Click on the “Access document” button to access the document.
2. In the application, you will see that a document has been sent. Fill in the information.
3. **It’s signed - Download the document**: once the document has been processed, you can download it by clicking on the “Download the document” button.
4. Return to AOS, on the “Signature request” page.
5. **Synchronize signature request**: click on the “Synchronize signature request” button.
6. **Signed**: in the Signatories table, the signatory status will change from Initiated to **Signed** and **Notified**. In order for the second signatory to change to “Signed” status, they will need to sign via Yousign.
7. **Access document**: you will receive an email from Yousign. Click on the “Access document” button.
8. **Swipe or hold Enter to sign**: swipe the button or press Enter to confirm the signature.
9. **Signature request**: return to the Signature request page and refresh the page. You will see that the second signer has changed to “Signed” status.
10. **Documents**: click on the contract in the Documents table.

* **Signed metafile**: In the Documents window, you will find a signed metafile with a link. Click on the link. The signed document PDF will be displayed.

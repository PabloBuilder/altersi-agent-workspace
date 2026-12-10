Source: https://docs.axelor.com/aos/en/aos/documents/documents

Version: 10.0

Retrieved: 2026-12-08

# Document management

**Access**: Application Config → Apps Management → Base, configure → **Documents** option, enabled by default (Configuration tab, General configurations section).

The Documents entry menu will then appear on the left.

Manage documents in the Axelor solution by uploading files. You can upload files by clicking on the paperclip icon on a form. Clicking on the paperclip icon opens the Attachments window.

1.1. Access : Application Config → Apps Management → Base, configure → Enable the Documents option (Configuration tab, General configurations section)..

![1.1. Access : Application Config → Apps Management → Base, configure → Enable the Documents option (Configuration tab, General configurations section)..](https://docs.axelor.com/aos/en/img/en/version-8.0/base/docs/01Enable_docs_v8.PNG)

### Upload Files

As an example, on a sale quote, click on the paperclip icon.

The Attachments window will open. In this window, you can attach files to the quote. Simply drag and drop the files. You can also upload files by clicking on the small triangle next to the New button and selecting the File upload action from the dropdown menu.

1.1. Click on the paperclip icon to open the Attachments window.

![1.1. Click on the paperclip icon to open the Attachments window.](https://docs.axelor.com/aos/en/img/en/version-8.0/base/docs/02Paperclip_icon.PNG)



1.2. Click on the paperclip icon to open the Attachments window. In this window, you can attach files to the quote. Simply drag and drop the files. You can also upload files by clicking on the small triangle button next to the New button and selecting the File upload action from the dropdown menu

![1.2. Click on the paperclip icon to open the Attachments window. In this window, you can attach files to the quote. Simply drag and drop the files. You can also upload files by clicking on the small triangle button next to the New button and selecting the File upload action from the dropdown menu](https://docs.axelor.com/aos/en/img/en/version-8.0/base/docs/03Attachments.PNG)

### Create Files

1. New folder: in the Attachments window, you can create a new folder either by clicking directly on the New button or by clicking on the small triangle and selecting the Folder button from the dropdown menu that appears. You are then prompted to enter a folder name.
2. New file: in the Attachments window, you can create a new file by clicking on the small triangle next to the New button and selecting the Document button from the dropdown menu that appears. You are then prompted to enter a file name. It is then possible to open the document in a new tab to fill it out and save it.

### View Existing Files

Files linked to a record can be directly viewed from its form view. It is also possible to navigate from the general hierarchy to access all documents:

**Access**: Documents → All Documents.

1. Open All Documents.
2. In the Home column there are folders corresponding to each object type that has attachments, named after the model in plural form; each one contains one subfolder per record. For example, click on the Invoices folder to view the files attached to invoices.
3. You can view a file by double-clicking on it. You can then download it using the Download button in the toolbar of the new viewing window. You can also download a file or an entire folder from the main view of all files by clicking on the Download icon at the end of each line.
4. It is also possible to edit the document title by clicking on the pencil icon - Edit.
5. By clicking on the triangle button, you can: refresh/delete/duplicate the document and view its last modification.
6. In All Documents, click on the three-dot icon. Several actions appear:

* **Rename**: to rename files.
* **Permission**: to share a folder or a file with a user or a group. The user can access it even without any other right on documents.
* **Attached to**: to view the record associated with the selected file.
* **Download** : to download current file.
* **Delete**: to delete the selected file or folder.

1.1. Access all existing files in the All Files menu. Access: Documents → All Documents.

![1.1. Access all existing files in the All Files menu. Access: Documents → All Documents.](https://docs.axelor.com/aos/en/img/en/version-8.0/base/docs/04All_docs_v8.PNG)

### Add a Tag

Tags allow grouping and marking documents and facilitate their search when the user is in the document management hierarchy.

1. Once you have opened a file from the "All Files" menu, on the "Document" page, you will see that this file has a tag.
2. If the tag does not exist, you can create it directly on the document in the "Tag" field by clicking on the field and then on "+Create".
3. It is also possible to create a tag from the "Tags" menu (Access: Documents → Configuration → Tags).
4. In the tag creation window, enter the code, name, and style of the tag.

1.1. On the Document page, if the tag does not exist, you can create it directly on the document in the Tag field. Click on the field and then on +Create. It is also possible to create a tag from the Tags menu (Access: Documents → Configuration → Tags).

![1.1. On the Document page, if the tag does not exist, you can create it directly on the document in the Tag field. Click on the field and then on +Create. It is also possible to create a tag from the Tags menu (Access: Documents → Configuration → Tags).](https://docs.axelor.com/aos/en/img/en/version-8.0/base/docs/05Tags.PNG)

## Required documents

**Access**: Documents › Required documents

This menu is available when the Quality app is installed. It tracks the documents required for a sale order or for a project (material certificate, quality assurance plan, inspection report, etc.), with their file, their status and their successive versions.

### Required document form

* **Name**: title of the document.
* **Type**: **Sale order** or **Project**. Depending on the type, select the **Sale order** or the **Project** concerned; changing the type empties the other field.
* **Comment**: details on the expected document.
* **Related to** (right panel): links the document to a product, a purchase order or a manufacturing order.
* **File**: upload the document file. The file is stored in the document management and a preview is displayed below the field.

When it is saved, the document receives a number from the “Required document” sequence (**Application Config › General data › Sequences**, RD prefix by default). This sequence must exist to save a required document. The header of the form shows this number followed by the version, for example “RD3 1”.

Required document with the Available status: Sale order type, related record, uploaded file with its preview and New version button.

![Required document with the Available status: Sale order type, related record, uploaded file with its preview and New version button.](https://docs.axelor.com/aos/en/img/en/version-9.2/documents/document-requis-fiche.png)

### Statuses and versions

A required document has one of the three following statuses:

* **Required**: the document is expected; this is the status at creation.
* **Available**: a file has been uploaded. The status changes to Available automatically when the file is uploaded.
* **Obsolete**: the document has been replaced by another version.

Only one version of a given document is active at a time: its **Active version ?** box is checked and a badge shows it at the top of the form.

* **New version** (on the active version): creates a copy of the document, without file, with the next version number and the Required status, then opens it. The original version changes to the Obsolete status and is no longer active. Upload the file of the new version to make it available.
* **Activate the version** (on a version that is not active): makes this version active again with the Available status; the version that was active until then changes to the Obsolete status.

### Required documents list

The list shows the status, the sale order or the project, the document number, the version, the Active version ? box, the name and the related record, starting with the most recent versions. Two predefined filters show the active versions with the Required or the Available status.

To retrieve files, select documents then click **Export selected files**: the files of the selected documents are downloaded in a ZIP archive. Documents without file are ignored; if none of the selected documents has a file, a message says so.

Documents › Required documents: document RD1 exists in version 1, obsolete, and in version 2, active with the Required status; RD3 is available.

![Documents › Required documents: document RD1 exists in version 1, obsolete, and in version 2, active with the Required status; RD3 is available.](https://docs.axelor.com/aos/en/img/en/version-9.2/documents/documents-requis-liste.png)

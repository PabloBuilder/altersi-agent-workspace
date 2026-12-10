Source: https://docs.axelor.com/aos/en/aos/sales/price-lists

Version: 10.0

Retrieved: 2026-12-08

# Sales price list

**Access** : Sales → Configuration → Price lists

The purpose of a price list is to define specific rates for a customer (e.g. discounts).

Price lists work the same way in the Sales and Purchases modules. Configuring a price list (application dates, Active box, "Hide discounts on printouts" option, general discount, price list content and lines) and historizing it are described on the [Supplier price list](https://docs.axelor.com/aos/en/aos/purchases/price-lists) page of the Purchases module.

## Specific features of sale price lists

1. The type is automatically set to "Sales", as this is a price list created in the Sales app.
2. **Non-negotiable price list**: if this box is ticked, you will not be able to make additional discounts on rates that have already been negotiated. It will not be possible to modify discounts at sale quotation/sale order level. This box only exists on sale price lists.

1.1. Access : Sales → Configuration → Price lists. Price list file.

![1.1. Access : Sales → Configuration → Price lists. Price list file.](https://docs.axelor.com/aos/en/img/en/version-8.0/sales/price_list/01price_list.PNG)

## Partner price list

**Access** : Sales → Configuration → Customer partner price lists

Several price lists can be grouped together in a third-party price list. The price list for third parties is the one that will be entered in the customer file.

### Configuration

1. Enter a name (for example, Apollo price list).
2. In the Price lists table, click on "Select".
3. Select a list to apply. Here you will find all the active price lists that have been created from the ‘Price list’ menu.
4. You can apply several price lists if necessary. This makes it possible to share different price lists between different third parties or between different types of third party.
5. Save the changes you have made.

1.1. Partner price list.

![1.1. Partner price list.](https://docs.axelor.com/aos/en/img/en/version-8.0/sales/price_list/03Partner_price_list.PNG)

### Price list on customer file

1. Once the price list has been created and applied, open a customer file.
2. On the customer file, click on the Customer tab.
3. Then select a price list in the "Sale price lists" field. Save.
4. Then, you can select discounted product from the price list when creating a sale quotation.

1.1 Find the parner price list on a customer file in the Customer tab. Click + to add a new price list for partners.

![1.1 Find the parner price list on a customer file in the Customer tab. Click + to add a new price list for partners.](https://docs.axelor.com/aos/en/img/en/version-8.0/sales/price_list/04Customertab.PNG)

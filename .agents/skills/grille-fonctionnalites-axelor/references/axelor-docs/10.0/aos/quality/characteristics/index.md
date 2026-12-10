Source: https://docs.axelor.com/aos/en/aos/quality/characteristics

Version: 10.0

Retrieved: 2026-12-08

# Quality: characteristics and compliance control

The “Characteristics” feature of the Quality module meets the requirements of companies that want to verify their batch compliance.

info

Before managing batches, remember to configure the characteristics.

note

The product characteristics configuration menus (product characteristics, characteristics types, characteristics properties) are located in **Application Config › Referential › Configuration**. They appear as soon as the Quality app is installed, without having to enable product safety. The Characteristics table of the product form is located in the **Quality** tab.

### Configure characteristics

Follow several steps:

1. Define product characteristics. **Access**: Application Config › Referential › Configuration › Product characteristics. You can have the following characteristics:

* Weight;
* Length;
* Color.

You will also be able to assign a minimum value / maximum value / expected value. In addition, you will be able to add a comment.

2. You can create your own characteristics. The types of characteristics are configured in the corresponding menu. **Access**: Application Config › Referential › Configuration › Characteristics types

info

There are three types of characteristics:

* Measurable values.
* List.
* Comment.

For example: you can create the following type: Characteristic - “Voltage” / Characteristic types - ‘Measurable’ / Unit - “Volts.”

**Access**: Quality → Configuration → Control plan characteristics

3. Open the product sheet (**Access**: Sales → Products and Services OR Application config → Referential → Products → Products). On the product sheet, in the Quality tab, you will find the Characteristics table. Associate the characteristics with the product in the table by clicking on **+**.

Define product characteristics. Access : Application Config › Referential › Configuration › Product characteristics. You can have the following characteristics: weight / length / color.

![Define product characteristics. Access : Application Config › Referential › Configuration › Product characteristics. You can have the following characteristics: weight / length / color.](https://docs.axelor.com/aos/en/img/en/version-8.5/qualityEN/compliancecontrol/01ENCaracProd.png)



On the product sheet, in the Quality tab, you will find the Characteristics table. Associate the characteristics with the product in the table by clicking on +.

![On the product sheet, in the Quality tab, you will find the Characteristics table. Associate the characteristics with the product in the table by clicking on +.](https://docs.axelor.com/aos/en/img/en/version-8.5/qualityEN/compliancecontrol/02ENSafety.png)



Product form, Quality tab: the Characteristics table lists the characteristics of the product with their min, max or expected values.

![Product form, Quality tab: the Characteristics table lists the characteristics of the product with their min, max or expected values.](https://docs.axelor.com/aos/en/img/en/version-9.2/quality/product-form-quality-tab-characteristics.png)

## Compliance control / Perform a control with a tracking number

**Access**: Stock management → Configuration → Tracking Numbers

Batches are managed with tracking numbers. One tracking number corresponds to one batch. A tracking number is automatically generated when a product is purchased/produced.

1. Open the tracking number file for the product you are interested in.
2. **Characteristics**: open the Characteristics tab.
3. **Conformity**: fill in the Conformity field.
4. **Add a complete control**: once you have clicked on this button, the Characteristics table will be filled in. All characteristics will be taken into account.

info

It is possible to add several controls.

**Conformity**: when one of the lines is not compliant, it will have a non-compliant status. You can confirm the compliance of a line manually.

5. **Add a characteristic control**: the “Product Characteristics” pop-up window will open. In this window, you will find all the characteristics that were assigned to the product and you can select the characteristics that interest you.
6. Consequently, the user who has to check the quality of the batch, will use the information on the characteristics on the Tracking Number sheet.
7. **Compliance**: when the user scans the tracking numbers, they will be able to check the compliance of the batch in the corresponding column.

Access : Stock management → Configuration → Tracking Numbers. Batches are managed with tracking numbers. One tracking number corresponds to one batch. A tracking number is automatically generated when a product is purchased/produced.

![Access : Stock management → Configuration → Tracking Numbers. Batches are managed with tracking numbers. One tracking number corresponds to one batch. A tracking number is automatically generated when a product is purchased/produced.](https://docs.axelor.com/aos/en/img/en/version-8.5/qualityEN/compliancecontrol/03TrackingnumberEN.png)

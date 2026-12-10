Source: https://docs.axelor.com/aos/en/8.4/aos/sales/configurator

Version: 8.4

Retrieved: 2026-12-08

# Sales configurators

## Introduction

The sales configurator is a Low Code / No Code product created by Axelor since version 5.4. Its main function is to allow users to customise a sales line according to a number of criteria, or to generate a product specific to a customer's needs. This application is mainly used in the following areas:

* Industry (for example, in metalworking: the customer can select a section, size, grade, etc.).
* Budget management (a single order for each customer).
* Tailor-made services (e.g. site services with labour time based on the size of the surface to be treated; painting, masonry, etc.).

The sales configurator offers functions similar to those that can be found and created manually in Excel, in instances when other Axelor functionalites are not enough.

For example, you want to carry out an audit at your customer's premises, but a lot of data affects the cost of services, namely :

* Number of days ;
* The qualifications of service provider (project manager, director, etc.) ;
* Expenses ;
* Hotel accommodations ;
* Transports fees.

It is possible to create lines for this type of situation using classic AOS functions, nevertheless it's advised to use the configurator for complex situations.

tip

Remember to activate the configurators in the Sales app.

### Activate configurators

1. **Access**: Application config → Apps management → Sales, configure → activate the "Enable business configurator" option.
2. Once this feature has been activated, a new menu "Configurators" will appear. **Access**: Sales → Configurations → Configurators. In this menu you will find :

**a.** Configurator creator (create a template).

**b.** Configurators (list of configurators generated from sale quotations). This gives you a complete history of all configurators.

1.1. Access: Application config → Apps management → Sales, configure → activate the “Enable business configurator” option.

![1.1. Access: Application config → Apps management → Sales, configure → activate the “Enable business configurator” option.](https://docs.axelor.com/aos/en/img/en/version-8.0/sales/configurator/01Enable_configurator.PNG)

## Create a configurator template

**Access** : Sales → Configurations → Configurators → Configurator creator

1. Give a name. For example, "Custom Audit".
2. Add attributes that will allow you to build your form view.
3. Add formulas that will allow you to customise the product.
4. **Generate product**: tick the "Generate the product" box if necessary.
5. **Activate**: click on this button to activate the configurator.
6. **Test this creator**: if you need to, you can also test it.

caution

**Generate product**: when on a sale quotation template, remember to tick the "Generate product" option if you want the configurator to generate a custom product. In this case, be careful in the Formula section, as some fields will be mandatory.

7. **Quantity**: when this requirement is applied, specify the batch quantity. In some cases, you will want to define the quantity per user, and you will not need to fill in this field. However, this field also allows you to define a default quantity.

1.1. Access : Sales → Configurations → Configurators → Configurator creator.

![1.1. Access : Sales → Configurations → Configurators → Configurator creator.](https://docs.axelor.com/aos/en/img/en/version-8.0/sales/configurator/02ConfigCreator.PNG)

## Managing attributes and formulas

The attributes in the Sales Configurator enable you to build a form view (what will be seen by a user). The formulas allow you to create and customise an attributes based product.

In other words:

* **Form view**: in the form view, add fields, set separators and completely configure the form that users will be able to see by applying attributes.
* **Formulas**: formulas allow you to create and customise your product based on attributes. They can also be used to perform complex operations in order to obtain a complete configurator, for example :
* Is your product an item or a service?
* What is the unit of your product?
* What will its selling price be?
* What description will it bear?

### Attribute management

To create an attribute, you need to fill in several fields (not all are mandatory):

1. **Name**: technical name of the field. For example, "Profile".
2. **Name to use in scripts**: it's a unique variable created by the configurator (followed by the configurator number "\_x"). For example, "Profile\_5".

tip

Please note that the "Name to use in scripts" must be used in your formulas, as indicated by its name.

3. **Type** : Integer, Decimal, Text etc...
4. **Title**: this title will be visible to the user. For example, "Profile".
5. **Default Value**: this is the default value for the field. For example, for a number of days, you could enter 1 as default value.
6. **Help**: this field allows you to add a tooltip to the form field for users.
7. **Sequence**: allows you to set the order in the configurator (i.e. the order in which the menu will appear). Normally, you do not need to fill in this field manually, as the sequence will be created automatically.
8. **Options** (top right) :

a.**Required**: if the field is required, the user must fill in this field and will not be able to go any further without having filled it in.

b.**Hidden**: this option is used to hide a field.

c.**Visible in grid**: this option is not currently available to the user.

9. **Widget attributes**: here you can add ergonomic elements that are found in the help. (example: field width etc, define a panel...).

tip

Use the existing documentation on widgets to configure them.

You'll also find help in the Help tab.

### Options tabs

Add precision in the Options and Conditions tabs. In the Options tab, you'll find :

1. **Selection**: retrieve an existing selection from the tool (e.g. the type of product, or the status of a delivery).

info

The Administration documentation goes into more detail about the application of selections.

2. **Widget**: customise the field with different attributes (3 checkbox styles...).

caution

Widgets are dedicated to fields only.

3. **On change**: you can add an action that will take place when the field is modified.

info

Additional fields may appear.

* If you have selected **ManyToOne** as type, the **Target Model** field becomes available. It is necessary to enter the target model. For example, it could be the product database.
* If you select **Decimal** as type, other fields will appear.
* For example, the **Min** and **Max** fields. These fields are used to enter minimum/maximum values.
* **Precision**: this is the total precision (number of decimal places that will appear) and the maximum precision (number of decimal places that will be used in the calculation).

### Conditions tab

In the Conditions tab (development in JPQL), you will find :

1. **Show if**: show the field only if.
2. **Hide if**: hide the field only if.
3. **Required if**: the field is required only if.
4. **Read only if**: impossible to modify only if.

### Formula management

A formula is an operation used to obtain the final result.

To manage formulas, see how to use formulas in simple examples (no calculations required).

1. **Product field**: select the product. In this example, the product type (productTypeSelect) will be "Service".
2. Select whether or not to display the formula at the bottom of the form (in case it's necessary for the user).
3. **Groovy**: the script must be written in Groovy.
4. **Display on generator**: this option allows the user to see the final results on the form view (at the bottom of the page). It is not necessary to activate this option every time, but it may be desirable for certain fields (such as the sale price).
5. **Check script**: you can check the script using the "Check script" button.

caution

Please note that some fields in the product sheet are mandatory, so you need to be careful to fill them all in the formulas (productTypeSelect, code, name and productFamily).

## Sales configurator : Groovy + Configurator activation

Information: Groovy is the name of an object-oriented programming language for the Java platform. It is a replacement for the Java language for this platform. Groovy uses a syntax with braces, very similar to Java.

In Groovy, you can perform following calculations:

* Define the number of hotel nights for a service provider (e.g. 1 day = 0 nights, 2 days = 1 night) and have the system automatically multiply the number of nights by the flat rate.
* If the diameter is greater than 50 mm (metallurgy) on a tube, it would be a good idea to only show products whose dimension field is greater than 50.

### Case study - Calculating the selling price

For example, you want to calculate the selling price based on the cost of your consultant and the number of hotel nights.

In this example we have defined :

1. A product field variable (cp). Here, it is the sale price (salePrice).
2. The value is incremented according to a specific criteria:

* cp = 0
* If the hotel is included :cp+ = (nb of days - 1) \* price per night (can be a configuration)
* Otherwise cp remains unchanged.
* cp+ = (Selling price of my profile) \* nb of days
* Return the value of cp.

Here, the information shown is as follows:

1. You initialise the selling price (cp=0).
2. cp+ =(nb\_days\_5) \* (profil\_5?.salePrice?:0) adds the number of days times the profile has been sold to the sale price.
   cp+=transport\_price\_5

Then add the transport price.

3. if (include\_food\_5?:0) {
   cp+((nb\_days\_5\*2) - 1) \* 20
   }

If food is included in the price, the price will also be calculated (3 meals per day, hence 5\*2 -1)
\*20: is the flat rate for meals, but it can also be entered in the configuration.

4. if (include\_hostel\_5?:0) {
   cp+=(nb\_days\_5 - 1) \* 90
   }
5. if (is*transported\_5?:0) {
   cp+=(bareme\_5)\*(nb\_kilometers* 5)
   }

tip

**Check the script**: click this button to check the script.

1.1. An example of a formula (salePrice).

![1.1. An example of a formula (salePrice).](https://docs.axelor.com/aos/en/img/en/version-8.0/sales/configurator/03Formula.PNG)

Once the configurator is ready, you can perform the following actions:

1. **Activate**: activate the configurator (otherwise it will not be updated). The configurator must be activated before it can be used.
2. **Test**: test the configurator directly from the view.
3. Add the configurator line on a sale quotation. Once this has been done, you will be able to create products and quotations that are 100% customised to your customers' requirements.
4. **Access**: Sales → Sale Quotation. **Add line from configurator**: on a sale quotation, you can add a line with a configurator. Simply click on the "Add line from configurator" button.
5. **Configurator model**: then select a configurator model from the drop-down list (particularly if you have several configurator models). In the example, it is "Custom Audit".
6. **Generate**: click on "Generate" button to generate a configurator.
7. The Generate configurator window will open. Here you can add the necessary information.
8. **Number of days**: enter the number of days.
9. **Profile**: select the profile. For example, Consultant.
10. Fill in the rest of the information available in the configurator. For example, you can indicate "Meals included - yes or no", "Hotel included - yes or no", etc.
11. **Validate and generate the line**: this button allows you to validate and generate the line.

info

Reports: when you print the reports, the lines that were added using the configurator, will be included.

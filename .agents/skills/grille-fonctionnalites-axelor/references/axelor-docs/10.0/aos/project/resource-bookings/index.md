Source: https://docs.axelor.com/aos/en/aos/project/resource-bookings

Version: 10.0

Retrieved: 2026-12-08

# Resource booking

## Introduction

In this section, you will learn how to book resources.

First, you need to configure the resources.

Please note that it is necessary to enable the **Resource management** option for the menus to be available in the Configuration.

**Access**: Application config → Apps management → Projects, configure → activate the Resource management option → save the changes and refresh the browser. Menus such as "Resource types" and "Resources bookings" will appear afterwards.

**Check availability of resources**: this option appears when the Resource management option is enabled. Enable it so that, for each booking, the application checks that the resource is not already booked over the same period. Without it, overlapping bookings are accepted.

1.1. Access: Application config → Apps management → Projects, configure → activate the Resource management option → save the changes and refresh the browser. Menus such as Resource types and Resources bookings will appear afterwards.

![1.1. Access: Application config → Apps management → Projects, configure → activate the Resource management option → save the changes and refresh the browser. Menus such as Resource types and Resources bookings will appear afterwards.](https://docs.axelor.com/aos/en/img/en/version-8.5/projectEN/bookressources/01EnRessourceManagement.png)

### Resource type & resource configuration

**Access**: Project management → Configuration → Resource types → **+**

1. Give it a name. For example, ‘Conference room’.
2. Save. Once the resource type has been created, you can proceed to create a resource.

**Access**: Project management → Configuration → Resources → **+**

1. Click on the Resources menu and create a new resource.
2. Give it a name. For example, ‘Conference room A’.
3. **Type**: define the type. Here, it is the ‘Conference room’ type.
4. **Serial No.**: enter the serial number.
5. Save the changes.

tip

On the Resource page you can directly proceed to creating a resource booking.

Simply click on the **Book resource** button that you can find at the top of the page.

1.1. Create a resource type. Access : Project management → Configuration → Resource types → +.

![1.1. Create a resource type. Access : Project management → Configuration → Resource types → +.](https://docs.axelor.com/aos/en/img/en/version-8.5/projectEN/bookressources/02ResourceType.png)



1.1. Create a new ressource. Access : Project management → Configuration → Resources → +.

![1.1. Create a new ressource. Access : Project management → Configuration → Resources → +.](https://docs.axelor.com/aos/en/img/en/version-8.5/projectEN/bookressources/03CreateResourcetype.png)

### Book a resource on a project

**Access**: Project Management → Projects → Projects

Open a Project file.

1. **Resource booking**: on the project form, click on the Configurations tab. There, you will find the Resource booking table.
2. Then click on **+** in the ‘Resource booking’ table.
3. The ‘Resource booking’ pop-up window will open.
4. Give a name.
5. **Resource**: select a resource. For example, Conference room A.
6. **User**: if needed, select the user for whom you are booking the resource.
7. **Project**: project the booking is linked to. This field is required; it is already filled in when you book from the project form.
8. **Task**: select an associated task. For example, ‘Writing’.
9. **Update period according to task**: tick this box. Ticking this box will automatically complete the associated dates (start dates / end dates).
10. Click on OK.

caution

Only one resource can be reserved at a time.

If the **Check availability of resources** option is enabled and the resource is already booked over the period, an error message appears: ‘This resource is already booked for this period’.

1.1. Access : Project Management → Projects → Projects. Resource booking : on the project form, click on the Configurations tab. There, you will find the Resource booking table. Here, book a resource for a project.

![1.1. Access : Project Management → Projects → Projects. Resource booking : on the project form, click on the Configurations tab. There, you will find the Resource booking table. Here, book a resource for a project.](https://docs.axelor.com/aos/en/img/en/version-8.5/projectEN/bookressources/04RessourceBooking.png)

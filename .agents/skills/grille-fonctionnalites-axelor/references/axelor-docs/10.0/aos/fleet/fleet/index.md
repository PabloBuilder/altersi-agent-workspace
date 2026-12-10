Source: https://docs.axelor.com/aos/en/aos/fleet/fleet

Version: 10.0

Retrieved: 2026-12-08

# Vehicles, contracts and fleet follow-up

### Fleet : menus

With help of this application, manage the vehicles in your fleet. Create new vehicles, assign them to drivers, manage the different states of the vehicle during its life cycle and keep a history of all the elements. The application can also be used to manage vehicle leasing contracts, track maintenance and fuel consumption.

**Access** : Fleet → Vehicle

1. **Vehicle**: create new vehicles and list all the vehicles in the fleet.
2. **Vehicle Models**: create vehicle models.
3. **Vehicle rent**: keep track of rented vehicles.
4. **Vehicle contract**: create vehicle contracts.
5. **Vehicle fuel log**: record the fuel consumption of each vehicle, noting each fill-up.
6. **Vehicle service log**: keep track of vehicle maintenance by noting down each service that took place.
7. **Vehicle cost**: enter all the costs associated with a vehicle.

1.1. Access : Fleet → Vehicle.

![1.1. Access : Fleet → Vehicle.](https://docs.axelor.com/aos/en/img/en/version-8.5/fleetEN/01Vehicle.png)

### Configurations

**Access** : Fleet → Configuration → Recurring costs / Vehicle brands etc

1. **Recurring costs**: create recurring costs.
2. **Vehicle brands**: create vehicle brands.
3. **Vehicle odometer**: track the mileage of each vehicle, which must be updated regularly by the drivers.
4. **Vehicle service type**: create vehicle service types.
5. **Vehicle tags**: create vehicle tags.
6. **Cause of repair** : keep track of causes of repair.

1.1. Access : Fleet → Configuration → Recurring costs / Vehicle brands etc. On the image : Vehicle brands menu.

![1.1. Access : Fleet → Configuration → Recurring costs / Vehicle brands etc. On the image : Vehicle brands menu.](https://docs.axelor.com/aos/en/img/en/version-8.5/fleetEN/02Vehicle-brands.png)

## Vehicles

### Create a vehicle model

**Access** : Fleet → Vehicle models

A vehicle model consists of a make and a model name. For each vehicle model, add the supplier(s) of the vehicle.

info

You can create vehicle makes in the Configuration submenu.

1.1. Access : Fleet → Vehicle models. A vehicle model consists of a make and a model name. For each vehicle model, add the supplier of the vehicle.

![1.1. Access : Fleet → Vehicle models. A vehicle model consists of a make and a model name. For each vehicle model, add the supplier of the vehicle.](https://docs.axelor.com/aos/en/img/en/version-8.5/fleetEN/03VehicleModels.png)

### Create a vehicle

**Access** : Fleet → Vehicle

In the vehicle file, first select a model, then enter the number plate. This is the element that will be unique to each vehicle and will enable it to be differentiated in the system. If it's a company car, select in the "Driver" field the partner who will benefit from it, for example the contact of the employee concerned. You can also indicate the condition of the vehicle in a description field, and include photos, for example. On each vehicle file, you also have access to a number of items that you can view or create directly.

tip

You can create labels to better categorise vehicles.

info

All the mileage records for a vehicle appear here, as well as any services carried out on the vehicle (e.g. servicing), rental contracts and costs associated with the vehicle.

## Contracts

### Create a contract

**Access** : Fleet → Vehicle contracts

Each contract is linked to a vehicle. You can create 3 types of contract: insurance, leasing and repairing. Various fields can then be used to detail the terms of the contract. The "Included Services" tab will allow you to detail the services included in the contract. The "Terms and conditions" tab allows you to note down the general conditions of the contract for easy access.

info

At first, the contract is in draft status. Change this by clicking on the status of your choice in the "Status" navigation bar at the top.

## Vehicle life

### Managing fuel consumption

**Access** : Fleet → Vehicle fuel log

Employees can record all their fuel consumption each time they fill up, indicating the vehicle as well as all the information about the performed fill-up (quantity, price, supplier). Mileage is recorded separately, with an odometer reading.

### Enter mileage records

**Access** : Fleet → Configuration → Vehicle odometer

If required, employees can regularly record the mileage of their vehicles. Each reading holds a date, a kilometric value and a unit.

info

It's important to have an up-to-date mileage record for a vehicle, especially when the vehicle is hired and/or leased. These contracts often come to an end after a certain number of years, or when a certain mileage is reached.

info

Distance units are set in Application config → General data → Units.

### Write a service log

**Access** : Fleet → Vehicle service log

The service log is used to create services performed on a vehicle.

For example, if a vehicle has been taken to a garage for maintenance, you will create a new service log from the corresponding menu. Enter the vehicle, the buyer and other information such as the date and the invoice reference.

Then, in the Services tab, you can detail what has been done to the vehicle by indicating a type of service and a cost. In the Services tab of the vehicle file, you'll find this information and all the services that have been carried out.

info

Service types must be created beforehand via the Configuration submenu.

1.1. Access : Fleet → Vehicle service log. The service log is used to create services performed on a vehicle.

![1.1. Access : Fleet → Vehicle service log. The service log is used to create services performed on a vehicle.](https://docs.axelor.com/aos/en/img/en/version-8.5/fleetEN/04VehicleServiceLog.png)

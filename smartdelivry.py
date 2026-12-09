
class DeliveryAddress:
    def __init__(self, city, street, buildingNumber):
        self.city = city
        self.street = street
        self.buildingNumber = buildingNumber

    def GetFullAddress(self):
        return str(self.buildingNumber) + " " + self.street + ", " + self.city


class Shipment:
    def __init__(self, trackingCode, description, weight, deliveryFee, destination):
        self.trackingCode = trackingCode
        self.Description = description
        self.Weight = weight
        self.deliveryFee = deliveryFee
        self.Destination = destination

    @property
    def TrackingCode(self):
        return self.trackingCode

    @property
    def Description(self):
        return self.description

    @Description.setter
    def Description(self, value):
        self.description = value

    @property
    def Weight(self):
        return self.weight

    @Weight.setter
    def Weight(self, value):
        if value > 0:
            self.weight = value

    @property
    def DeliveryFee(self):
        return self.deliveryFee

    @property
    def EstimatedCost(self):
        return self.DeliveryFee + (self.Weight * 5)

    def UpdateDeliveryFee(self, newFee):
        if newFee > 0:
            self.__deliveryFee = newFee

    def PrintShipment(self):
        print("---Tracking Code:")
        print(self.TrackingCode, "Description:")
        print(self.Description, "Weight:", self.Weight, "KG")
        print("Delivery Fee:", self.DeliveryFee, "EGP")
        print("Destination:", self.Destination.GetFullAddress())
        print("Estimated Cost:", self.EstimatedCost, "EGP")


class DeliveryCenter:
    def __init__(self):
        self.__shipments = [None] * 10

    def __getitem__(self, index):
        if 0 <= index < 10:
            return self.__shipments[index]
        return None

    def AddShipment(self, shipment):
        for i in range(10):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False


center = DeliveryCenter()

print("Enter Shipment 1 Data")

trackingCode = input("Tracking Code: ")
description = input("Description: ")
weight = float(input("Weight: "))
deliveryFee = float(input("Delivery Fee: "))
city = input("City: ")
street = input("Street: ")
buildingNumber = int(input("Building Number: "))

address = DeliveryAddress(city, street, buildingNumber)

shipment = Shipment(trackingCode, description, weight, deliveryFee, address)

if center.AddShipment(shipment):
    print("\nShipment added successfully.")

print("\n--- All Shipments")

for i in range(10):
    if center[i] is not None:
        center[i].PrintShipment()

searchCode = input("\nEnter a tracking code to search: ")

found = False

for i in range(10):
    if center[i] is not None:
        if center[i].TrackingCode == searchCode:
            print("Shipment found:", center[i].TrackingCode, "-", center[i].Description)
            found = True
            break

if not found:
    print("Shipment not found.")


print("\n--- Address Copy Behavior ---")
print("Original Address:", address.get_full_address())
print("Copied Address:", address_copy.get_full_address())


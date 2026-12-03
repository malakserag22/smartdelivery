class DeliveryAddress:
    def __init__(self, city, street, building_number):
        self.city = city
        self.street = street
        self.building_number = building_number

    def get_full_address(self):
        return f"{self.building_number} {self.street}, {self.city}"


class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        self.__tracking_code = tracking_code
        self.description = description
        self.weight = weight
        self.__delivery_fee = delivery_fee
        self.destination = destination

    @property
    def tracking_code(self):
        return self.__tracking_code

    @property
    def description(self):
        return self.__description

    @description.setter
    def description(self, value):
        if isinstance(value, str) and value.strip():
            self.__description = value

    @property
    def weight(self):
        return self.__weight

    @weight.setter
    def weight(self, value):
        if value > 0:
            self.__weight = value

    @property
    def delivery_fee(self):
        return self.__delivery_fee

    @property
    def estimated_cost(self):
        return self.delivery_fee + (self.weight * 5)

    def update_delivery_fee(self, new_fee):
        if new_fee > 0:
            self.__delivery_fee = new_fee

    def print_shipment(self):
        print("---Tracking Code:")
        print(f"{self.tracking_code} Description: {self.description}")
        print(f"{self.description} Weight: {self.weight} KG")
        print(f"Delivery Fee: {self.delivery_fee} EGP")
        print(f"Destination: {self.destination.get_full_address()}")
        print(f"Estimated Cost: {self.estimated_cost} EGP")


class DeliveryCenter:
    def __init__(self):
        self.__shipments = [None] * 10
        self.__count = 0

    def __getitem__(self, index):
        if 0 <= index < self.__count:
            return self.__shipments[index]
        return None

    def add_shipment(self, shipment):
        if self.__count < 10:
            self.__shipments[self.__count] = shipment
            self.__count += 1
            return True
        return False

    @property
    def count(self):
        return self.__count


center = DeliveryCenter()
print("Enter Shipment 1 Data")

tracking_code = input("Tracking Code: ")
description = input("Description: ")
weight = float(input("Weight: "))
delivery_fee = float(input("Delivery Fee: "))
city = input("City: ")
street = input("Street: ")
building_number = int(input("Building Number: "))

address = DeliveryAddress(city, street, building_number)

shipment = Shipment( tracking_code, description, weight, delivery_fee, address)

if center.add_shipment(shipment):
    print("\nShipment added successfully.")

# Print all shipments using the indexer

print("--- All Shipments----")

for i in range(center.count):
    center[i].print_shipment()

search_code = input("\nEnter a tracking code to search: ")

found = False

for i in range(center.count):
    if center[i].tracking_code == search_code:
        print( f"Shipment found: {center[i].tracking_code} - "  f"{center[i].description}" )
        found = True
        break

if not found:
    print("Shipment not found.")

import copy
address_copy = copy.copy(address)

address_copy.street = "Nile Street"

print("\n--- Address Copy Behavior ---")
print("Original Address:", address.get_full_address())
print("Copied Address:", address_copy.get_full_address())

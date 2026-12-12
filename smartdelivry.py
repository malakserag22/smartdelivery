class DeliveryAddress:
    def __init__(self, city, street, buildingNumber):
        self.city = city
        self.street = street
        self.buildingNumber = buildingNumber

    def GetFullAddress(self):
        return f"Building{self.buildingNumber},{self.street},{self.city}"

addr1 = DeliveryAddress("Cairo", "El Magd street", 13)
addr2 = addr1
addr2.city = "Qakyoubia"

print(addr1.GetFullAddress())
print(addr2.GetFullAddress())


class Shipment:
    def __init__(self, trackingCode, description, weight, deliveryFee, destination):
        self.__trackingCode = trackingCode
        self.__Description = description
        self.__weight = weight
        self.__deliveryFee = deliveryFee
        self.Destination = destination

    def get_TrackingCode(self):
        return self.__trackingCode

    def get_Description(self):
        return self.__Description

    def set_Description(self, value):
        if value and len(value.strip()) > 0:
            self.__Description = value.strip()
        else:
            print('Description cannot be empty')

    def get_Weight(self):
        return self.__weight

    def setWeight(self, weight):
        while weight <= 0:
            print("Weight cannot be zero or negative!")
            weight = float(input("Enter Weight again: "))

        self.__weight = weight

    def get_DeliveryFee(self):  #can see the balance
        return self.__deliveryFee

    def _set_DeliveryFee(self, value):  # no setter
        if value >= 0:
            self._deliveryfee = value
        else:
            print('Delivery fee must be greater than zero')

    def get_Destination(self):
        return self.destination

    def set_Destination(self, value):
        self.destination = value

    def get_EstimatedCost(self):
        return self.__deliveryFee + (self.__weight * 5)
    def UpdateDeliveryFee(self,newFee):
        if newFee > 0:
            self.__deliveryFee = newFee
        else:
            print("Delivery fee must be greater than zero")

    def PrintShipment(self):
        print(f'TrackingCode:{self.__trackingCode}')
        print(f'Description:{self.__Description}')
        print(f'Weight:{self.__weight}KG')
        print(f'DeliveryFee:{self.__deliveryFee}EGP')
        print(f'Destination:{self.Destination.GetFullAddress()}')
        print(f'EstimatedCost:{self.get_EstimatedCost()}EGP')


class DeliveryCenter:
  def __init__(self):
    self.__Shipment=[]
  def __getitem__(self,index):
    if 0<= index <len(self.__Shipment):
      return self.__Shipment[index]
    return None
  def __setitem__(self,index,value):
    if 0<= index<len(self.__Shipment):
        self.__Shipment[index] = value
  def AddShipment(self,shipment):
        self.__Shipment.append(shipment)
        return True


def main():
   center = DeliveryCenter()
   for i in range(3):
      print(f'Enter Shipment {i+1} Data')
      trackingcode=input('Tracking code:')
      description=input('Description:')
      weight=float(input('Weight:'))
      deliveryfee=float(input('Delivery Fee:'))
      city=input('City:')
      street=input('Street:')
      buildingnumber=int(input('Building Number:'))
      Address=DeliveryAddress(city,street,buildingnumber)
      shipment=Shipment(trackingcode,description,weight,deliveryfee,Address)
      if center.AddShipment(shipment):
        print('Shipment added successfully.')
   print('---All Shipments')
   for i in range(3):
      print(f'Shipment{i+1}:')
      center[i].PrintShipment()
      print()

   trackingcode=input('Enter a tracking code to search:')
   found=False
   for i in range(3):
       if center[i] and center[i].get_TrackingCode() == trackingcode:
          print(f'Shipment found: {trackingcode}-{center[i].get_Description()}')
          found=True
          break
       else:
        print("Shipment not found.")

print("--- DeliveryAddress Copy Behavior ---")
addr1=DeliveryAddress('Cairo','Thakafa',11)
print('Before:')
print('addr1:',addr1.GetFullAddress())
addr1=addr2
print('addr2:',addr2.GetFullAddress())
addr2.city='Alexandria'
print('After:')
print(f'addr1:{addr1.GetFullAddress()}')
print(f'addr2:{addr2.GetFullAddress()}')
if __name__ == "__main__":
    main()



class Shipment:
    def __init__(self, trackingCode, description, weight, deliveryFee):
        self.trackingCode = trackingCode
        self.setDescription(description)
        self.setWeight(weight)
        self.setDeliveryFee(deliveryFee)

    def getTrackingCode(self):
        return self.trackingCode

    def getDescription(self):
        return self.description

    def setDescription(self, description):
        while description.strip() == "":
            print("Description cannot be empty. Enter again:")
            description = input("Description: ")
        self.description = description

    def getWeight(self):
        return self.weight

    def setWeight(self, weight):
        while weight <= 0:
            print("Weight must be greater than 0. Enter again:")
            weight = float(input("Weight: "))
        self.weight = weight

    def getDeliveryFee(self):
        return self.deliveryFee

    def setDeliveryFee(self, deliveryFee):
        while deliveryFee <= 0:
            print("Delivery Fee must be greater than 0. Enter again:")
            deliveryFee = float(input("Delivery Fee: "))
        self.deliveryFee = deliveryFee

    def getEstimatedCost(self):
        return self.deliveryFee + (self.weight * 5)

    def UpdateDeliveryFee(self, newFee):
        if newFee > 0:
            self.deliveryFee = newFee

class StandardShipment(Shipment):
    def __init__(self, trackingCode, description, weight, deliveryFee):
        super().__init__(trackingCode, description, weight, deliveryFee)
        
 def PrintShipment(self):
        print("Tracking Code:", self.getTrackingCode())
        print("Description  :", self.getDescription())
        print("Weight       :", self.getWeight(), "KG")
        print("Delivery Fee :", self.getDeliveryFee(), "EGP")
        print("Estimated Cost:", self.getEstimatedCost(), "EGP")


class ExpressShipment(Shipment):
    def __init__(self, trackingCode, description, weight, deliveryFee, extraFee):
        super().__init__(trackingCode, description, weight, deliveryFee)
        self.setExtraFee(extraFee)

    def getExtraFee(self):
        return self.extraFee

    def setExtraFee(self, extraFee):
        while extraFee < 0:
            print("Extra Fee cannot be negative. Enter again:")
            extraFee = float(input("Extra Fee: "))
        self.extraFee = extraFee

    def getEstimatedCost(self):
        return super().getEstimatedCost() + self.extraFee

    def PrintShipment(self):
        print("Tracking Code:", self.getTrackingCode())
        print("Description  :", self.getDescription())
        print("Weight       :", self.getWeight(), "KG")
        print("Delivery Fee :", self.getDeliveryFee(), "EGP")
        print("Extra Fee    :", self.getExtraFee(), "EGP")
        print("Estimated Cost:", self.getEstimatedCost(), "EGP")


class InternationalShipment(Shipment):
    def __init__(self, trackingCode, description, weight, deliveryFee, destinationCountry, customsFee):
        super().__init__(trackingCode, description, weight, deliveryFee)
        self.setDestinationCountry(destinationCountry)
        self.setCustomsFee(customsFee)

    def getDestinationCountry(self):
        return self.__destinationCountry

    def setDestinationCountry(self, destinationCountry):
        while destinationCountry.strip() == "":
            print("Destination Country cannot be empty. Enter again:")
            destinationCountry = input("Destination Country: ")
        self.__destinationCountry = destinationCountry

    def getCustomsFee(self):
        return self.customsFee

    def setCustomsFee(self, customsFee):
        while customsFee < 0:
            print("Customs Fee cannot be negative. Enter again:")
            customsFee = float(input("Customs Fee: "))
        self.customsFee = customsFee

    def getEstimatedCost(self):
        return super().getEstimatedCost() + self.customsFee

    def PrintShipment(self):
        print("Tracking Code:", self.getTrackingCode())
        print("Description        :", self.getDescription())
        print("Weight             :", self.getWeight(), "KG")
        print("Delivery Fee       :", self.getDeliveryFee(), "EGP")
        print("Destination Country:", self.getDestinationCountry())
        print("Customs Fee        :", self.getCustomsFee(), "EGP")
        print("Estimated Cost     :", self.getEstimatedCost(), "EGP")


class DeliveryCenter:
    def __init__(self):
        self.__shipments = [None] * 20

    def __getitem__(self, index):
        if 0 <= index < 20:
            return self.__shipments[index]
        return None

    def __setitem__(self, index, shipment):
        if 0 <= index < 20:
            self.__shipments[index] = shipment

    def AddShipment(self, shipment):
        for i in range(20):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                print("Shipment Added Successfully.")
                return True
        return False

    def RemoveShipment(self, trackingCode):
        for i in range(20):
            if self.__shipments[i] is not None:
                if self.__shipments[i].getTrackingCode() == trackingCode:
                    self.__shipments[i] = None
                    return True
        return False

    def PrintAllShipments(self):
        for shipment in self.__shipments:
            if shipment is not None:
                if isinstance(shipment, InternationalShipment):
                    print("International Shipment")
                elif isinstance(shipment, ExpressShipment):
                    print("Express Shipment")
                else:
                    print("Standard Shipment")

                print()
                shipment.PrintShipment()
                print("----------------------------------------")


center = DeliveryCenter()


print("Enter Standard Shipment Data")

trackingCode = input("Tracking Code: ")
description = input("Description: ")
weight = float(input("Weight: "))
deliveryFee = float(input("Delivery Fee: "))

standard = StandardShipment(trackingCode, description, weight, deliveryFee)


print("Enter Express Shipment Data")

trackingCode = input("Tracking Code: ")
description = input("Description: ")
weight = float(input("Weight: "))
deliveryFee = float(input("Delivery Fee: "))
extraFee = float(input("Extra Fee: "))

express = ExpressShipment(trackingCode, description, weight, deliveryFee, extraFee)


print("Enter International Shipment Data")

trackingCode = input("Tracking Code: ")
description = input("Description: ")
weight = float(input("Weight: "))
deliveryFee = float(input("Delivery Fee: "))
destinationCountry = input("Destination Country: ")
customsFee = float(input("Customs Fee: "))

international = InternationalShipment(trackingCode, description, weight, deliveryFee,destinationCountry, customsFee)


center.AddShipment(standard)
center.AddShipment(express)
center.AddShipment(international)


print("\n--- All Shipments")

center.PrintAllShipments()


searchCode = input("Enter a tracking code to search: ")

found = False

for i in range(20):
    if center[i] is not None:
        if center[i].getTrackingCode() == searchCode:
            print("Shipment found:", searchCode, "-", center[i].getDescription())
            found = True
            break

if not found:
    print("Shipment not found.")


removeCode = input("Enter tracking code to remove: ")

if center.RemoveShipment(removeCode):
    print("Shipment removed successfully.")
else:
    print("Shipment not found.")


print("\n--- Remaining Shipments")

center.PrintAllShipments()






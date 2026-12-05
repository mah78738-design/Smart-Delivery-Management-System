class delivery_address:
    def __init__(self,city,street,building_no):
        self.city=city
        self.street=street
        self.building_no= building_no
    def get_fulladdress(self):
        return f"city:{self.city}   ,  street:{self.street}  ,  building_no:{self.building_no}"
 

#print(addr1.get_fulladdress())
class Shipment:
    def __init__(self,Traking_code,description,weight,deliveryFee,delivery_address):
        self.__trakingcode=Traking_code
        self.__descriprion=description
        self.__weight=weight
        self.__deliveryfee=deliveryFee
        self.destination=delivery_address
    def get_Tracking_code(self):
        return self.__trakingcode
    def get_description(self):
        return self.__descriprion
    def set_description(self,description):
        if description == "":
            print("insert description please")
        else:
            self.__descriprion= description
    def get_weight(self):
        return self.__weight
    def set_weight(self,weight):
        if weight>0:
            self.__weight=weight
        else:
            print("the order must contain specific weight(>0)")
    def get_deliveryFee(self):
            return self.__deliveryfee
    def set_delivertFee(self,deliveryFee):
        if deliveryFee >0:
            self.__deliveryfee=deliveryFee
        else:
            print("del.fee must be >0")
    def get_estimated_cost(self):
        return self.__deliveryfee+(self.__weight*5)
    def update_deliveryFee(self,new_fee):
        if new_fee>0:
            self.__deliveryfee=new_fee
        else:
            print("new del. fee must be>0")
print("____________________________________________________________________")
class StandardShipment(Shipment):
    pass
class ExpressShipment(Shipment):
    def __init__(self, Traking_code, description, weight, deliveryFee, delivery_address,ExtraFee):
        super().__init__(Traking_code, description, weight, deliveryFee, delivery_address)
        if ExtraFee>=0:
            self.ExtraFee=ExtraFee
        else:
            print("extra fee muust be>0")
        def get_estimated_cost(self):
            return self.__deliveryfee+(self.__weight*5)+self.ExtraFee
class InternationalShipment(Shipment):
    def __init__(self, Traking_code, description, weight, deliveryFee, delivery_address,Destination_Country,CustomsFee):
        super().__init__(Traking_code, description, weight, deliveryFee, delivery_address)
        if Destination_Country !="":
            self.destinationcountry=Destination_Country
        else:
            print("dest country must be determined")
        if CustomsFee>=0:
            self.costumsfee=CustomsFee
        else:
            print("costums fee must be>0")
        def get_estimated_cost(self):
            return self.__deliveryfee+(self.__weight*5)+self.costumsfee
class Delivery_center:
    def __init__(self,Centername):
        self.__shipments=[]
        self.centername=Centername
    def add_shipment(self,Shipment):
        if len(self.__shipments)<20:
            self.__shipments.append(Shipment)
    def _index(self,index,new_shipment):
            if 0<= index<len(self.__shipments):
                if new_shipment== None:
                   return self.__shipments[index]
                self.__shipments[index]=new_shipment
                return self.__shipments[index]
    def removeshipment(self,trackingcode):
        if trackingcode in self.__shipments:
            i=self.__shipments.index(i)
            self.__shipments.pop(i)
            return True
        else:
            return False   
     
def    main():
        c= Delivery_center("cairo")

        addr1 = delivery_address("Obour", "shaarawy", "22")
        ship1 = StandardShipment("SH001", "Laptop", 3, 80, addr1)
        c.add_shipment(ship1)

        addr2 = delivery_address("obour", "Noaman Gomaa", "3")
        ship2 = ExpressShipment("SH002", "Mobile Phone", 2, 60, addr2, 30)
        c.add_shipment(ship2)

        addr3 = delivery_address("London", "##", "11")
        ship3 = InternationalShipment("SH003", "Television", 8, 120, addr3, "England", 100)
        c.add_shipment(ship3)
        print("tracking code:",ship1.get_Tracking_code())
        print("Description:",ship1.get_description())
        print("weight",ship1.get_weight())
        print("Del. Fee:",ship1.get_deliveryFee())
        print("Destination",addr1.get_fulladdress())
        print("estimated cost",ship1.get_estimated_cost())
        print("________________________________________________")


        print("Express Ship:")
        
        print("tracking code:",ship2.get_Tracking_code())
        print("Description:",ship2.get_description())
        print("weight",ship2.get_weight())
        print("Del. Fee:",ship2.get_deliveryFee())
        print("Destination",addr2.get_fulladdress())
        print("extrafee",ship2.ExtraFee)
        print("estimated cost",ship2.get_estimated_cost())
        print("_______________________________________________")
        print("international ship:")


        print("tracking code:",ship3.get_Tracking_code())
        print("Description:",ship3.get_description())
        print("weight",ship3.get_weight())
        print("Del. Fee:",ship3.get_deliveryFee())
        print("Destination",addr3.get_fulladdress())
        print("extrafee",ship3.costumsfee)
        print("dest",ship3.destinationcountry)
        print("estimated cost",ship3.get_estimated_cost())

        
        

main()



      

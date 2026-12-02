class delivery_address:
    def __init__(self,city,street,building_no):
        self.city=city
        self.street=street
        self.building_no= building_no
    def get_fulladdress(self):
        return f"city:{self.city}   ,  street:{self.street}  ,  building_no:{self.building_no}"
addr1=delivery_address("Obour","shaarawy","22")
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
    def get_estimated_cost(self):
        return self.__deliveryfee+(self.__weight*5)
    def update_deliveryFee(self,new_fee):
        if new_fee>0:
            self.__deliveryfee=new_fee
        else:
            print("new del. fee must be>0")
ship1=Shipment("MM_100","Tv",11,100,addr1)
print("tracking code:",ship1.get_Tracking_code())
print("Description:",ship1.get_description())
print("weight",ship1.get_weight())
print("Del. Fee:",ship1.get_deliveryFee())
print("Destination",addr1.get_fulladdress())
print("estimated cost",ship1.get_estimated_cost())
print("____________________________________________________________________")
class Delivery_center:
    def __init__(self):
        self.__shipments=[]*10
    def add_shipment(self,Shipment):
        if len(self.__shipments)<10:
            self.__shipments.append(Shipment)
    def _index(self,index,new_shipment=None):
            if 0<= index<len(self.__shipments):
                if new_shipment== None:
                   return self.__shipments[index]
                self.__shipments[index]=new_shipment
def __main__():
    center=Delivery_center()
    center.add_shipment(ship1)
    for i in range(2):
        trackcode=input("track code")
        description=input("description")
        weight=input("weight")
        del_fee=input("fee")
        city=input("city")
        street=input("street")
        build_no=input("build no")
        addr=delivery_address(city,street,build_no)
        ship=Shipment(trackcode,description,weight,del_fee,addr)
        center.add_shipment(ship)
    for x in range(3):
        s=center._index(x)
        if s != None:
            print("tracking code:",s.get_Tracking_code())
            print("Description:",s.get_description())
            print("weight",s.get_weight())
            print("Del. Fee:",s.get_deliveryFee())
            print("Destination",addr.get_fulladdress())
            print("estimated cost",ship.get_estimated_cost())
__main__()
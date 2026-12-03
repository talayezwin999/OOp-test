class Parcel:
    def __init__(self, tracking, owner, collected):
        self.___tracking = tracking
        self.__owner = owner
        self.__collected = collected
    def mark_collected(self):
        if self.__collected == False:
            self.__collected = True
        print('Already collected')
    def get_tracking(self):
        return self.___tracking
    def get_owner(self):
        return self.__owner
    def get_collected(self):
        return self.__collected
class ParcelDeck(Parcel):
    def __init__(self, tracking, owner, collected):
        super().__init__(tracking, owner, collected)
        
    def registor(self, id, owner, tracking):
        desk = {}
        if id not in self.__tracking:
            raise ValueError('No ID REGIRTORED')
        return id.append[desk]
    def pending_for(self, owner):
        owner = {}
        return self.__owner.append[owner]
    def pickup(self, id, owner):
        print('ID: ' , id)
        print('OWNER: ',  owner)
    def __len__(self, desk):
        return len(desk)

# b1 = ParcelDeck('4324' , 'talay', False)
# b1.mark_collected()
# b1.pickup('4324', 'Talay')
# desk = ParcelDeck('4324' , 'talay', False)
# desk.__len__()

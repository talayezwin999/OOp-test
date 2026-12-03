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




from soldier import Soldier
from mongo_connector import Connector
con = Connector()
dbname = con.get_db()

class DAL:
    def __init__(self, collection_name="soldier_details"):
        self.con = Connector()
        self.collection = self.con.get_db()[collection_name]

    def get_all_data(self):
        cursor = self.collection.find()
        for item in cursor:
            # This does not give a very readable output
            print(item)



    def add_data(self,soldier):
        result = self.collection.insert_one(soldier)


    def update_field(self,key,old_field,nwe_field):
        myquery = {key : old_field}
        newvalues = { "$set": { key : nwe_field } }
        self.collection.update_one(myquery,newvalues)

    def delete_data(self,key,field):
        myquery = {key: field}
        self.collection.delete_one(myquery)







if __name__ == "__main__":
    dal = DAL()
    soldier1 = Soldier(11, "mohamad", "ben", 7687687, 6)
    dict_soldier = soldier1.get_dict_soldier()
    #dal.add_data(dict_soldier)
    #dal.get_all_data()
    #dal.update_field("first_name","mohamad","ahmed")
    #dal.get_all_data()
    dal.delete_data("first_name","mohamad")
    dal.get_all_data()








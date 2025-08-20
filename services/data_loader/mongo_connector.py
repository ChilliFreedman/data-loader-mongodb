from pymongo import MongoClient
class Connector:
    def __init__(self, uri="mongodb://localhost:27017/", db_name="enemy_soldiers"):
        self.uri = uri
        self.client = MongoClient(self.uri)
        self.db = self.client[db_name]


    def get_db(self):
        return self.db

    def close(self):
        self.client.close()

if __name__ == "__main__":
    con = Connector()

    db = con.get_db()
    soldier_details = db["soldier_details"]

    for r in soldier_details.find():
        print(r)

    con.close()
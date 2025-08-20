class Soldier:
    def __init__(self,ID,first_name,last_name,phone_number,rank):
        self.id = ID
        self.first_name = first_name
        self.last_name = last_name
        self.phone_number = phone_number
        self.rank = rank



    def get_dict_soldier(self):
        dict_soldier = {"Id" : self.id,
                        "first_name" : self.first_name,
                        "last_name" : self.last_name,
                        "phone_number" : self.phone_number,
                        "rank" : self.rank
                        }
        return dict_soldier


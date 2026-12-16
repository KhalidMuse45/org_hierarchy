import json 
from collections import defaultdict

class organizationalHierarchy:
    def __init__(self, filename):
        # upload eplmoyee file 
        with open(filename, "r") as file:
            data = json.load(file)

        #look up employess info by id
        self.employees = {}
        #map amangers to their direct reports
        self.graph = defaultdict(list)
        #map employees to their direct managers
        self.managers = {}
        #store the ceo's employee ID
        self.ceo = None


        #store employees by ID 

        for employee in data:
            employee_id = employee["id"]
            self.employees[employee_id] = employee

        for employee in data:
            employee_id = employee["id"]
            manager_id = employee["manager_id"]


            self.managers[employee_id] = manager_id

            #no manager means it's te ceo, set them as ceo 
            if manager_id is None:
                self.ceo = employee_id

            else:
                self.graph[manager_id].append(employee_id)


if __name__ =="__main__":
    org = organizationalHierarchy("employees.json")

    print("Total employees", len(org.employees))
    print('CEO:', org.employees[org.ceo]["name"])
    print("Organizational graph:", dict(org.graph))




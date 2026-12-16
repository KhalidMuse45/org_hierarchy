import json 
from collections import defaultdict, deque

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

    def calculate_levels(self):
        # BFS -. start from CE at level 0
        levels = {self.ceo: 0}
        q = deque([self.ceo])

        while q:
            curr = q.popleft()

            # each direct report is one level below their manager
            for employee in self.graph[curr]:
                if employee not in levels:
                    levels[employee] = levels[curr] + 1
                    q.append(employee)

        return levels

    def get_subordinates(self, manager_id):
        subordinates = []
        visited = {manager_id}

        #explore each reporting branhc recursively 

        def dfs(employee_id):
            for employee in self.graph.get(employee_id, []):
                if employee not in visited:
                    visited.add(employee)
                    subordinates.append(employee)
                    dfs(employee)

        dfs(manager_id)
        return subordinates





if __name__ =="__main__":
    org = organizationalHierarchy("employees.json")

    levels = org.calculate_levels()

    for employee_id, level in levels.items():
        name = org.employees[employee_id]['name']
        print(f"{name}: {level} levels from CEO")

    print("\nEmployees reporting under Sarah:")

    subordinates = org.get_subordinates(2)

    for employee_id in subordinates:
        print(org.employees[employee_id]["name"])

    print("Total subordinates:", len(subordinates))

    




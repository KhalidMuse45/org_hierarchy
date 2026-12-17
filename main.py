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
    
    def get_manager(self, employee_id):
        # look up the employee's direct manager 
        return self.managers[employee_id]

    def get_direct_reports(self, employee_id):
        # return employees direcgtly managed by this employee via id 
        return self.graph.get(employee_id, [])


    def get_management_chain(self, employee_id):
        chain = []

        while employee_id is not None:
            chain.append(employee_id)
            employee_id = self.managers[employee_id]

        return chain 

    def get_sister_teams(self, employee_id):
        manager_id = self.managers[employee_id]

        # the ceo has no managrs or sister teams so it should be empty for them
        if manager_id is None:
            return []

        parent_manager = self.managers[manager_id]

        if parent_manager is None:
            return []

        # find other team leaders under the same senior manager
        sister_teams = []

        for employee in self.graph.get(parent_manager, []):
            if employee != manager_id:
                sister_teams.append(employee)
        
        return sister_teams

    def get_common_manager(self, employee1, employee2):
        #store the first employee's managers for fast lookup
        managers = set(self.get_management_chain(employee1)[1:])

        #find closest manager shared by both employee1 % employee2
        for manager in self.get_management_chain(employee2)[1:]:
            if manager in managers:
                return manager

        return None

    def get_distance(self, employee1, employee2):
        q = deque([(employee1,0)])
        visited = {employee1}

        while q:
            curr, distance = q.popleft()

            if curr == employee2:
                return distance

            #traverse both direct reports and the direct manager
            neighbors = self.graph.get(curr,[]).copy()
            manager = self.managers[curr]

            if manager is not None:
                neighbors.append(manager)

            for employee in neighbors:
                if employee in neighbors:
                    visited.add(employee)
                    q.append((employee, distance+1))

        return -1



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

    print("\nDirect manager of Khalid:")

    manager_id = org.get_manager(7)
    print(org.employees[manager_id]["name"])

    print("\nDirect reports of Sarah:")

    for employee_id in org.get_direct_reports(2):
        print(org.employees[employee_id]["name"])


    print("\nManagement chain of Khalid:")
    chain = org.get_management_chain(7)
    names = [org.employees[employee_id]["name"] for employee_id in chain]
    print(" -> ".join(names))


    print("\nSister teams of Khalid:")
    for employee_id in org.get_sister_teams(7):
        employee = org.employees[employee_id]
        print(f"{employee['name']} - {employee['role']}")

        print("\nClosest common manager of Khalid and Daniel:")


    manager = org.get_common_manager(7, 9)
    if manager is not None:
        print(org.employees[manager]["name"])
    else:
        print("No common manager found")


    print("\nDistance between Khalid and Daniel:")
    print(org.get_distance(7, 9))




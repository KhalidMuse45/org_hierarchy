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

            if employee_id in self.employees:
                raise ValueError("Duplicate employee ID")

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

        self.validate_hierarchy()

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

    def validate_hierarchy(self):
        roots = []

        for employee, manager in self.managers.items():
            if manager is None:
                roots.append(employee)

        if len(roots) != 1:
            raise ValueError("org must have exactly one CEO")


        for manager in self.managers.values():
            if manager is not None and manager not in self.employees:
                raise ValueError("Manager DNE")

        #make sure every employee is reachable from the CEO
        levels = self.calculate_levels()

        if len(levels) != len(self.employees):
            raise ValueError("Circular or disconnected hierarchy")
        


def get_valid_employee(org, prompt):
    while True:
        try:
            employee_id = int(input(prompt))

            if employee_id in org.employees:
                return employee_id

            print("Employee ID not found")
            
        except ValueError:
            print("Please enter a valid number")

def main():
    org = organizationalHierarchy("employees.json")

    while True:
        print("\n--- Organizational Hierarchy Analyzer ---")
        print("1. Distance from CEO")
        print("2. Direct manager")
        print("3. Management chain")
        print("4. Direct reports")
        print("5. All subordinates")
        print("6. Sister teams")
        print("7. Closest common manager")
        print("8. Organizational distance")
        print("9. Exit")

        choice = input("\nSelect an option: ")

        if choice == "9":
            break

        if choice not in "12345678" or len(choice) != 1:
            print("Invalid option.")
            continue

        # Display employees so users can select by ID.
        for employee_id, employee in org.employees.items():
            print(f"{employee_id}: {employee['name']}")

        employee = get_valid_employee(org, "Enter employee ID: ")

        if choice == "1":
            print("Levels from CEO:", org.calculate_levels()[employee])

        elif choice == "2":
            manager = org.get_manager(employee)
            print(org.employees[manager]["name"] if manager else "No manager")

        elif choice == "3":
            chain = org.get_management_chain(employee)
            print(" -> ".join(org.employees[e]["name"] for e in chain))

        elif choice in ("4", "5", "6"):
            if choice == "4":
                results = org.get_direct_reports(employee)
            elif choice == "5":
                results = org.get_subordinates(employee)
            else:
                results = org.get_sister_teams(employee)

            for e in results:
                print(org.employees[e]["name"])

            if not results:
                print("No results found.")

        elif choice in ("7", "8"):
            employee2 = get_valid_employee(org, "Enter second employee ID: ")

            if choice == "7":
                manager = org.get_common_manager(employee, employee2)
                print(org.employees[manager]["name"] if manager else "No common manager")
            else:
                print("Distance:", org.get_distance(employee, employee2))


if __name__ == "__main__":
    main()




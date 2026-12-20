# Organizational Hierarchy Analyzer

**Author:** Khalid Muse  
**Course:** CSCI 4041 – Algorithms and Data Structures  
**Assignment:** Coding Problem 1

## Project Overview

The purpose of this project is to build a program that analyzes the organizational structure of a company using graph traversal algorithms. Each employee is represented as a node, and the reporting relationships between employees are represented as directed edges.

The program uses Breadth-First Search (BFS) and Depth-First Search (DFS) to retrieve information about employees, their managers, and their positions within the company.

## Technologies Used

- Python 3
- JSON
- Git and GitHub
- Python unittest library

## Development Blog

### Development Session 1 – Project Setup and Graph Traversal

I started by setting up my GitHub repository and creating the necessary files for the project. I initially ran into an authentication issue because my terminal was connected to my university GitHub account instead of my personal account. I resolved this by switching accounts using the GitHub CLI.

I then created a sample dataset of 12 employees with different roles and management relationships. I chose JSON because it provides a simple way to store employee information without requiring a database.

For the graph implementation, I decided to use an adjacency list to represent the relationship between managers and their direct reports. I also used dictionaries to store employee information and direct managers for efficient lookups.

After constructing the graph, I implemented BFS using a queue to calculate how many levels each employee is away from the CEO. I then implemented recursive DFS to retrieve all employees reporting directly or indirectly to a particular manager.

One issue I encountered during the DFS implementation was using the add() method on a list instead of append(). This resulted in an AttributeError. After identifying the issue, I corrected the method and successfully retrieved all six employees reporting under Sarah.

I also implemented five unit tests to verify the correctness of BFS and DFS. All five tests passed successfully. Finally, I added a .gitignore file to prevent automatically generated Python cache files from being committed to the repository.

### Observations

- BFS is useful for determining employee hierarchy levels because it traverses the graph level by level.
- DFS is useful for retrieving subordinates because it explores entire management branches.
- Using employee IDs instead of names allows the program to support employees with identical names.
- Both traversal algorithms have a worst-case time complexity of O(V + E), where V represents employees and E represents reporting relationships.

### Next Steps

In the next development session, I plan to implement management chains, direct manager lookups, sister team identification, closest common managers, organizational distance, and an interactive command-line interface.


### Development Session 2 – Organizational Queries and User Interface

During my second development session, I focused on expanding the functionality of the program using the graph structure I implemented previously.

I started by implementing direct manager lookups, direct reports, and management chains. Since I already had dictionaries storing management relationships, I was able to reuse these data structures without traversing the entire graph.

I then implemented sister team identification and closest common manager queries. For the common manager algorithm, I used a set to efficiently identify shared managers between two employees.

I also modified BFS to calculate the shortest organizational distance between two employees. Unlike my original BFS implementation, this version traverses both upward toward managers and downward toward direct reports.

After implementing the queries, I created an interactive command-line interface that allows users to select different operations and enter employee IDs.

I added eight additional unit tests to verify the new functionality. All 13 unit tests passed successfully, including the five tests from my previous development session.

#### Observations

- Reusing existing data structures reduced unnecessary computations.
- BFS can be adapted to calculate distances between employees by traversing reporting relationships in both directions.
- Using a set simplifies finding shared managers.
- Employee IDs make it easier to distinguish employees with identical names.

#### Next Steps

My final development session will focus on input validation, handling invalid organizational structures, additional edge-case testing, completing the user reference documentation, and recording the program demonstration.




### Development Session 3 - Validation and Testing

For my last session, I added input validation so the program wouldn't
crash if someone entered an invalid employee ID or a non-numeric value.

I also added hierarchy validation to check for invalid reporting
relationships and make sure every employee is reachable from the CEO.

I ran into an AttributeError because I misspelled "managers" in my
validation method. After fixing it, all 13 unit tests passed.

## User Guide

### How to Run

Run the following command from the project directory:

python3 main.py

No external libraries are needed.

### Features

1. Find an employee's distance from the CEO.
2. Find their direct manager.
3. View their management chain.
4. Find their direct reports.
5. Find all their subordinates.
6. Identify sister teams.
7. Find the closest common manager between two employees.
8. Calculate the distance between two employees.
9. Exit the program.

Enter the menu option followed by the requested employee ID(s).

### Employee Data

Employee data is stored in employees.json. Each employee has an ID,
name, role, and manager ID. The CEO has no manager.

The sample dataset contains 12 fictional employees.

### Complexity

- BFS: O(V + E)
- DFS: O(V + E)
- Direct manager lookup: O(1) on average
- Management chain: O(h)
- Closest common manager: O(h)
- Sister teams: O(k)

V is the number of employees, E is the number of reporting
relationships, h is the hierarchy depth, and k is the number
of direct reports under the senior manager.

### Testing

To run the unit tests:

python3 -m unittest test_main.py -v

All 13 tests passed.
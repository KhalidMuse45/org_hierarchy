# Organizational Hierarchy Analyzer

**Author:** Khalid Muse 
**Course:** CSCI 4041 - Algorithms and Data Structures 
**Assignment:** Coding Problem 1

Project Overview

This project requires me to develop a program that will allow me to explore the hierarchical structure of an organization. Employees in the organization are to be treated as vertices and there will be an edge from employee A to employee B if A manages B.

The program should provide functionality to traverse the organization using Breadth-First and Depth-First search algorithms. From these traversals the program should be able to determine information about an employee and their place within the organization.

Technologies Used

- Python 3
- JSON
- Git and GitHub
- Python unittest library

Development Blog

# Development Session 1 - Project Setup and Graph Traversal

First I initialized my GitHub repository and created some files for my project. I came across an authentication error as my terminal had authenticated against the GitHub organisation that I am affiliated with (via my university) rather than my personal GitHub account. I used the GitHub CLI to switch to the correct account and continue.

I then created a set of data relating to 12 employees in an organization and their various roles and lines of management. I stored this data in a JSON file as this allowed me to store the data in a file without having to set up a database.

I implemented the graph using an adjacency list of the managers to the employees that they directly manage. I also used dictionaries to keep details about each employee and who their direct manager is.

Once I had built the graph, I wrote a Breadth-First Search (using a Queue) to determine how many "levels" each employee was from the CEO. I then wrote a Depth-First Search (using recursion) to find all employees that report to a given manager (either directly or otherwise).

Whilst implementing DFS I used add() on a list instead of append(). An AttributeError was raised as a result. Once this error had been spotted and the appropriate method used, I was able to use the DFS to get the list of all six employees who report to Sarah.

To test the BFS and DFS, I wrote five unit tests. These all passed. I also included a.gitignore file to stop any python cached files being added to the repository.

**Observations**

- Breadth-First Search is suitable to determine the levels within the organization as it visits the graph level-by-level.
- DFS is suitable for finding subordinates since it traverses complete chains of command.
- Using an ID to identify employees allows employees with the same name(s) to be recorded.
- Both Breadth-First and Depth-First Search have a worst case complexity of O(V + E), where V is the number of employees and E the number of management links.

**Next Steps**

Next time I will add functionality for management chains, finding a direct manager, finding "sister" teams, finding the closest common manager, finding the distance between two employees in the organization, and an interactive command line.

# Development Session 2 - Organizational Queries and User Interface

In the second development session I extended the program to exploit the graph structure that I had built in the earlier session.

I then implemented functions to retrieve a direct manager, direct reports, and the full management chain. As I had dictionaries that represented the management links, I didn't need to search the graph in order to do this.

Next I implemented functions to determine the set of employees that are "sisters" (that is, share the same manager) of a given employee, and also to find a "closest common manager" of two employees. The latter used a set to aid the process of identifying common managers.

Finally, I modified the breadth-first-search function that I had written previously to determine a shortest distance (in terms of number of edges) between two employees in the graph, allowing movement both up to a manager and down to a direct report.

To facilitate testing and experimentation I implemented a menu-driven interface that permitted selection of the queries that could be applied to employees identified by ID.

I wrote eight new unit-tests for the new functionality (and all 13 unit-tests from both sessions passed).

**Observations**

- Information about employees can be used to avoid performing extra traversals of the graph.
- The BFS can be modified to determine the distance between two employees by traversing the reporting links in either direction.
- Using a set makes it simple to identify common managers of two employees.
- Use of employee IDs allows differentiation between employees with the same name.

**Next Steps**

I will use the final session to implement checks on the inputs to the program and also on the validity of the hierarchy, to write some further tests of the program and to document and record a demonstration of the program.

# Development Session 3 - Validation and Testing

I implemented checks to ensure that employee IDs provided to the program are valid and that numeric values are provided.

I implemented checks to ensure that the hierarchy defined by the reporting relationships is also valid and that all employees are part of the hierarchy rooted at the CEO.

(I received an AttributeError while running the unit tests because I had misspelled the name of a member of the Employee object – I have corrected this and the 13 unit tests now pass).

User Reference Guide

# How to Run

To use the program navigate to the directory containing the program and enter the following command:

python3 main.py

No external libraries are needed.

# Features

1. Compute the distance from an employee to the CEO.
2. Find their direct manager.
3. View their management chain.
4. Find their direct reports.
5. Find all their subordinates.
6. Identify sister teams.
7. Compute the distance between the closest common manager of two employees.
8. Calculate the distance between two employees.
9. Exit the program.

Supply the menu choice and then the ID(s) of the employee(s) required.

# Employee Data

A file called employees.json contains the data about each employee – the ID, name and role of each employee and the ID of their manager (the CEO has no manager).

The sample dataset contains 12 fictional employees.

# Complexity

- BFS: O(V + E)
- DFS: O(V + E)
- Direct manager lookup: O(1) on average
- Management chain: O(h)
- Closest common manager: O(h)
- Sister teams: O(k)

Let V be the number of employees, E the number of reporting relationships, h the depth of the hierarchy and k the number of employees reporting to the CEO.

# Testing

To run the unit tests:

python3 -m unittest test_main.py -v

All 13 tests passed.

# GitHub Repository

https://github.com/KhalidMuse45/org_hierarchy

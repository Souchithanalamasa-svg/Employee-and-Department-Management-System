# Employee and Department Management System

## Project Description

The Employee and Department Management System is a Python project developed using Object-Oriented Programming (OOP) concepts.

The main purpose of this project is to manage employee information such as employee ID, name, department, and salary. It allows users to display employee details, update employee information, calculate annual salary, and view department details.

This project also demonstrates inheritance by creating three different employee roles: Developer, Tester, and Manager. Each role has its own additional details while sharing the common properties and methods of the Employee class.

## Concepts Used

- Classes and Objects
- Constructors (`__init__`)
- Instance Variables
- Instance Methods
- Encapsulation
- Private Attributes
- Getter and Setter Methods
- Inheritance
- Method Overriding
- `super()` Function
- Polymorphism

## Project Structure


Employee-and-Department-Management-System/
│
└── employee_management.py
```

## Classes Used

### 1. Employee
The parent class contains common employee details:
- Employee ID
- Name
- Department
- Salary

**Methods:**
- `display()` – Displays employee details.
- `update_info()` – Updates employee information.
- `get_salary()` – Returns the employee's salary.
- `set_salary()` – Updates salary after validation.
- `annual_salary()` – Calculates annual salary.
- `display_department()` – Displays the department.

### 2. Developer
Inherits from the Employee class.

Additional attributes:
- Programming Language
- Project Name

### 3. Tester
Inherits from the Employee class.

Additional attributes:
- Testing Tool
- Testing Type

### 4. Manager
Inherits from the Employee class.

Additional attributes:
- Team Size
- Project Name

## Features

- Create employee objects.
- Display employee information.
- Update employee details.
- Validate salary to prevent negative values.
- Calculate annual salary.
- Display department information.
- Manage different employee roles using inheritance.
- Update salaries for Developer, Tester, and Manager.

## How to Run the Project

1. Install Python on your computer.
2. Download or clone this repository.
3. Open the project folder in VS Code.
4. Open the terminal.
5. Run the following command:

```bash
python employee_management.py
```

## Sample Output

```text
Employee Details
ID: 1001
Name: Hari
Department: Core IT
Salary: 12345
Programming Language: C++
Project Name: data_access

Updating Salary
Updated Salary: 25000

Annual Salary
Annual Salary: 300000
```

## Learning Outcome

Through this project, I learned how to create classes and objects in Python and how to use important OOP concepts in a practical way.

I also understood how inheritance helps reuse code, how encapsulation protects data, and how getter and setter methods help manage private attributes.

This project helped me improve my Python programming skills and understand how Object-Oriented Programming is used in real-world applications.

## Technologies Used

- **Programming Language:** Python
- **Code Editor:** Visual Studio Code
- **Platform:** GitHub

---

**Project Type:** Python OOP Practice Project  

# Assignment – Object-Oriented Programming (OOP)

This project demonstrates **Object-Oriented Programming (OOP)** concepts in Python through two activities:

---

## **Question 1: Book Class (Inheritance & Encapsulation)**

We designed a **Book** class that inherits from a **Publication** parent class.  
The program shows how to use **constructors, encapsulation, and inheritance** in Python.

###  Features:
- **Publication (Parent Class)**  
  - Attributes: `title`, `author`, `year`  
  - Method: `get_info()`  

- **Book (Child Class)**  
  - Inherits from `Publication`  
  - Additional attributes: `pages` (private), `genre`  
  - Methods:  
    - `get_pages()` → getter for private pages attribute  
    - `set_pages(new_pages)` → setter for private pages  
    - `read()` → prints reading action  
    - `describe()` → gives full details of the book  



##  **Question 2 – Polymorphism Challenge**

This program demonstrates **Polymorphism** in Python using different types of vehicles.  
Each vehicle has the same method (`move()`), but the behavior differs depending on the type of vehicle.

---

##  Classes:
- **Vehicle** → Base class with `move()` placeholder  
- **Car** → `move()` prints "Driving on the road"  
- **Plane** → `move()` prints "Flying in the sky"  
- **Boat** → `move()` prints "Sailing on water"  

---

## Summary of OOP Concepts Covered

- **Classes & Objects** → Represent real-world entities (Books, Vehicles)  
- **Constructors (`__init__`)** → Initialize objects with unique values  
- **Inheritance** → `Book` inherits from `Publication`  
- **Encapsulation** → Private attributes with getters & setters  
- **Polymorphism** → Same method name (`move()`) but different implementations  


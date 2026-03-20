# The-Faculty-Load-Search-Engine
## Overview
The Load & Search Engine program is designed for searching courses and analyzing instructor teaching parameters in CSV files.
This system is designed to search for and access information within the correct data structure.

## Feature A: Search Course
Search for courses using Course Code.
- ### Example
  ```
  >> find_course 010123108
  Name: Digital System Design Laboratory
  Credits: 1
  Lecturers: DNA, NNS, PRUKS
  ```
- ### Big-O Analysis
  - Data from the CSV file will be read and stored in a **Hash Table (Dictionary)**.
  - Using **CourseCode** as the key and **Course Object** as the value.
  - Inside the Course Object, the following data will be stored:
    - Name
    - Credit
    - Lecturers in a **Set** format.
      
  ```
  CourseCode → Course Object
  ```
  Because hash tables can access data instantly without having to check every single object.
  
  **Time Complexity : O(1)**


## Feature B: Workload Report
Shows the total teaching workload of each professor.
- ### Example
  ```
  >> report_load
  Lecturer: DNA | Total Load: 11 Credits
  Lecturer: SPN | Total Load: 12 Credits
  ```
- ### Big-O Analysis
  - The system will loop through the data of **all courses**.
  - For each course, it will loop through **all lecturers**.
  ```
  Lecturer → Total Credits
  ```
  Because system have to check the information for every course.

  **Time Complexity : O(N)**

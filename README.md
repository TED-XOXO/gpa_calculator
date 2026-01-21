# GPA Calculator (SEN 201 Project)

## Author
Azeez Khabab OLAYINKA
Matric 24/14665
Computer science
SEN201, GPA Calculator Project
## Overview
This project is a simple GPA Calculator created for the SEN 201 course. The system allows a student to enter multiple courses, credit units, and grades, and then computes the GPA automatically using standard grade points.

## Features
- Enter multiple courses
- Accepts credit units and grades (A–F)
- Converts grades to points automatically
- Computes GPA accurately
- Easy to run on any system with Python installed

## Grade Point Table
| Grade | Point |
|-------|--------|
| A     | 5      |
| B     | 4      |
| C     | 3      |
| D     | 2      |
| E     | 1      |
| F     | 0      |

## How the System Works
1. User enters number of courses.
2. For each course, user inputs:
   - Course name
   - Credit unit
   - Grade (A–F)
3. Program multiplies grade points by credit units (Quality Points).
4. GPA = Total Quality Points / Total Credit Units

## Example Calculation
If the user enters:
- MTH101: 3 units, A  
- PHY102: 2 units, B  
- GST112: 1 unit, C  

GPA = (3*5 + 2*4 + 1*3) / (3 + 2 + 1)

## Technologies Used
- Python 3.x
- Console-based input/output

## File Structure
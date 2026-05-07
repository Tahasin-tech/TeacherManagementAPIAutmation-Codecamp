# Project Overview

## This project contains automated test cases for the Teacher Management APIs.

This project was created as the API Automation of Teacher Management Sytem where the main goal is to build a complete automation framework using Pytest. The project includes authentication testing, CRUD testing, validation testing, negative test cases, environment management, reusable helper functions, and Report generation.

We have tested the Authentication API:

Login and save token (POST)

We have automated the complete Teacher API flow:

Create Teacher (POST)

Get All Teachers (GET)

Update Teacher (PUT)

Delete Teacher (DELETE)

We have also conducted negative test cases:

Login with wrong credentials (POST)

Create Teacher without token (POST)

Get Teacher with invalid ID (GET)

Create Teacher with missing required field (POST)

The project follows a clean framework structure with helper functions, fixtures, environment variables, proper assertions, and HTML ,Allure reporting.

# Tools Used

- Python
- Pytest
- Requests
- Faker
- Python Dotenv
- Allure
- Pytest HTML Report
- GitHub

# Project Structure

The project includes:

1. Authentication (POST)

   - Validates status code
   - Stores token from response
   - Validates token type
   - Validates invalid login does not return token

2. Create Teacher (POST)

   - Validates status code
   - Checks teacher ID exists in response
   - Validates response matches sent/request data
   - Validates name, email, department, teacherId, and designation

3. Get All Teachers (GET)

   - Validates status code
   - Validates response is a list
   - Shows total teachers found
   - Prints validation message after successful response

4. Get All Teachers Schema Validation (GET)

   - Validates status code
   - Validates response is a list
   - Checks every teacher object contains required fields
   - Validates field data types
   - Confirms schema validation passed successfully

5. Created Teacher Exists In List (GET)

   - Creates a new teacher
   - Gets all teachers
   - Extracts teacher emails from the list
   - Validates created teacher email exists in the teacher list
   - Confirms created teacher is saved properly


6. Update Teacher (PUT)

   - Creates a teacher before update
   - Stores old name and old email
   - Updates teacher name, email, department, and designation
   - Validates status code
   - Validates updated fields are reflected correctly
   - Shows what name was before update and what name was after update

9. Update Teacher Email Reflection In List (PUT + GET)

   - Creates a teacher
   - Stores old email
   - Gets teacher list before update
   - Validates old email exists before update
   - Updates teacher email
   - Gets teacher list after update
   - Validates old email does not exist after update
   - Validates updated email exists in the list

10. Delete Teacher (DELETE)

   - Creates a teacher
   - Deletes teacher using teacherId
   - Validates delete status code
   - Validates deleted teacher cannot be retrieved again

11. Negative Tests

   - Validates login with wrong credentials
   - Validates create teacher without token
   - Validates get teacher with invalid ID
   - Validates create teacher with missing email

# Helper Functions
The reusable API request methods are stored inside the helper file.
The helper functions include:

1.create_teacher
  - Sends POST request to create a teacher
2. get_all_teachers
  - Sends GET request to get all teachers
3. get_teacher_by_id
  - Sends GET request to get teacher by teacherId
4. update_teacher
  - Sends PUT request to update teacher data
5. delete_teacher
  - Sends DELETE request to delete teacher by teacher

# Fixtures Used

The common fixtures are written inside conftest.py.
The fixtures include:

1. credentials
- Provides username and password from .env
2. auth_token
- Logs in and returns token
3. headers
- Creates authorization header using token
4. teacher_schema
- Defines expected teacher response schema
5. teacher_payload
- Generates dynamic teacher data using Faker
6. updated_teacher_payload
- Generates updated teacher data
7. created_teacher
- Creates a teacher before test execution and deletes it after test completion

# How to run
- Clone the project
- Install Depenedencies 
- run the test ```pytest -v -s```
# Allure Report
<img width="1913" height="944" alt="Screenshot 2026-05-08 015731" src="https://github.com/user-attachments/assets/435d8276-74d1-4050-86fe-fc8d1ef54b57" />


# HTML Report 
<img width="1913" height="749" alt="Screenshot 2026-05-08 020253" src="https://github.com/user-attachments/assets/0cd9ae4a-e74c-4f06-9eb9-a6f7e0ce2968" />



SQL and NoSQL Injection Project

IMPOTANT: 
Folder Descriptions
- Dataset/ – Contains the Python code used to generate the synthetic dataset as well as the generated user.csv file.
- Evidences/ – Contains test result screenshots for both MySQL and MongoDB experiments (data integrity, injection tests, login/query manipulation, and performance testing).
- MongoDB_Source_Code/ – Contains the source code required to set up the Flask application and run the NoSQL (MongoDB) tests.
- MySQL_Source_Code/ – Contains the source code required to set up the application and perform the SQL (MySQL) tests.


1. Project Overview
This project investigates SQL and NoSQL injection attacks and evaluates the effectiveness of different prevention techniques using MySQL and MongoDB. The experiments were conducted to compare vulnerable and protected database configurations to test their security, performance and data integrity.

2. Project Structure
- MySQL: SQL Injection testing and prevention implementation.
- MongoDB: NoSQL injection testing and prevention implementation.

3. Requirements
 3.1 MySQL
  - Python 3
  - MySQL Server 8.4
  - MySQL Workbench
  - MySQL Connector/Python
  - Required Python libraries
 3.2 MongoDB
  - Python 3.8+
  - Required Python packages: pip install flask pymongo

4. MySQL Setup
 1. Install MySQL Server
 2. Install MySQL Workbench
 3. Connect to the local MySQL Server
 4. Create the required database and users tables
 5. Import the experimental dataset
 6. Configure the database connection settings

5. Running the Experiments (MySQL)
 5.1 Login Manipulation
       - python3 test_login_manipulation.py
 5.2 Query Condition and UNION-based Injection
      - python3 test_query_manipulation.py 
 5.3 Performance Testing
     - python3 test_oerformance_flask.py
 5.4 Data Integrity Testing
    Open MySQL Workbench and connect to the local MySQL Server.
    1. Open data_integrity_check.sql.
    2. Select the sql_injection_experiment_database.
    3. Execute the SQL commands.
    4. Check the total records, role distribution, status distribution and duplicate user IDs.

6. MongoDB Setup
Set the MongoDB Connection URI (Recommended)
Rather than hardcoding credentials, set the MONGO_URI environment variable in your terminal:
Windows (PowerShell): $env:MONGO_URI="mongodb+srv://<username>:<password>@<cluster-url>/"
macOS / Linux: export MONGO_URI="mongodb+srv://<username>:<password>@<cluster-url>/"

7. Running the Experiment (MongoDB)
Update user1 Test Password
If you need to reset the shared test password for user1 (TestLogin2026!): python update_user1_mongo.py

Enter the password when prompted.
Running the Application
Start the Flask server locally: python app_nosql.py
Open your browser and navigate to: http://127.0.0.1:5000

Test Scenarios
Use the web UI to toggle between Vulnerable and Protected modes and submit JSON or string inputs.

Test 1: Operator Bypass ($ne)
Mode: Vulnerable
Payload (username / password): {"$ne": null} / {"$ne": null}

Test 2: Regex Targeting ($regex)
Mode: Vulnerable
Payload (username / password): {"$regex": "^user1"} / {"$ne": null}

Test 3: Blocked Operator Injection
Mode: Protected
Payload (username / password): {"$ne": null} / {"$ne": null}

Test 4: Blocked Dollar-Prefix Character
Mode: Protected
Payload (username / password): $ne or input containing $ / .

8. Experimental Evidence
Execution screenshots and experimental results are provided in the Evidence folder.

9. Results
The report results are based on actual execution of the experimental scripts. Refer to the Evidence folder for supporting outputs.

SQL and NoSQL Injection Project

IMPOTANT: 
MongoDB files: 

- Source Codes: 
app_nosql.py
update_user1_mongo.py

- Screenshot of Evidences:
MongoDB/Data Integrity/
DI_MongoDB_After_User1Update.png
DI_MongoDB_Before_After.png
DI01_MongoDB_TotalCount.png
DI02_MongoDB_DuplicateCheck.png
DI03_MongoDB_RecordCheck.png

MongoDB/Empty Input/
Baseline2_EmptyInput_1.png
Baseline2_EmptyInput_2.png
Baseline2_EmptyInput_3.png
Baseline2_EmptyInput_4.png
Baseline2_EmptyInput_5.png

MongoDB/Injection test cases/Test 1_Operator Bypass $ne/
Test1_V1_Vulnerable_OperatorBypass_Success.png
Test1_V2_Vulnerable_OperatorBypass_Success.png
Test1_V3_Vulnerable_OperatorBypass_Success.png
Test1_V4_Vulnerable_OperatorBypass_Success.png
Test1_V5_Vulnerable_OperatorBypass_Success.png

MongoDB/Injection test cases/Test 2_Regex Targeting $regex/
Test2_V1_Vulnerable_Regex_Success.png
Test2_V2_Vulnerable_Regex_Success.png
Test2_V3_Vulnerable_Regex_Success.png
Test2_V4_Vulnerable_Regex_Success.png
Test2_V5_Vulnerable_Regex_Success.png

MongoDB/Injection test cases/Test 3_Blocked Operator Injection/
Test3_P1_Protected_Operator_Blocked.png
Test3_P2_Protected_Operator_Blocked.png
Test3_P3_Protected_Operator_Blocked.png
Test3_P4_Protected_Operator_Blocked.png
Test3_P5_Protected_Operator_Blocked.png

MongoDB/Injection test cases/Test 4_Blocked Dollar-Prefix Character/
Test4_P1_Protected_Operator_Blocked.png
Test4_P2_Protected_Operator_Blocked.png
Test4_P3_Protected_Operator_Blocked.png
Test4_P4_Protected_Operator_Blocked.png
Test4_P5_Protected_Operator_Blocked.png

MongoDB/Invalid Input Types/
Baseline4_InvalidTypes_1.png
Baseline4_InvalidTypes_2.png
Baseline4_InvalidTypes_3.png
Baseline4_InvalidTypes_4.png
Baseline4_InvalidTypes_5.png

MongoDB/Invalid Login/
Baseline1_InvalidLogin_1.png
Baseline1_InvalidLogin_2.png
Baseline1_InvalidLogin_3.png
Baseline1_InvalidLogin_4.png
Baseline1_InvalidLogin_5.png

MongoDB/Special-Character Input/
Baseline3_SpecialChar_1.png
Baseline3_SpecialChar_2.png
Baseline3_SpecialChar_3.png
Baseline3_SpecialChar_4.png
Baseline3_SpecialChar_5.png

MongoDB/Valid Login/
Baseline5_ValidLogin_1.png
Baseline5_ValidLogin_2.png
Baseline5_ValidLogin_3.png
Baseline5_ValidLogin_4.png
Baseline5_ValidLogin_5.png

MySQL files:

- Source Codes:
app.py
check_users.py
create_test_account.py
data_integrity_check.sql
test_connection.py
test_login_manipulation.py
test_password_verification.py
test_performance_flask.py
test_query_manipulation.py
update_user1_password.py

- Screenshot of Evidences:
MySQL/Evidence/Data_Integrity/
01_Total_Records_Before_After.png
02_User_Role_Distribution.png
03_Account_Status_Distribution.png
04_Duplicate_User_ID_Check.png

MySQL/Evidence/Login_Manipulation/
Login_Manipulation_Run1.png
Login_Manipulation_Run2.png
Login_Manipulation_Run3.png
Login_Manipulation_Run4.png
Login_Manipulation_Run5.png

MySQL/Evidence/Performance_Testing/
Perf_Vulnerable_and_Protected_20Runs.png
MySQL/Evidence/Query_Manipulation/
Query_Run1_Injection_Vulnerable.png
Query_Run1-5_Injection_Protected.png
Query_Run1-5_Normal_Protected.png
Query_Run15_Normal_Vulnerable.png
Query_Run2_Injection_Vulnerable.png
Query_Run3_Injection_Vulnerable.png
Query_Run4_Injection_Vulnerable.png
Query_Run5_Injection_Vulnerable.png

MySQL/Evidence/UNION_Injection/
UNION_Run1-5_Protected.png
UNION_Run1-5_Vulnerable.png

Hidden macOS System Files (safe to ignore/delete before uploading)
MySQL/.DS_Store
MySQL/Evidence/.DS_Store
MySQL/Evidence/Data_Integrity/.DS_Store
MySQL/Evidence/Login_Manipulation/.DS_Store
MySQL/Evidence/Performance_Testing/.DS_Store
MySQL/Evidence/Query_Manipulation/.DS_Store
MySQL/Evidence/UNION_Injection/.DS_Store
MySQL/Source_Code/.DS_Store 

NOTE: OneDrive Link to access Screenshot of results: https://imailsunwayedu-my.sharepoint.com/:f:/r/personal/24085888_imail_sunway_edu_my/_layouts/15/onedrive.aspx?id=%2Fpersonal%2F24085888%5Fimail%5Fsunway%5Fedu%5Fmy%2FDocuments%2FDatabase%20FA%20%28Results%29%2FEvidences&share=cgpTy2PDSYFKQr3aITZh%2DrWaEgUD%2DWjmQxQOqTmVv39h8kEmqQ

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
  - Access to the MongoDB Atlas cluster containing the security_experiment database and users collection (100 user records: user1–user100).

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

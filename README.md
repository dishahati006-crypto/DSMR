# DriveSmart – Driving School Management System Prototype

## 1. Project overview
DriveSmart is a Python + Streamlit prototype for demonstrating the main functions of a Driving School Management System.

### Modules included
1. Admin Dashboard
2. Student Registration
3. Course & Enrollment Management
4. Lesson Scheduling and Booking
5. Instructor Management
6. Vehicle Management
7. Billing & Payment Records (demo only)
8. Driving Test Scheduling and Result
9. Reports

**Important:** This is a college demonstration prototype. It stores demo data locally in `drivesmart_data.json`. It does not process real payments or connect to a government licence authority.

## 2. Software requirements
- Windows 10/11, Ubuntu, or macOS
- Python 3.10 or later
- Internet connection for the first-time package installation
- A web browser (Chrome, Edge, Firefox, etc.)

## 3. Installation procedure

### Step 1 – Extract the ZIP
Extract `DriveSmart_Driving_School_Prototype.zip` to a folder, for example:
`Desktop/DriveSmart_Driving_School_Prototype`

### Step 2 – Open a terminal in the project folder
**Windows:** Open the extracted folder, click the address bar, type `cmd`, and press Enter.

**Ubuntu/Linux:** Open Terminal and move to the folder. Example:
```bash
cd ~/Desktop/DriveSmart_Driving_School_Prototype
```

### Step 3 – (Recommended) Create a virtual environment
Windows:
```bash
py -m venv venv
venv\\Scripts\\activate
```
Ubuntu/Linux:
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 4 – Install required libraries
```bash
python -m pip install -r requirements.txt
```

### Step 5 – Run the prototype
```bash
python -m streamlit run app.py
```
A local web address will appear in the terminal (usually `http://localhost:8501`). Open it in your browser.

### Step 6 – Demonstrate the modules
1. Open **Students** and register a student.
2. Open **Courses & Enrollment** and enroll that student.
3. Open **Lessons & Scheduling** and book a lesson with an instructor and vehicle.
4. Add an instructor or vehicle from their respective sections.
5. Record a demo payment and show the generated receipt number.
6. Schedule a driving test and change its result to Passed or Failed.
7. Open **Dashboard** and **Reports** to show the updated counts and records.

## 4. How to stop the application
Go to the terminal and press `Ctrl + C`.

## 5. Data storage
- Data is saved in `drivesmart_data.json` in the same project folder.
- Data remains available when the app is closed and reopened.
- To reset the demo, stop the app and delete `drivesmart_data.json`. A fresh file is created when new data is saved.

## 6. Project folder structure
```text
DriveSmart_Driving_School_Prototype/
│
├── app.py                 # Main Python Streamlit application
├── requirements.txt       # Required Python libraries
├── README.md              # Full installation and usage procedure
├── PROJECT_REPORT.md      # Short project description for presentation
└── .gitignore             # Files not needed in GitHub
```

## 7. Uploading the project to GitHub
1. Sign in to GitHub and create a new repository named `DriveSmart-Driving-School-Prototype`.
2. Choose **Add file → Upload files**.
3. Upload `app.py`, `requirements.txt`, `README.md`, `PROJECT_REPORT.md`, and `.gitignore`.
4. Click **Commit changes**.
5. To run after downloading/cloning the repository, follow the installation steps above.

## 8. Common errors
- **`python` is not recognized:** Install Python and select “Add Python to PATH” during installation. On Windows, try `py` instead of `python`.
- **`No module named streamlit`:** Run `python -m pip install -r requirements.txt`.
- **Port 8501 is busy:** Run `python -m streamlit run app.py --server.port 8502`.
- **App does not open automatically:** Copy the `Local URL` shown in the terminal and paste it into your browser.

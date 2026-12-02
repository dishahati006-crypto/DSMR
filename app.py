import streamlit as st
import json
from pathlib import Path
from datetime import date
import pandas as pd

st.set_page_config(page_title="DriveSmart | Driving School Management", page_icon="🚗", layout="wide")

DATA_FILE = Path(__file__).parent / "drivesmart_data.json"
DEFAULT_DATA = {
    "students": [],
    "enrollments": [],
    "lessons": [],
    "instructors": ["Instructor 1", "Instructor 2"],
    "vehicles": ["Car 1", "Car 2"],
    "payments": [],
    "tests": []
}

def load_data():
    if DATA_FILE.exists():
        try:
            saved = json.loads(DATA_FILE.read_text(encoding="utf-8"))
            return {**DEFAULT_DATA, **saved}
        except (json.JSONDecodeError, OSError):
            st.warning("Saved data could not be read. Starting with empty demo data.")
    return json.loads(json.dumps(DEFAULT_DATA))

def save_data():
    DATA_FILE.write_text(json.dumps(st.session_state.db, indent=2, ensure_ascii=False), encoding="utf-8")

if "db" not in st.session_state:
    st.session_state.db = load_data()

db = st.session_state.db

def add_record(section, record):
    db[section].append(record)
    save_data()

def show_table(records, empty_message="No records available yet."):
    if records:
        st.dataframe(pd.DataFrame(records), use_container_width=True, hide_index=True)
    else:
        st.info(empty_message)

st.title("🚗 DriveSmart")
st.caption("Driving School Management System · College Demonstration Prototype")
st.info("Demo application only. It does not connect to real payment gateways or government licence systems.")

pages = [
    "Dashboard", "Students", "Courses & Enrollment", "Lessons & Scheduling",
    "Instructors", "Vehicles", "Payments", "Driving Tests", "Reports"
]
page = st.sidebar.radio("Navigation", pages)
st.sidebar.markdown("---")
st.sidebar.caption("DriveSmart · Prototype")

if page == "Dashboard":
    st.header("Admin Dashboard")
    cols = st.columns(5)
    metrics = [
        ("Students", len(db["students"])),
        ("Enrollments", len(db["enrollments"])),
        ("Lessons", len(db["lessons"])),
        ("Instructors", len(db["instructors"])),
        ("Vehicles", len(db["vehicles"]))
    ]
    for col, (label, value) in zip(cols, metrics):
        col.metric(label, value)
    st.subheader("System functions")
    st.write("Student registration · Course enrollment · Lesson scheduling · Instructor management · Vehicle management · Billing and payments · Driving tests · Reports")
    st.subheader("Recent lesson bookings")
    show_table(db["lessons"][-5:][::-1])

elif page == "Students":
    st.header("Student Registration")
    with st.form("student_form", clear_on_submit=True):
        name = st.text_input("Full name *")
        email = st.text_input("Email address *")
        phone = st.text_input("Phone number")
        submitted = st.form_submit_button("Register student")
    if submitted:
        if not name.strip() or not email.strip():
            st.error("Please enter the student's name and email.")
        elif any(s["Email"] == email.strip() for s in db["students"]):
            st.error("This email is already registered.")
        else:
            add_record("students", {"Name": name.strip(), "Email": email.strip(), "Phone": phone.strip(), "Status": "Registered"})
            st.success("Student registered successfully.")
    st.subheader("Registered students")
    show_table(db["students"])

elif page == "Courses & Enrollment":
    st.header("Course & Enrollment Management")
    fees = {"Beginner Driving Course": 5000, "Advanced Driving Course": 8000, "Two-Wheeler Course": 3000}
    st.subheader("Available courses and fees")
    st.table(pd.DataFrame([{"Course": k, "Fee (₹)": v} for k, v in fees.items()]))
    if not db["students"]:
        st.warning("Register at least one student before enrolling.")
    else:
        with st.form("enroll_form", clear_on_submit=True):
            student = st.selectbox("Student", [s["Name"] for s in db["students"]])
            course = st.selectbox("Driving course", list(fees.keys()))
            submitted = st.form_submit_button("Enroll student")
        if submitted:
            add_record("enrollments", {"Student": student, "Course": course, "Fee (₹)": fees[course], "Status": "Enrolled"})
            st.success("Student enrolled successfully.")
    st.subheader("Enrollment records")
    show_table(db["enrollments"])

elif page == "Lessons & Scheduling":
    st.header("Scheduling & Lesson Management")
    if not db["students"]:
        st.warning("Register a student before booking a lesson.")
    else:
        with st.form("lesson_form", clear_on_submit=True):
            student = st.selectbox("Student", [s["Name"] for s in db["students"]])
            lesson_date = st.date_input("Lesson date", min_value=date.today())
            instructor = st.selectbox("Instructor", db["instructors"])
            vehicle = st.selectbox("Vehicle", db["vehicles"])
            submitted = st.form_submit_button("Confirm lesson booking")
        if submitted:
            add_record("lessons", {"Student": student, "Date": str(lesson_date), "Instructor": instructor, "Vehicle": vehicle, "Status": "Booked"})
            st.success("Lesson booking confirmed.")
    st.subheader("Lesson bookings")
    show_table(db["lessons"])

elif page == "Instructors":
    st.header("Instructor Management")
    with st.form("instructor_form", clear_on_submit=True):
        name = st.text_input("Instructor name")
        submitted = st.form_submit_button("Add instructor")
    if submitted:
        if name.strip():
            db["instructors"].append(name.strip())
            save_data()
            st.success("Instructor added.")
        else:
            st.error("Enter an instructor name.")
    show_table([{"Instructor": x, "Status": "Available"} for x in db["instructors"]])

elif page == "Vehicles":
    st.header("Vehicle Management")
    with st.form("vehicle_form", clear_on_submit=True):
        name = st.text_input("Vehicle name / registration", placeholder="e.g. Car WB01AB1234")
        submitted = st.form_submit_button("Add vehicle")
    if submitted:
        if name.strip():
            db["vehicles"].append(name.strip())
            save_data()
            st.success("Vehicle added.")
        else:
            st.error("Enter a vehicle name or registration.")
    show_table([{"Vehicle": x, "Status": "Available"} for x in db["vehicles"]])

elif page == "Payments":
    st.header("Billing & Payment Management")
    if not db["students"]:
        st.warning("Register a student before recording a payment.")
    else:
        with st.form("payment_form", clear_on_submit=True):
            student = st.selectbox("Student", [s["Name"] for s in db["students"]])
            amount = st.number_input("Amount (₹)", min_value=1, step=100)
            submitted = st.form_submit_button("Record payment / generate receipt")
        if submitted:
            receipt_no = len(db["payments"]) + 1
            add_record("payments", {"Receipt": f"DS-{receipt_no:04d}", "Student": student, "Amount (₹)": int(amount), "Status": "Paid"})
            st.success(f"Payment recorded. Receipt DS-{receipt_no:04d} generated.")
    st.subheader("Payment records")
    show_table(db["payments"])

elif page == "Driving Tests":
    st.header("Driving Test & Licence Management")
    if not db["students"]:
        st.warning("Register a student before scheduling a test.")
    else:
        with st.form("test_form", clear_on_submit=True):
            student = st.selectbox("Student", [s["Name"] for s in db["students"]])
            test_date = st.date_input("Test date", min_value=date.today())
            submitted = st.form_submit_button("Schedule driving test")
        if submitted:
            add_record("tests", {"Student": student, "Test date": str(test_date), "Result": "Pending"})
            st.success("Driving test scheduled.")
    st.subheader("Driving test records")
    if db["tests"]:
        for i, item in enumerate(db["tests"]):
            c1, c2, c3 = st.columns([3, 2, 2])
            c1.write(f"**{item['Student']}** · {item['Test date']}")
            new_result = c2.selectbox("Result", ["Pending", "Passed", "Failed"], index=["Pending", "Passed", "Failed"].index(item["Result"]), key=f"test_{i}", label_visibility="collapsed")
            if new_result != item["Result"]:
                item["Result"] = new_result
                save_data()
            c3.write(item["Result"])
    else:
        st.info("No driving tests scheduled yet.")

elif page == "Reports":
    st.header("Reports")
    report_items = [
        ("Students", len(db["students"])), ("Enrollments", len(db["enrollments"])),
        ("Lessons", len(db["lessons"])), ("Instructors", len(db["instructors"])),
        ("Vehicles", len(db["vehicles"])), ("Payments", len(db["payments"])),
        ("Driving tests", len(db["tests"]))
    ]
    cols = st.columns(4)
    for i, (label, value) in enumerate(report_items):
        cols[i % 4].metric(label, value)
    st.subheader("All records")
    for section in ["students", "enrollments", "lessons", "payments", "tests"]:
        st.markdown(f"**{section.title()}**")
        show_table(db[section])
    if st.button("Download report as CSV"):
        rows = []
        for section in ["students", "enrollments", "lessons", "payments", "tests"]:
            for item in db[section]:
                rows.append({"Record type": section.title(), **item})
        csv = pd.DataFrame(rows).to_csv(index=False).encode("utf-8")
        st.download_button("Click to download CSV", csv, "drivesmart_report.csv", "text/csv")

import frappe
from frappe.utils import add_days, getdate, nowdate


def setup_demo(args):
	if args.get("setup_demo"):
		create_demo_data()

def create_demo_data():
	create_demo_patients()
	create_demo_practitioners()
	create_demo_appointment_types()
	create_demo_practitioner_schedules()
	create_demo_practitioner_availability()
	create_demo_appointments()
	create_demo_lab_test_templates()
	frappe.db.commit()
	print("Healthcare demo data created successfully!")


def create_demo_patients():
	patients = [
		{"first_name": "Rahul", "last_name": "Sharma", "sex": "Male", "dob": "1990-05-15", "mobile": "9876543210", "blood_group": "B Positive"},
		{"first_name": "Priya", "last_name": "Nair", "sex": "Female", "dob": "1985-11-22", "mobile": "9845001234", "blood_group": "O Positive"},
		{"first_name": "Amit", "last_name": "Verma", "sex": "Male", "dob": "2000-03-10", "mobile": "9123456789", "blood_group": "A Positive"},
		{"first_name": "Sneha", "last_name": "Pillai", "sex": "Female", "dob": "1995-07-30", "mobile": "9988776655", "blood_group": "AB Positive"},
		{"first_name": "Karthik", "last_name": "Raja", "sex": "Male", "dob": "1978-01-18", "mobile": "9876001122", "blood_group": "O Negative"},
		{"first_name": "Divya", "last_name": "Menon", "sex": "Female", "dob": "2002-09-05", "mobile": "9001234567", "blood_group": "A Negative"},
		{"first_name": "Suresh", "last_name": "Kumar", "sex": "Male", "dob": "1965-12-01", "mobile": "9111222333", "blood_group": "B Negative"},
		{"first_name": "Anitha", "last_name": "Rajan", "sex": "Female", "dob": "1992-04-18", "mobile": "9444555666", "blood_group": "AB Negative"},
	]
	for p in patients:
		if not frappe.db.exists("Patient", {"first_name": p["first_name"], "last_name": p["last_name"]}):
			frappe.get_doc({
				"doctype": "Patient",
				"first_name": p["first_name"],
				"last_name": p["last_name"],
				"sex": p["sex"],
				"dob": p["dob"],
				"mobile": p["mobile"],
				"blood_group": p["blood_group"],
			}).insert(ignore_permissions=True)
			print(f"  Created patient: {p['first_name']} {p['last_name']}")


def create_demo_practitioners():
	practitioners = [
		{"first_name": "Dr. Anjali", "last_name": "Mehta", "department": "Cardiology", "gender": "Female"},
		{"first_name": "Dr. Rohan", "last_name": "Iyer", "department": "Orthopaedics", "gender": "Male"},
		{"first_name": "Dr. Sunita", "last_name": "Das", "department": "Maternity", "gender": "Female"},
		{"first_name": "Dr. Vikram", "last_name": "Nair", "department": "Neurology", "gender": "Male"},
		{"first_name": "Dr. Preethi", "last_name": "Sharma", "department": "Dermatology", "gender": "Female"},
		{"first_name": "Dr. Arjun", "last_name": "Pillai", "department": "Gastroenterology", "gender": "Male"},
	]
	for p in practitioners:
		if not frappe.db.exists("Healthcare Practitioner", {"first_name": p["first_name"], "last_name": p["last_name"]}):
			frappe.get_doc({
				"doctype": "Healthcare Practitioner",
				"first_name": p["first_name"],
				"last_name": p["last_name"],
				"department": p["department"],
				"gender": p["gender"],
			}).insert(ignore_permissions=True)
			print(f"  Created practitioner: {p['first_name']} {p['last_name']}")


def create_demo_appointment_types():
	types = [
		{"appointment_type": "General Consultation", "default_duration": 15},
		{"appointment_type": "Follow Up", "default_duration": 10},
		{"appointment_type": "Emergency", "default_duration": 30},
		{"appointment_type": "Lab Review", "default_duration": 10},
		{"appointment_type": "New Patient", "default_duration": 20},
	]
	for t in types:
		if not frappe.db.exists("Appointment Type", t["appointment_type"]):
			frappe.get_doc({
				"doctype": "Appointment Type",
				"appointment_type": t["appointment_type"],
				"default_duration": t["default_duration"],
			}).insert(ignore_permissions=True)
			print(f"  Created appointment type: {t['appointment_type']}")


def create_demo_practitioner_schedules():
	schedules = [
		{
			"schedule_name": "Morning Schedule",
			"time_slots": [
				{"day": "Monday",    "from_time": "09:00:00", "to_time": "13:00:00", "duration": 15, "maximum_appointments": 16},
				{"day": "Tuesday",   "from_time": "09:00:00", "to_time": "13:00:00", "duration": 15, "maximum_appointments": 16},
				{"day": "Wednesday", "from_time": "09:00:00", "to_time": "13:00:00", "duration": 15, "maximum_appointments": 16},
				{"day": "Thursday",  "from_time": "09:00:00", "to_time": "13:00:00", "duration": 15, "maximum_appointments": 16},
				{"day": "Friday",    "from_time": "09:00:00", "to_time": "13:00:00", "duration": 15, "maximum_appointments": 16},
			],
		},
		{
			"schedule_name": "Evening Schedule",
			"time_slots": [
				{"day": "Monday",    "from_time": "17:00:00", "to_time": "20:00:00", "duration": 15, "maximum_appointments": 12},
				{"day": "Wednesday", "from_time": "17:00:00", "to_time": "20:00:00", "duration": 15, "maximum_appointments": 12},
				{"day": "Friday",    "from_time": "17:00:00", "to_time": "20:00:00", "duration": 15, "maximum_appointments": 12},
			],
		},
		{
			"schedule_name": "Weekend Schedule",
			"time_slots": [
				{"day": "Saturday", "from_time": "10:00:00", "to_time": "14:00:00", "duration": 20, "maximum_appointments": 12},
				{"day": "Sunday",   "from_time": "10:00:00", "to_time": "13:00:00", "duration": 20, "maximum_appointments": 9},
			],
		},
	]
	for s in schedules:
		if not frappe.db.exists("Practitioner Schedule", s["schedule_name"]):
			frappe.get_doc({
				"doctype": "Practitioner Schedule",
				"schedule_name": s["schedule_name"],
				"time_slots": [
					{
						"doctype": "Healthcare Schedule Time Slot",
						"day": slot["day"],
						"from_time": slot["from_time"],
						"to_time": slot["to_time"],
						"duration": slot["duration"],
						"maximum_appointments": slot["maximum_appointments"],
					}
					for slot in s["time_slots"]
				],
			}).insert(ignore_permissions=True)
			print(f"  Created practitioner schedule: {s['schedule_name']}")

def create_demo_practitioner_availability():
	practitioners = frappe.db.get_all("Healthcare Practitioner", fields=["name"], limit=3)
	if not practitioners:
		print("  Skipping practitioner availability - no practitioners found")
		return

	today = getdate(nowdate())

	availabilities = [
		{
			"practitioner": practitioners[0].name,
			"title": "Morning Availability",
			"type": "Available",
			"status": "Active",
			"start_date": today,
			"end_date": add_days(today, 30),
			"start_time": "09:00:00",
			"end_time": "13:00:00",
			"repeat": "Weekly",
			"monday": 1, "tuesday": 0, "wednesday": 1,
			"thursday": 0, "friday": 1, "saturday": 0, "sunday": 0,
		},
		{
			"practitioner": practitioners[1].name if len(practitioners) > 1 else practitioners[0].name,
			"title": "Afternoon Availability",
			"type": "Available",
			"status": "Active",
			"start_date": today,
			"end_date": add_days(today, 30),
			"start_time": "14:00:00",
			"end_time": "18:00:00",
			"repeat": "Weekly",
			"monday": 0, "tuesday": 1, "wednesday": 0,
			"thursday": 1, "friday": 0, "saturday": 0, "sunday": 0,
		},
		{
			"practitioner": practitioners[2].name if len(practitioners) > 2 else practitioners[0].name,
			"title": "Weekend Availability",
			"type": "Available",
			"status": "Active",
			"start_date": today,
			"end_date": add_days(today, 30),
			"start_time": "10:00:00",
			"end_time": "14:00:00",
			"repeat": "Weekly",
			"monday": 0, "tuesday": 0, "wednesday": 0,
			"thursday": 0, "friday": 0, "saturday": 1, "sunday": 0,
		},
	]

	for a in availabilities:
		if not frappe.db.exists("Practitioner Availability", {
			"practitioner": a["practitioner"],
			"start_date": a["start_date"],
			"start_time": a["start_time"],
		}):
			frappe.get_doc({
				"doctype": "Practitioner Availability",
				"scope_type": "Healthcare Practitioner",
				"scope": a["practitioner"],
				"practitioner": a["practitioner"],
				"title": a["title"],
				"type": a["type"],
				"status": a["status"],
				"start_date": a["start_date"],
				"end_date": a["end_date"],
				"start_time": a["start_time"],
				"end_time": a["end_time"],
				"repeat": a["repeat"],
				"monday": a["monday"],
				"tuesday": a["tuesday"],
				"wednesday": a["wednesday"],
				"thursday": a["thursday"],
				"friday": a["friday"],
				"saturday": a["saturday"],
				"sunday": a["sunday"],
			}).insert(ignore_permissions=True)
			print(f"  Created availability: {a['title']} for {a['practitioner']}")


def create_demo_appointments():
	practitioner = frappe.db.get_value("Healthcare Practitioner", {}, "name")
	patient = frappe.db.get_value("Patient", {}, "name")
	appointment_type = frappe.db.get_value("Appointment Type", {}, "name")
	if not (practitioner and patient and appointment_type):
		print("  Skipping appointments")
		return
	today = getdate(nowdate())
	appointments = [
		{"days_offset": 0,  "time": "09:00:00", "status": "Open"},
		{"days_offset": 0,  "time": "10:00:00", "status": "Open"},
		{"days_offset": 1,  "time": "11:00:00", "status": "Open"},
		{"days_offset": -1, "time": "09:30:00", "status": "Closed"},
		{"days_offset": -2, "time": "14:00:00", "status": "Closed"},
	]
	for appt in appointments:
		appt_date = add_days(today, appt["days_offset"])
		if not frappe.db.exists("Patient Appointment", {
			"practitioner": practitioner,
			"appointment_date": appt_date,
			"appointment_time": appt["time"],
		}):
			frappe.get_doc({
				"doctype": "Patient Appointment",
				"patient": patient,
				"practitioner": practitioner,
				"appointment_type": appointment_type,
				"appointment_date": appt_date,
				"appointment_time": appt["time"],
				"status": appt["status"],
			}).insert(ignore_permissions=True)
			print(f"  Created appointment on {appt_date} at {appt['time']}")


def create_demo_lab_test_templates():
	templates = [
		{"lab_test_name": "Complete Blood Count (CBC)", "lab_test_code": "CBC", "lab_test_group": "Laboratory", "department": "Haematology",  "result_in_days": 1, "is_billable": 1, "lab_test_rate": 500},
		{"lab_test_name": "Blood Glucose Fasting",       "lab_test_code": "BGF", "lab_test_group": "Laboratory", "department": "Biochemistry", "result_in_days": 1, "is_billable": 1, "lab_test_rate": 200},
		{"lab_test_name": "Urine Routine",               "lab_test_code": "UR",  "lab_test_group": "Laboratory", "department": "Pathology",    "result_in_days": 1, "is_billable": 1, "lab_test_rate": 150},
		{"lab_test_name": "Thyroid Function Test",       "lab_test_code": "TFT", "lab_test_group": "Laboratory", "department": "Biochemistry", "result_in_days": 2, "is_billable": 1, "lab_test_rate": 800},
		{"lab_test_name": "Lipid Profile",               "lab_test_code": "LP",  "lab_test_group": "Laboratory", "department": "Biochemistry", "result_in_days": 1, "is_billable": 1, "lab_test_rate": 600},
	]
	for t in templates:
		if not frappe.db.exists("Lab Test Template", t["lab_test_name"]) and not frappe.db.exists("Item", t["lab_test_code"]):
			frappe.get_doc({
				"doctype": "Lab Test Template",
				"lab_test_name": t["lab_test_name"],
				"lab_test_code": t["lab_test_code"],
				"lab_test_group": t["lab_test_group"],
				"department": t["department"],
				"result_in_days": t["result_in_days"],
				"is_billable": t["is_billable"],
				"lab_test_rate": t["lab_test_rate"],
			}).insert(ignore_permissions=True)
			print(f"  Created lab test template: {t['lab_test_name']}")

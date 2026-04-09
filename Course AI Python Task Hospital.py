class User :
    def __init__(self, userID, username, password, email) :
        self.userID = userID
        self.username = username
        self.password = password
        self.email = email
    def login(self) :
        print(f"User loged in : {self.username}")
    def logout(self) :
        print(f"User loged out : {self.username}")
    def changepassword(self, new_password) :
        self.password = new_password
        print("The password has been changed")
        
class Doctor(User) :
    def __init__(self, userID, username, password, email, doctorID, specialization, qualifications) :
        User.__init__(self, userID, username, password, email)
        self.doctorID = doctorID
        self.specialization = specialization
        self.qualifications = qualifications
    def diagnose(self) :
        print(f"The Doctor Diagnoses the patient : {self.username}")
    def prescribe(self) :
        print(f"The Doctor Prescribe the Treatment : {self.username} ")
    def viewmedicalrecords(self) :
        print("The Doctor View Medical Records")
    def updatepatientchart(self) :
        print("The Patient chart updated successfully")
class Nurse(User) :
    
    def __init__(self, userID, username, password, email, nurseID, assignedward):
        User.__init__(self, userID, username, password, email)
        self.nurseID = nurseID
        self.assignedward = assignedward
    def recordvitals(self) :
        print(f"The Nurse {self.username} records vitals {self.assignedward}")
    def administermeds(self):
        print("The Nurse give the medicine to the patient")
    def updatestatus(self):
        print("The patient status updated")
    def viewpatientvitals(self):
        print("The Nurse view patient vitals")
        
class Receptionist(User) :
    def registerpatient(self) :
        print("The Receptionist registerpatient ")
    def scheduleappointment(self):
        print("The Receptionist register new appointment to the patient")
    def managebilling(self):
        print("The Receptionist manage billing")
    def viewappointments(self):
        print("The Receptionist view appointments")
        
class Patient(User) :
    def viewmyprofile(self):
        print(f"Hi,{self.username}, view your profile")
    def requestappt(self):
        print("The request has been sent")
    def viewmyrecords(self) :
        print(f"The patient view his records : {self.username}")
    def paybill(self):
        print("The bill payed")
        
class Adminmanager(User) :
    def manageusers(self):
        print("The Manager manage users accounts")
    def configureroles(self):
        print("The Manager configure the rules")
    def generatereports(self):
        print("The Manager generate reports")
    def monitorlogs(self) :
        print(f"The manager monitor logs : {self.username}")
        
doc = Doctor("D1", "Dr-Mohamed", "pass123", "mohamed@gmail.com", "D5", "surgery", "md")
doc.login()
doc.diagnose()
doc.prescribe()
doc.viewmedicalrecords()
doc.updatepatientchart()
doc.logout()
rec = Receptionist("R1", "Reception-Esraa", "789", "esraa@gmail.com")
rec.login()
rec.registerpatient()
rec.scheduleappointment()
rec.viewappointments()
rec.managebilling()
rec.logout()
nurse = Nurse("N1", "Nurse-lara", "258", "lara@gmail.com", "N3", "Ward_A")
nurse.login()          
nurse.recordvitals()   
nurse.administermeds() 
nurse.updatestatus()    
nurse.viewpatientvitals()
nurse.logout()
pat = Patient("P1", "Omar", "369", "omar@gmail.com")
pat.login()
pat.viewmyprofile()
pat.requestappt()
pat.viewmyrecords()
pat.paybill()
pat.logout()
admin = Adminmanager("Owner", "Admin-Ahmed", "456", "ahmed@gmail.com")
admin.login()
admin.manageusers()
admin.configureroles()  
admin.generatereports()
admin.monitorlogs()
admin.logout()














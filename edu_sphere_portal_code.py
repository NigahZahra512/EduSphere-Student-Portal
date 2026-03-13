import streamlit as st

Users ={
    "admin" : "12345",
    "teacher" : "abcd",
}
    

class person():
    def __init__(self,name,id):
        self.name = name
        self.id = id


class Student(person):
    def __init__(self,name,id,course,marks):
        super().__init__(name,id)
        self.course = course
        self.marks = marks
        

    def grade(self):
        if self.marks >= 90:
            return"A+"
        elif self.marks >= 80:
            return"A"
        elif self.marks >= 70:
            return"B+"
        elif self.marks >= 60:
            return"B"
        elif self.marks >= 50:
            return"C"
        else:
            return"D"

# Dictionary to store students

if "students" not in st.session_state:
    st.session_state.students = {}

# Login Section

st.title("---EduSphere Portal---")

if "login_status" not in st.session_state:
    st.session_state.login_status = False

if not st.session_state.login_status:
    u = st.text_input("Enter User-name :").strip()
    p = st.text_input("Enter Password :", type="password").strip()
    
    if st.button("Login"):
        if Users.get(u) != p:
            st.error("Login Failed!")
        else:
            st.success("Login Successful ")
            st.session_state.login_status = True

# Menu Section

if st.session_state.login_status:
    
    choice = st.selectbox("Choose :", ["Select","1 Add Students","2 View Students","3 Search Student","4 Exit"])
    
 
# Add Students
   
    if choice == "1 Add Students":
        name = st.text_input("Name :")
        sid = st.text_input("ID :")
        course = st.text_input("Course :")
        marks = st.number_input("Marks :", min_value=0, max_value=100, step=1)
        
        if st.button("Add Student"):
            if sid in st.session_state.students:
                st.warning("Student ID already exists")
            else:
                st.session_state.students[sid] = Student(name, sid, course, marks)
                st.success("Student Added")
    
 
    elif choice == "2 View Students":
        if not st.session_state.students:
            st.info("No students added yet")
        else:
            for s in st.session_state.students.values():
                st.write(s.id, s.name, s.course, s.marks, "Grade:", s.grade())
    
  
    elif choice == "3 Search Student":
        sid = st.text_input("Enter ID: ")
        if st.button("Search Student"):
            s = st.session_state.students.get(sid)
            if s:
                st.write(s.name, s.course, s.marks, "Grade:", s.grade())
            else:
                st.warning("Student not found")
  
    elif choice == "4 Exit":
        st.info("Program Ended")
        st.session_state.login_status = False
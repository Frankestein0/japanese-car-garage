import streamlit as st
import requests, json

services = ["pannelbeating", "painting", "mechanical repairs", "welding", "service maintenance", "consultation", "wiring"]
system = ["Toyota", "Honda", "Nissan", "Mazda", "Mitsubishi", "Subaru", "Suzuki", "Isuzu"]

st.title("JAPANESE CAR GARAGE AUTOMOTIVE AND MECHANICAL SERVICES")

name = st.text_input("Enter your name:")
phone = st.text_input("Enter your phone number:")
email = st.text_input("Enter your email address:")
service_choice = st.selectbox("Select a service:", services)
system_choice = st.selectbox("Select a system:", system)

if st.button("Book Service"):
    if name and phone and email and "@"  in email and "." in email:
        data = json.dumps({"access_key": "4cb0c543-132c-4466-9e12-5b18f9e773ea", "Subject": "New Garage Booking", "name": name, "phone": phone, "email": email, "service":  service_choice, "car_system": system_choice})
        try:
            r = requests.post("https://formssubmitt.co/ajax/abdulmalikfrankestein@gmail.com", json=data)
            st.write(r.text)
            st.success("Booking confirmed! We will contact you shortly through SMS or  email.")
            st.write("Name:", name)
            st.write("Phone:", phone)
            st.write("Email:", email)
            st.write("Service:", service)
            st.write("Service:", service_choice)
        except Exception as e:
            st.error(e)
        else:
            st.error("Please fill all fields correctly.")
            

import streamlit as st
import urllib.request, json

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
        data = json.dumps({"access_key": "4cb0c543-132c-4466-9e12-5b18f9e773ea", "Subject": "New Garage Booking", "name": name, "phone": phone, "email": email, "service":  service_choice, "car_system": system_choice}).encode()
        req = urllib.request.Request("https://api.web3forms.com/submit", data=data, headers={"Content-Type": "application/json", "Accept": "application/json", "User-Agent": "Mozilla/5.0"})
        try:
            urllib.request.urlopen(req)
            st.success("Booking confirmed! We will contact you shortly through SMS or  email.")
            st.write("Name:", name)
            st.write("Phone:", phone)
            st.write("Email:", email)
            st.write("Service:", service)
            st.write("System:", service_choice)
        except Exception as e:
            st.error("Booking failed, please try again.")
        else:
            st.error("Please fill all fields correctly.")
            

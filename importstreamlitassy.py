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
        data = json.dumps({"access_key": "New Garage Booking", "name": name, "phone": phone, "email": email, "service":  service_choice, "car_system": system_choice}).encode()
        req = urllib.request.Request("https://api.web3forms.com/submit", data=data, headers={"Content-Type": "application/json"})
        try:
            urllib.request.urlopen(req)
            st.success("Booking confirmed! We will contact you shortly through SMS or  email.")
            st.write("Nmae:", name)
            st.write("Phone:", phone)
        except Exception as e:
            st.error("Please fill all fields correctly.")

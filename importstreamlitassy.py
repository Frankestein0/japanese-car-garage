import streamlit as st

services = ["pannelbeating", "painting", "mechanical repairs", "welding", "service maintenance", "consultation", "wiring"]
system = ["Toyota", "Honda", "Nissan", "Mazda", "Mitsubishi", "Subaru", "Suzuki", "Isuzu"]

st.title("JAPANESE CAR GARAGE AUTOMOTIVE AND MECHANICAL SERVICES")

name = st.text_input("Enter your name:")
phone = st.text_input("Enter your phone number:")
email = st.text_input("Enter your email address:")
service_choice = st.selectbox("Select a service:", services)
system_choice = st.selectbox("Select a system:", system)

if st.button("Book Service"):
    if name and phone and email and "@" in email and "." in email:
        st.success("Booking confirmed! We will contact you shortly through SMS or email.")
        st.write("Name:", name)
        st.write("Phone:", phone)
        st.write("Email:", email)
        st.write("Service:", service_choice)
        st.write("System:", system_choice)
    else:
        st.error("Invalid input. Please ensure all fields are filled correctly.")
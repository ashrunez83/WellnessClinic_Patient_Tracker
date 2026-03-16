import streamlit as st
import requests


API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Wellness Clinic",
    layout="wide"
)

st.title("Wellness Clinic Patient Tracker")
st.write("Search for a patient")

#Search box
search_name = st.text_input("Patient Name")

if st.button("Search"):

    response = requests.get(
        f"{API_URL}/search_patients",
        params={"name": search_name}
    )
    if response.status_code == 200:
        st.session_state["patients"] = response.json()

if "patients" in st.session_state:
    patients = st.session_state["patients"]

    if patients:
        st.subheader("Results")

        for p in patients:

            if st.button(
                 f"{p['first_name']} {p['last_name']}", 
                 key=f"patient_{p["patient_id"]}"
            ):
                    st.session_state["selected_patient"] = p["patient_id"]

        else:
            st.warning("No patients found")

if "selected_patient" in st.session_state:
    st.header("Patient Profile")

    patient_id = st.session_state["selected_patient"]

    response = requests.get(
        f"{API_URL}/patient_overview",
        params={"patient_id": patient_id}
    )
    patient_data = response.json()
    patient = patient_data[0]

    st.subheader(f"{patient['first_name']} {patient['last_name']}")

    col1, col2 = st.columns(2)

    with col1:
         st.write("**Drug:**", patient["drug_name"])
         st.write("**Last Injection:**", patient["last_injection"])
         st.write("**Next Injection Due:**", patient["next_injection_due"])

    with col2:
         st.write("**Last Lab:**", patient["last_injection"])
         st.write("**Next Lab Due :**", patient["next_lab_due"])
               
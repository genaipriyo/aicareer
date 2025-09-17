from google import genai
import streamlit as st
advisor = genai.Client(api_key="AIzaSyADPQpx3AqVNVOSKM35MxPxwQRjdBqS0Pw")
st.title("Sample page")
age=st.text_input("what is your age")
qualification = st.text_input("What is your qualification")
designation = st.text_input ("wht is your current deggnation")
skills = st.text_input("what are your skills")
experience = st.text_input("mention your experience")
interest = st.text_input("what is your interest")
goals = st.text_input("what are your career goals")
location = st.text_input("what is current location")
prompt = f""" you are an expert career advisor. give career 
         advice based on input.
        age : {age}
        qualification : {qualification}
        designation : {designation}
        skills : {skills}
        experience : {experience}
        interest : {interest}
        goals : {goals}
        location : {location}
        """
if st.button("submit") :
    response = advisor.models.generate_content(
            model="gemini-1.5-flash",
            contents=prompt
        )
    st.write(response.text)

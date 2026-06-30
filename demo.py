import streamlit as st


if st.text_input("please create a new passowrd : ", type="password") == st.text_input("please Confirm your password : ", type="password"): 
    st.success("Password Matched")
elif st.text_input("please rwrite one more new passowrd : ", type="password") == st.text_input("please Confirm your password : ", type="password"):
    st.success("Password Matched")
else:
    st.error("Password Missmatched")    


    
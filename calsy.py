import streamlit as st
st.title("Calculator")
num1=st.number_input("enter first number!")
num2=st.number_input("enter second number!")
if st.button("ADD"):
    ans=num1+num2
    st.subheader(ans)
elif st.button("SUB"):
    ans=num1-num2
    st.subheader(ans)
elif st.button("mul"):
    ans=num1*num2
    st.subheader(ans)
elif st.button("divison"):
    ans=num1/num2
    st.subheader(ans)
else :
    st.button("mod")
    ans=num1%num2
    st.subheader(ans)
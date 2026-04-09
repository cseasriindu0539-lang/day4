import streamlit as st
st.title("student percentage calculator")
sub1=st.number_input("enter the  subject 1 marks")
sub2=st.number_input("enter the  subject 2 marks")
sub3=st.number_input("enter the  subject 3 marks")
sub4=st.number_input("enter the  subject 4 marks")
sub5=st.number_input("enter the  subject 5 marks")
total=sub1+sub2+sub3+sub4+sub5
if st.button("percentage"):
    ans=(total/500)*100
    st.write(ans)
import streamlit as st
st.title("image gallary")
img=st.file_uploader("upload an image ! ")
if img :
    st.image(img)

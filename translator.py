import streamlit as st
from deep_translator import GoogleTranslator
st.title("language translator ")
text=st.text_area("enter your text ")
lang={
    "Hindi":"hi",
    "Telugu":"te",
    "Tamil":"ta",
    "kannada":"kn",
    "bengali":"bn",
    "marathi":"mr",
    "punjabi":"pa"

}
dst=st.selectbox("select your language",list(lang.keys()))
if st.button("Translate"):
    gt=GoogleTranslator(source='auto',target=lang[dst])
    result=gt.translate(text)
    st.write(result)
 
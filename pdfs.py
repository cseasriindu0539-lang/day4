import streamlit as st
from PIL import Image
import io
st.title("pdf uploader")
pdff=st.file_uploader("upload an image! ")
if pdff:
    st.image(pdff)
def image_to_pdf(img):
    img=Image.open(img)
    pdf_temp=io.BytesIO()
    img.convert("RGB").save(pdf_temp,format='PDF')
    return pdf_temp
if st.button("convert to pdf"):
    pdf_temp=image_to_pdf(pdff)
    st.download_button(label="download.pdf",data=pdf_temp,file_name="image.pdf")
from stegano import lsb
from PIL import Image
import io
import streamlit as st

st.set_page_config(page_title="steganoger project", page_icon="#", layout="centered")

menu = st.sidebar.selectbox("choos your option", ("Hiding Text", "Reveal Text"))


if menu == "Hiding Text":
    uplloaded_file = st.file_uploader("uploud your pic", type=("png", "jpg", "jpeg"))
    secret_msg = st.text_area("Enter your Text: ")

    if uplloaded_file and secret_msg :
        Image = Image.open(uplloaded_file)

        secret_img = lsb.hide(Image, secret_msg)

        buffer = io.BytesIO()

        secret_img.save(buffer, format="PNG")

        st.success("Hifing Operation Done Succcesfully")


        st.download_button(
            label="Download new image",
            data=buffer.getvalue(),
            file_name="secret_image.png",
            mime='image/png'

        )
elif menu == "Reveal Text":
    secret_file_uploaded = st.file_uploader("chooos new picture", type=["png"])
    image = Image.open(secret_file_uploaded)

    if st.button("Etract"):

        hide_msg = lsb.reveal(image)

        if hide_msg:

            st.success('massege extracte successfully')
            st.code(hide_msg)

        # else:
            # st.error("picture not found")
            



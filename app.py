import streamlit as st
import qrcode
from qrcode.image.styledpil import StyledPilImage
from qrcode.image.styles.moduledrawers import RoundedModuleDrawer, SquareModuleDrawer, CircleModuleDrawer
from PIL import Image
import io

st.set_page_config(page_title="QR Code Generator", page_icon="🔲", layout="centered")

st.title("🔲 QR Code Generator")
st.markdown("Generate a custom QR code for any URL, text, or data.")

with st.form("qr_form"):
    data = st.text_area("Content", placeholder="Enter a URL, text, phone number, etc.", height=100)

    col1, col2 = st.columns(2)
    with col1:
        fill_color = st.color_picker("QR Color", value="#000000")
        box_size = st.slider("Box Size", min_value=5, max_value=20, value=10)
    with col2:
        back_color = st.color_picker("Background Color", value="#FFFFFF")
        border = st.slider("Border (quiet zone)", min_value=1, max_value=10, value=4)

    style = st.selectbox(
        "Module Style",
        options=["Square", "Rounded", "Circle"],
        index=0,
    )

    error_correction = st.selectbox(
        "Error Correction Level",
        options=["Low (7%)", "Medium (15%)", "Quartile (25%)", "High (30%)"],
        index=1,
        help="Higher levels allow the QR code to be read even if partially damaged.",
    )

    submitted = st.form_submit_button("Generate QR Code", use_container_width=True)

if submitted:
    if not data.strip():
        st.error("Please enter some content to encode.")
    else:
        ec_map = {
            "Low (7%)": qrcode.constants.ERROR_CORRECT_L,
            "Medium (15%)": qrcode.constants.ERROR_CORRECT_M,
            "Quartile (25%)": qrcode.constants.ERROR_CORRECT_Q,
            "High (30%)": qrcode.constants.ERROR_CORRECT_H,
        }

        drawer_map = {
            "Square": SquareModuleDrawer(),
            "Rounded": RoundedModuleDrawer(),
            "Circle": CircleModuleDrawer(),
        }

        qr = qrcode.QRCode(
            error_correction=ec_map[error_correction],
            box_size=box_size,
            border=border,
        )
        qr.add_data(data.strip())
        qr.make(fit=True)

        img = qr.make_image(
            image_factory=StyledPilImage,
            module_drawer=drawer_map[style],
            fill_color=fill_color,
            back_color=back_color,
        )

        buf = io.BytesIO()
        img.save(buf, format="PNG")
        buf.seek(0)

        st.success("QR code generated!")
        st.image(buf, caption="Your QR Code", use_container_width=False)

        buf.seek(0)
        st.download_button(
            label="⬇️ Download QR Code (PNG)",
            data=buf,
            file_name="qrcode.png",
            mime="image/png",
            use_container_width=True,
        )

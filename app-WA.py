
import streamlit as st
import pandas as pd
import urllib.parse

st.set_page_config(page_title="iCore WhatsApp", layout="wide")

# -----------------------------
# WHATSAPP STYLE CSS
# -----------------------------

css = """
<style>

.stApp {
    background-color: #e5ddd5;
}

[data-testid="stSidebar"] {
    background-color: #111b21;
    color: white;
}

.main-container {
    background-color: #efeae2;
    border-radius: 12px;
    padding: 20px;
}

.chat-header {
    background-color: #075E54;
    color: white;
    padding: 15px;
    border-radius: 10px 10px 0px 0px;
    font-size: 22px;
    font-weight: bold;
}

.chat-box {
    background-color: #dcf8c6;
    padding: 15px;
    border-radius: 10px;
    margin-top: 10px;
    color: black;
    font-size: 15px;
}

.info-box {
    background-color: white;
    padding: 15px;
    border-radius: 10px;
    margin-top: 10px;
}

.stButton>button {
    background-color: #25D366;
    color: white;
    border-radius: 30px;
    border: none;
    font-weight: bold;
    width: 100%;
    height: 50px;
}

h1,h2,h3 {
    color: #111b21;
}

</style>
"""

st.markdown(css, unsafe_allow_html=True)

# -----------------------------
# HEADER
# -----------------------------

st.markdown(
    """
    <div class="chat-header">
    iCore - ElementFlow WhatsApp Channel
    </div>
    """,
    unsafe_allow_html=True
)

left, right = st.columns([1.3,1])

# -----------------------------
# LEFT SIDE
# -----------------------------

with left:

    st.markdown("## Submit Core")

    dealer_name = st.text_input("Garage / Dealer Name")
    mobile = st.text_input("Mobile Number")
    location = st.text_input("Location")

    product = st.selectbox(
        "Product",
        [
            "Alternator",
            "Starter Motor",
            "Turbocharger",
            "ECU",
            "Battery",
            "Gearbox"
        ]
    )

    brand = st.selectbox(
        "Brand",
        [
            "Bosch",
            "Valeo",
            "Denso",
            "Delphi",
            "Other"
        ]
    )

    year = st.number_input(
        "Year of Manufacture",
        min_value=1980,
        max_value=2035,
        value=2019
    )

    condition = st.radio(
        "Condition",
        [
            "Working",
            "Non Working"
        ]
    )

    visible_damage = st.radio(
        "Visible Damage",
        [
            "Yes",
            "No"
        ]
    )

    damage_type = st.multiselect(
        "Damage Type",
        [
            "Broken Housing",
            "Burnt",
            "Corrosion",
            "Leakage",
            "Cracked",
            "Rust"
        ]
    )

    quantity = st.number_input(
        "Quantity",
        min_value=1,
        value=1
    )

    message = f"""
iCore - ElementFlow Core Submission

Name: {dealer_name}
Mobile: {mobile}
Location: {location}

Product: {product}
Brand: {brand}
Year: {year}

Condition: {condition}
Visible Damage: {visible_damage}
Damage Type: {", ".join(damage_type)}

Quantity: {quantity}
"""

    st.markdown(
        f"""
        <div class="chat-box">
        {message.replace(chr(10), "<br>")}
        </div>
        """,
        unsafe_allow_html=True
    )

    encoded_message = urllib.parse.quote(message)

    whatsapp_number = "919999999999"

    whatsapp_url = f"https://wa.me/{whatsapp_number}?text={encoded_message}"

    st.link_button(
        "Send to WhatsApp",
        whatsapp_url
    )

# -----------------------------
# RIGHT SIDE
# -----------------------------

with right:

    st.markdown("## Live Incoming Messages")

    messages = [
        ("08:32 AM", "Alternator", "Bosch", "Gurgaon"),
        ("08:36 AM", "Battery", "Valeo", "Pune"),
        ("08:41 AM", "ECU", "Denso", "Noida"),
        ("08:44 AM", "Turbocharger", "Bosch", "Chennai")
    ]

    for msg in messages:

        st.markdown(
            f"""
            <div class="info-box">
            <b>{msg[0]}</b><br>
            Product: {msg[1]}<br>
            Brand: {msg[2]}<br>
            Location: {msg[3]}
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("## Collection Analytics")

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Cores", "125")
    c2.metric("Working", "74")
    c3.metric("Damaged", "51")

    st.success("WhatsApp Collection Network Active")

import streamlit as st
import re

st.set_page_config(page_title="CyberShield", page_icon="🛡", layout="wide")

st.title("🛡 CyberShield")
st.subheader("ICT FOR CYBERSECURITY")

st.markdown("---")

st.header("🔒 Password Strength Checker")

password = st.text_input("Enter a password", type="password")

if password:

    score = 0

    if len(password) >= 8:
        score += 1

    if re.search(r"[A-Z]", password):
        score += 1

    if re.search(r"[a-z]", password):
        score += 1

    if re.search(r"\d", password):
        score += 1

    if re.search(r"[@$!%*?&]", password):
        score += 1

    if score <= 2:
        st.error("Weak Password")

    elif score <= 4:
        st.warning("Medium Password")

    else:
        st.success("Strong Password")

st.markdown("---")

st.header("🎣 Phishing Detector")

url = st.text_input("Paste a URL")

if url:

    suspicious = ["login", "verify", "free", "secure", "update"]

    if "@" in url or any(word in url.lower() for word in suspicious):

        st.error("Suspicious URL")

    else:

        st.success("URL Looks Safe")

st.markdown("---")

st.header("🦠 Malware Detector")

filename = st.text_input("Enter filename")

if filename:

    dangerous = [".exe", ".bat", ".vbs", ".scr", ".ps1"]

    if any(filename.lower().endswith(x) for x in dangerous):

        st.error("Potential Malware")

    else:

        st.success("Safe File")

st.markdown("---")

st.header("🔐 Hacker Detection")

attempts = st.number_input(
    "Enter failed login attempts",
    min_value=0,
    step=1
)

if attempts:

    if attempts < 5:

        st.success("Safe")

    elif attempts < 10:

        st.warning("Suspicious")

    else:

        st.error("High Risk")

st.markdown("---")

st.header("🏭 Industry Benefits")

st.write("🏦 Banking - Prevents fraud")

st.write("🏥 Healthcare - Protects patient records")

st.write("🛒 E-commerce - Secures transactions")

st.write("🎓 Education - Protects student data")

st.write("🏛 Government - Protects citizen information")

st.markdown("---")

st.header("📊 Cyber Facts")

st.write("95% of cyberattacks occur due to human error")

st.write("Every 39 seconds a cyberattack happens")

st.write("80% of breaches involve weak passwords")

st.markdown("---")

st.header("👥 Group Members")

st.write("Muhammad Sameer - 25-ME-151")

st.write("Shabaz Malik - 25-ME-155")

st.write("Zain Abbas - 25-ME-159")


import streamlit as st
import pandas as pd

st.set_page_config(page_title="IIoT Cyber Security Risk Assessment Tool", layout="wide")

st.title("Cyber Security Risk Assessment Tool for Industrial IoT (IIoT)")

st.markdown("""
### Developed By
- Muhammad Sameer Niaz (25-ME-151)
- Muhammad Shahbaz Malik (25-ME-155)
- Zain Abbas (25-ME-159)

**Department of Mechanical Engineering – UET Taxila**
""")

st.header("Device Risk Assessment")

device = st.text_input("Device Name")
weak_passwords = st.checkbox("Weak Passwords")
unencrypted_comm = st.checkbox("Unencrypted Communication")
outdated_firmware = st.checkbox("Outdated Firmware")
open_ports = st.checkbox("Open Ports")
no_segmentation = st.checkbox("No Network Segmentation")

if st.button("Calculate Risk"):
    score = 0
    if weak_passwords:
        score += 20
    if unencrypted_comm:
        score += 20
    if outdated_firmware:
        score += 20
    if open_ports:
        score += 20
    if no_segmentation:
        score += 20

    if score <= 30:
        level = "Low Risk"
    elif score <= 70:
        level = "Medium Risk"
    else:
        level = "High Risk"

    st.subheader("Assessment Result")
    st.write(f"**Device:** {device}")
    st.write(f"**Risk Score:** {score}/100")
    st.write(f"**Risk Level:** {level}")

    recommendations = []
    if weak_passwords:
        recommendations.append("Use strong passwords and MFA.")
    if unencrypted_comm:
        recommendations.append("Enable encrypted communication (TLS/VPN).")
    if outdated_firmware:
        recommendations.append("Update device firmware regularly.")
    if open_ports:
        recommendations.append("Close unnecessary ports.")
    if no_segmentation:
        recommendations.append("Implement network segmentation.")

    if recommendations:
        st.subheader("Recommendations")
        for rec in recommendations:
            st.write("•", rec)

st.header("Risk Levels")
df = pd.DataFrame({
    "Risk Level": ["Low", "Medium", "High"],
    "Score Range": ["0-30", "31-70", "71-100"]
})
st.table(df)

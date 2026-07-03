import streamlit as st

from utils.helper import load_hospitals
from utils.safety_score import calculate_score

st.set_page_config(page_title="Hospital Comparison", page_icon="⚖️")

st.title("⚖️ Compare Hospitals")

hospitals = load_hospitals()

hospital_names = [hospital["name"] for hospital in hospitals]

col1, col2 = st.columns(2)

with col1:
    first = st.selectbox(
        "Select First Hospital",
        hospital_names,
        key="first"
    )

with col2:
    second = st.selectbox(
        "Select Second Hospital",
        hospital_names,
        index=1,
        key="second"
    )

if first != second:

    h1 = next(h for h in hospitals if h["name"] == first)
    h2 = next(h for h in hospitals if h["name"] == second)

    score1 = calculate_score(h1)
    score2 = calculate_score(h2)

    c1, c2 = st.columns(2)

    with c1:

        st.subheader(h1["name"])

        st.metric("⭐ Rating", h1["rating"])
        st.metric("Pregnancy Score", f"{score1}/100")

        st.write("### Facilities")

        st.write("👩‍⚕️ Gynecologist" if h1["gynecologist"] else "❌ Gynecologist")
        st.write("👶 NICU" if h1["nicu"] else "❌ NICU")
        st.write("🚑 Ambulance" if h1["ambulance"] else "❌ Ambulance")
        st.write("🚻 Washroom" if h1["washroom"] else "❌ Washroom")
        st.write("♿ Wheelchair" if h1["wheelchair"] else "❌ Wheelchair")
        st.write("💊 Pharmacy" if h1["pharmacy"] else "❌ Pharmacy")

    with c2:

        st.subheader(h2["name"])

        st.metric("⭐ Rating", h2["rating"])
        st.metric("Pregnancy Score", f"{score2}/100")

        st.write("### Facilities")

        st.write("👩‍⚕️ Gynecologist" if h2["gynecologist"] else "❌ Gynecologist")
        st.write("👶 NICU" if h2["nicu"] else "❌ NICU")
        st.write("🚑 Ambulance" if h2["ambulance"] else "❌ Ambulance")
        st.write("🚻 Washroom" if h2["washroom"] else "❌ Washroom")
        st.write("♿ Wheelchair" if h2["wheelchair"] else "❌ Wheelchair")
        st.write("💊 Pharmacy" if h2["pharmacy"] else "❌ Pharmacy")

    st.divider()

    if score1 > score2:

        st.success(f"🏆 Recommended Hospital: **{h1['name']}**")

    elif score2 > score1:

        st.success(f"🏆 Recommended Hospital: **{h2['name']}**")

    else:

        st.info("Both hospitals have similar Pregnancy Safety Scores.")
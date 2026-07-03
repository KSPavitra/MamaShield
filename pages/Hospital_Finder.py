import streamlit as st

from utils.helper import load_hospitals
from utils.safety_score import calculate_score
from database.db import add_review, get_reviews


def hospital_page():

    st.title("🏥 Pregnancy-Friendly Hospital Finder")

    st.write("Find the best hospitals for expecting mothers.")

    city = st.text_input(
        "Enter City",
        "Bengaluru"
    )

    hospital_list = load_hospitals()

    found = False

    for hospital in hospital_list:

        if city.lower() in hospital["city"].lower():

            found = True

            score = calculate_score(hospital)

            with st.container(border=True):

                st.subheader(hospital["name"])

                st.write("📍 **Address:**", hospital["address"])
                st.write("📞 **Phone:**", hospital["phone"])
                st.write("⭐ **Rating:**", hospital["rating"])
                st.write("🚗 **Distance:**", hospital["distance"])

                st.progress(score / 100)

                if score >= 90:
                    st.success(f"🟢 Pregnancy Safety Score : {score}/100")
                elif score >= 75:
                    st.warning(f"🟠 Pregnancy Safety Score : {score}/100")
                else:
                    st.error(f"🔴 Pregnancy Safety Score : {score}/100")

                st.markdown("### 🏥 Facilities")

                if hospital["gynecologist"]:
                    st.write("👩‍⚕️ Gynecologist Available")

                if hospital["nicu"]:
                    st.write("👶 NICU Available")

                if hospital["ambulance"]:
                    st.write("🚑 24×7 Ambulance")

                if hospital["washroom"]:
                    st.write("🚻 Clean Washrooms")

                if hospital["wheelchair"]:
                    st.write("♿ Wheelchair Accessible")

                if hospital["parking"]:
                    st.write("🅿 Parking Available")

                if hospital["pharmacy"]:
                    st.write("💊 Pharmacy Available")

                st.write(f"👥 Crowd Level : **{hospital['crowd']}**")

                st.link_button(
                    "📍 Open in Google Maps",
                    hospital["maps"]
                )

                st.divider()

                st.subheader("⭐ Add Your Review")

                username = st.text_input(
                    "Your Name",
                    key=f"name_{hospital['name']}"
                )

                rating = st.slider(
                    "Hospital Rating",
                    1,
                    5,
                    5,
                    key=f"rating_{hospital['name']}"
                )

                review = st.text_area(
                    "Write your Review",
                    key=f"review_{hospital['name']}"
                )

                if st.button(
                    "Submit Review",
                    key=f"submit_{hospital['name']}"
                ):

                    if username.strip() == "" or review.strip() == "":

                        st.warning("Please enter your name and review.")

                    else:

                        add_review(
                            hospital["name"],
                            username,
                            rating,
                            review
                        )

                        st.success("✅ Review Submitted Successfully!")

                st.divider()

                st.subheader("💬 Community Reviews")

                reviews = get_reviews(hospital["name"])

                if len(reviews) == 0:

                    st.info("No reviews available.")

                else:

                    for user, stars, text in reviews:

                        st.markdown(f"**👤 {user}**")
                        st.write("⭐" * stars)
                        st.write(text)
                        st.divider()

    if not found:

        st.error("❌ No hospitals found for this city.")
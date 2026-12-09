# app.py
# Job of this file: the WEBSITE part.
# It shows the form, takes the student's answers, and displays the results.
# Run it with:  py -m streamlit run app.py

import pandas as pd
import streamlit as st

from matcher import find_matches

# ---------- Page title ----------
st.set_page_config(page_title="Global Scholar", page_icon="🎓")
st.title("🎓 Global Scholar")
st.write("Enter your details and find scholarships you may qualify for.")


# ---------- Load the scholarship data ----------
@st.cache_data  # remembers the file so it isn't re-read on every click
def load_data():
    return pd.read_csv("Data/scholarships.csv")


try:
    scholarships = load_data()
except FileNotFoundError:
    st.error("Could not find Data/scholarships.csv — check the file is in the Data folder.")
    st.stop()

if (scholarships["verified"] == "no").any():
    st.warning("Some scholarships in the database are examples, not verified real data yet.")


# ---------- The form ----------
with st.form("student_form"):
    percentage = st.number_input("Your percentage", min_value=0, max_value=100, value=80)
    degree = st.selectbox("Degree you want to study", ["Bachelor"])
    st.caption("Currently the database only includes Bachelor's scholarships. Master's and PhD are coming soon.")
    field = st.selectbox(
        "Your field", ["Computer Science", "Engineering", "Business", "Medicine", "Other"]
    )
    funding = st.selectbox("Funding you need", ["Fully Funded", "Full Tuition", "Partial"])

    countries = sorted(scholarships["country"].unique())
    chosen_countries = st.multiselect("Countries (leave empty for all)", countries)

    submitted = st.form_submit_button("Find Scholarships")


# ---------- When the button is pressed ----------
if submitted:
    student = {
        "percentage": percentage,
        "degree": degree,
        "field": field,
        "funding": funding,
    }

    data = scholarships
    if chosen_countries:
        data = data[data["country"].isin(chosen_countries)]

    results = find_matches(student, data)

    if not results:
        st.info("No matching scholarships found. Try changing your choices.")
    else:
        st.success(f"Found {len(results)} matching scholarship(s)!")

        for r in results:
            s = r["scholarship"]
            st.subheader(f"{s['name']} — {r['score']}/100 ({r['label']})")
            st.write(f"🏫 {s['university']}, {s['country']}")
            st.write(f"💰 {s['funding']}   |   📅 Deadline: {s['deadline']}")
            st.progress(r["score"] / 100)
            with st.expander("Details: English test, SAT, visa, housing, stipend, insurance"):
                st.write(f"🗣️ English test: {s['ielts_required']}")
                st.write(f"📝 SAT / entry test: {s['sat_required']}")
                st.write(f"🛂 Visa support: {s['visa_support']}")
                st.write(f"🏠 Housing: {s['housing']}")
                st.write(f"💶 Stipend: {s['monthly_stipend']}")
                st.write(f"🩺 Insurance: {s['insurance']}")
            with st.expander("Why this matches you"):
                for line in r["explanation"]:
                    st.write(line)
            st.markdown(f"[Official website]({s['website']})")
            st.divider()

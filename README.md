# 🎓 GlobalScholar: AI Scholarship Finder

🔗 **Live app:** https://globalscholar-finder.streamlit.app

A beginner-built Python tool that helps students find scholarships that match their academic profile and funding needs, and explains why each one is a match.

## 📌 About the Project

I am building this project while learning Python. Like many students, I found it hard to find scholarships I actually qualify for, so I decided to build a tool that does the checking for me.

I built the first version with help from an AI assistant, then worked through the code to understand it and continue improving it myself.

## ✅ What It Does Now

A student enters:
- Academic percentage
- Degree level (Bachelor, Master or PhD)
- Field of study
- Funding needed
- Preferred countries (optional)

The app then:
1. **Removes scholarships the student is not eligible for** (marks too low, wrong degree level, or wrong field).
2. **Gives each remaining scholarship a score out of 100.**
3. **Sorts them from best match to weakest**, with a clear explanation of the score.
4. **Shows extra details** for each scholarship: English test, entry test, visa support, housing, stipend and insurance.

## 📊 Matching System (100 points)

| Check | Points |
|---|---:|
| Meets the minimum percentage | 30 |
| Degree level matches | 20 |
| Field matches (exact = 30, open to any field = 20) | 30 |
| Funding matches what the student needs | 20 |
| **Total** | **100** |

80+ = Excellent Match, 60–79 = Good Match.

The rules are transparent, so users can see exactly why a scholarship was recommended.

## 🔎 How It Works

```
Student Profile
      ↓
Eligibility Checks
      ↓
Matching & Scoring
      ↓
Ranked Scholarships with Explanations
```

## 🛠️ Technologies

- **Python**: eligibility and matching logic
- **pandas**: reading the scholarship data
- **Streamlit**: web application
- **CSV**: scholarship database
- **Git & GitHub**: version control

## 📁 Project Structure

```
app.py               Streamlit web app
eligibility.py       Eligibility rules
matcher.py           Scoring and ranking
test_matcher.py      Tests the logic without the website
Data/scholarships.csv  Scholarship database
```

## ▶️ How to Run It Locally

```
py -m pip install -r requirements.txt
py test_matcher.py
py -m streamlit run app.py
```

## 🚧 Current Status

**Completed**
- Eligibility checks and 100-point matching algorithm
- Streamlit web interface
- Scholarship database with 16 scholarships from 10 countries
- Public live demo

**In Progress**
- Verifying every scholarship against its official website
- Learning Python fundamentals through CS50P

**Planned**
- AI-written explanations of why each scholarship matches
- Filters for English test, entry test and deadline
- 30–50 verified scholarships
- n8n automation for keeping scholarship data up to date
- Testing with different student profiles

## 📚 What I Am Learning

Python (variables, conditions, loops, functions, lists and dictionaries), working with CSV data, filtering and scoring algorithms, Streamlit, and Git/GitHub.

Next: APIs, AI integration and automation.

## ⚠️ Disclaimer

Scholarship requirements and deadlines change. Always check the official university or scholarship website before applying.

---
**Status:** 🚧 Work in progress, built for learning
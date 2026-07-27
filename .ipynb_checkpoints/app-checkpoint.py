import streamlit as st
import pandas as pd
import plotly.express as px

from utils.parser import (
    extract_pdf_text,
    extract_docx_text,
    extract_txt_text
)

from utils.preprocessing import clean_text
from utils.helper import semantic_score
from utils.skill_match import skill_match
from utils.ats_calculator import calculate_ats_score
from utils.category_predictor import predict_category


# ----------------------------------------------------
# PAGE CONFIG
# ----------------------------------------------------

st.set_page_config(
    page_title="AI Resume Screening System",
    page_icon="🤖",
    layout="wide"
)

# ----------------------------------------------------
# TITLE
# ----------------------------------------------------

st.title("🤖 AI Resume Screening System")

st.markdown("""
### AI Powered Resume Screening & Candidate Ranking

This system performs:

- 📄 Resume Parsing
- 🧠 Semantic Similarity
- 🛠 Skill Matching
- 📊 ATS Score Calculation
- 🤖 Resume Category Prediction
- 🏆 Candidate Ranking
""")

st.divider()

# ----------------------------------------------------
# SIDEBAR
# ----------------------------------------------------

with st.sidebar:

    st.header("📌 Instructions")

    st.info("""
1. Upload Job Description

2. Upload one or more Resumes

3. Click Analyze

4. View Rankings

5. Download CSV Report
""")

    st.success("""
Supported Files

✔ PDF

✔ DOCX

✔ TXT (JD)
""")

# ----------------------------------------------------
# FILE UPLOAD
# ----------------------------------------------------

jd_file = st.file_uploader(
    "📄 Upload Job Description",
    type=["pdf", "docx", "txt"]
)

resume_files = st.file_uploader(
    "📂 Upload Resume(s)",
    type=["pdf", "docx"],
    accept_multiple_files=True
)

# ----------------------------------------------------
# READ JOB DESCRIPTION
# ----------------------------------------------------

def read_job_description(file):

    if file.name.endswith(".pdf"):
        return extract_pdf_text(file)

    elif file.name.endswith(".docx"):
        return extract_docx_text(file)

    elif file.name.endswith(".txt"):
        return extract_txt_text(file)

    return ""

# ----------------------------------------------------
# ANALYZE BUTTON
# ----------------------------------------------------

if st.button("🚀 Analyze Resumes"):

    if jd_file is None:

        st.error("Please upload Job Description.")

        st.stop()

    if len(resume_files) == 0:

        st.error("Please upload at least one Resume.")

        st.stop()

    # ---------------- READ JD ----------------

    jd_text = read_job_description(jd_file)

    jd_clean = clean_text(jd_text)

    results = []

    progress = st.progress(0)
    # ----------------------------------------------------
    # PROCESS EACH RESUME
    # ----------------------------------------------------

    for index, resume in enumerate(resume_files):

        # ------------ READ RESUME ------------

        if resume.name.endswith(".pdf"):

            resume_text = extract_pdf_text(resume)

        elif resume.name.endswith(".docx"):

            resume_text = extract_docx_text(resume)

        else:

            continue

        # ------------ CLEAN TEXT ------------

        resume_clean = clean_text(resume_text)

        # ------------ SEMANTIC SCORE ------------

        semantic = semantic_score(
            resume_clean,
            jd_clean
        )

        # ------------ SKILL MATCH ------------

        skills = skill_match(
            resume_clean,
            jd_clean
        )

        skill_score = skills["score"]

        matched_skills = ", ".join(
            skills["matched_skills"]
        )

        missing_skills = ", ".join(
            skills["missing_skills"]
        )

        # ------------ CATEGORY PREDICTION ------------

        category = predict_category(
            resume_clean
        )

        # ------------ ATS SCORE ------------

        ats = calculate_ats_score(
            semantic,
            skill_score,
            resume_clean
        )

        # ------------ RESUME LENGTH ------------

        resume_length = len(
            resume_clean.split()
        )

        # ------------ STORE RESULT ------------

        results.append({

            "Resume": resume.name,

            "Predicted Category": category,

            "ATS Score": ats,

            "Semantic Score": round(
                semantic,
                2
            ),

            "Skill Match (%)": round(
                skill_score,
                2
            ),

            "Resume Length": resume_length,

            "Matched Skills": matched_skills,

            "Missing Skills": missing_skills

        })

        progress.progress(
            (index + 1) / len(resume_files)
        )

    # ----------------------------------------------------
    # CREATE DATAFRAME
    # ----------------------------------------------------

    df = pd.DataFrame(results)

    df = df.sort_values(
        by="ATS Score",
        ascending=False
    ).reset_index(drop=True)

    df.insert(
        0,
        "Rank",
        range(1, len(df) + 1)
    )

    st.success("✅ Resume Screening Completed Successfully!")

    st.divider()
    # ----------------------------------------------------
    # BEST CANDIDATE
    # ----------------------------------------------------

    st.subheader("🏆 Best Candidate")

    best = df.iloc[0]

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Candidate",
            best["Resume"]
        )

    with col2:
        st.metric(
            "ATS Score",
            f"{best['ATS Score']}%"
        )

    with col3:
        st.metric(
            "Category",
            best["Predicted Category"]
        )

    with col4:
        st.metric(
            "Skill Match",
            f"{best['Skill Match (%)']}%"
        )

    st.divider()

    # ----------------------------------------------------
    # RANKING TABLE
    # ----------------------------------------------------

    st.subheader("📋 Resume Ranking")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # ----------------------------------------------------
    # ATS SCORE CHART
    # ----------------------------------------------------

    st.subheader("📊 ATS Score Comparison")

    fig1 = px.bar(
        df,
        x="Resume",
        y="ATS Score",
        color="ATS Score",
        text="ATS Score"
    )

    fig1.update_traces(
        textposition="outside"
    )

    fig1.update_layout(
        xaxis_title="Resume",
        yaxis_title="ATS Score",
        height=500
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

    st.divider()

    # ----------------------------------------------------
    # SEMANTIC SCORE
    # ----------------------------------------------------

    st.subheader("🧠 Semantic Similarity")

    fig2 = px.line(
        df,
        x="Resume",
        y="Semantic Score",
        markers=True
    )

    fig2.update_layout(
        height=500
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

    st.divider()

    # ----------------------------------------------------
    # SKILL MATCH
    # ----------------------------------------------------

    st.subheader("🛠 Skill Match")

    fig3 = px.bar(
        df,
        x="Resume",
        y="Skill Match (%)",
        color="Skill Match (%)",
        text="Skill Match (%)"
    )

    fig3.update_traces(
        textposition="outside"
    )

    fig3.update_layout(
        height=500
    )

    st.plotly_chart(
        fig3,
        use_container_width=True
    )

    st.divider()

    # ----------------------------------------------------
    # CATEGORY DISTRIBUTION
    # ----------------------------------------------------

    st.subheader("📂 Resume Categories")

    category_df = (
        df["Predicted Category"]
        .value_counts()
        .reset_index()
    )

    category_df.columns = [
        "Category",
        "Count"
    ]

    fig4 = px.pie(
        category_df,
        names="Category",
        values="Count",
        hole=0.45
    )

    st.plotly_chart(
        fig4,
        use_container_width=True
    )

    st.divider()
    # ----------------------------------------------------
    # DOWNLOAD REPORT
    # ----------------------------------------------------

    st.subheader("📥 Download Report")

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="📄 Download CSV Report",
        data=csv,
        file_name="resume_ranking.csv",
        mime="text/csv"
    )

    st.divider()

    # ----------------------------------------------------
    # AI RECOMMENDATION
    # ----------------------------------------------------

    st.subheader("🤖 AI Recommendation")

    if best["ATS Score"] >= 90:

        st.success(f"""
### ⭐ Excellent Candidate

**Resume :** {best["Resume"]}

**Predicted Role :** {best["Predicted Category"]}

Recommendation:

✔ Shortlist Immediately

✔ Schedule Technical Interview

✔ Strong Match for Job Description
""")

    elif best["ATS Score"] >= 75:

        st.info(f"""
### 👍 Good Candidate

**Resume :** {best["Resume"]}

**Predicted Role :** {best["Predicted Category"]}

Recommendation:

✔ Suitable for Interview

✔ Review Missing Skills
""")

    elif best["ATS Score"] >= 60:

        st.warning(f"""
### ⚠ Average Candidate

**Resume :** {best["Resume"]}

Recommendation:

✔ Needs Resume Improvement

✔ Improve Missing Skills
""")

    else:

        st.error(f"""
### ❌ Weak Candidate

**Resume :** {best["Resume"]}

Recommendation:

✔ Not Recommended

✔ Improve Resume & Skills
""")

    st.divider()

    # ----------------------------------------------------
    # PROJECT SUMMARY
    # ----------------------------------------------------

    st.subheader("📊 Project Summary")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric(
            "Total Resumes",
            len(df)
        )

    with c2:
        st.metric(
            "Average ATS",
            round(df["ATS Score"].mean(),2)
        )

    with c3:
        st.metric(
            "Highest ATS",
            round(df["ATS Score"].max(),2)
        )

    with c4:
        st.metric(
            "Lowest ATS",
            round(df["ATS Score"].min(),2)
        )

    st.divider()

    # ----------------------------------------------------
    # TOP 5 CANDIDATES
    # ----------------------------------------------------

    st.subheader("🏅 Top Candidates")

    st.dataframe(
        df.head(5),
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # ----------------------------------------------------
    # SEARCH CANDIDATE
    # ----------------------------------------------------

    st.subheader("🔍 Search Candidate")

    search = st.text_input("Enter Resume Name")

    if search:

        filtered = df[
            df["Resume"].str.contains(
                search,
                case=False,
                na=False
            )
        ]

        if len(filtered):

            st.dataframe(
                filtered,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.warning("No Candidate Found.")

    st.divider()

    # ----------------------------------------------------
    # FOOTER
    # ----------------------------------------------------

    st.markdown(
        """
---
### 🤖 AI Resume Screening System

Developed using:

- Python
- Streamlit
- Scikit-learn
- Plotly
- NLP

Made with ❤️
"""
    )
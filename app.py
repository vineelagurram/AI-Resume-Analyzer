import streamlit as st
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from skills import extract_skills

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("AI Resume Analyzer & Job Matcher")
st.caption("Developed by Vineela Gurram")

st.write("Compare your resume with a job description.")

resume = st.file_uploader("Upload your resume (PDF)", type=["pdf"])

job_description = st.text_area(
    "Paste the job description",
    height=250
)

if st.button("Analyze Resume", type="primary"):

    if resume is None or not job_description.strip():
        st.warning("Please upload a resume and job description.")
        st.stop()

    try:
        reader = PdfReader(resume)

        resume_text = " ".join(
            page.extract_text() or ""
            for page in reader.pages
        )

        if not resume_text.strip():
            st.warning("No readable text found in the PDF.")
            st.stop()

        # Text similarity
        vectorizer = TfidfVectorizer(stop_words="english")

        vectors = vectorizer.fit_transform(
            [resume_text, job_description]
        )

        similarity = cosine_similarity(
            vectors[0], vectors[1]
        )[0][0] * 100

        # Skill analysis
        resume_skills = extract_skills(resume_text)
        required_skills = extract_skills(job_description)

        matching_skills = resume_skills & required_skills
        missing_skills = required_skills - resume_skills

        coverage = (
            len(matching_skills) / len(required_skills) * 100
            if required_skills else None
        )

        coverage_text = (
            f"{coverage:.2f}%"
            if coverage is not None else "N/A"
        )

        st.success("Resume analysis completed!")
        st.header("Analysis Results")

        col1, col2, col3 = st.columns(3)

        col1.metric("Text Similarity", f"{similarity:.2f}%")
        col2.metric("Skill Coverage", coverage_text)
        col3.metric(
            "Matching Skills",
            f"{len(matching_skills)}/{len(required_skills)}"
        )

        if coverage is not None:
            st.progress(float(coverage / 100))

        left, right = st.columns(2)

        with left:
            st.subheader("✅ Matching Skills")

            for skill in sorted(matching_skills):
                st.success(skill)

            if not matching_skills:
                st.info("No matching skills detected.")

        with right:
            st.subheader("⚠️ Missing Keywords")

            for skill in sorted(missing_skills):
                st.warning(skill)

            if not missing_skills and required_skills:
                st.success("All detected job skills are present.")

        st.header("Resume Recommendations")

        if missing_skills:
            st.write(
                "Include these keywords only if you have "
                "relevant experience:"
            )

            for skill in sorted(missing_skills):
                st.write(f"- {skill}")

        elif required_skills:
            st.write("All recognized job skills are present.")

        else:
            st.info("No recognized job skills were found.")

        # Generate downloadable report
        report = "\n".join([
            "AI RESUME ANALYSIS REPORT",
            "Developed by Vineela Gurram",
            "",
            f"Text Similarity: {similarity:.2f}%",
            f"Skill Coverage: {coverage_text}",
            "",
            "MATCHING SKILLS:",
            ", ".join(sorted(matching_skills)) or "None",
            "",
            "MISSING KEYWORDS:",
            ", ".join(sorted(missing_skills)) or "None",
            "",
            "RECOMMENDATIONS:",
            "Include missing skills only if you have "
            "genuine experience.",
            "",
            "This is not an official ATS assessment."
        ])

        st.download_button(
            label="Download Analysis Report",
            data=report,
            file_name="resume_analysis_report.txt",
            mime="text/plain",
            on_click="ignore"
        )

        st.caption(
            "Scores are estimates based on text similarity "
            "and recognized skill keywords."
        )

        with st.expander("View Extracted Resume Text"):
            st.write(resume_text)

    except Exception as error:
        st.error(f"Unable to analyze resume: {error}")
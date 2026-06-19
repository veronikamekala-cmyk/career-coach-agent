
import streamlit as st
import matplotlib.pyplot as plt

from roadmap_generator import generate_roadmap
from resume_analyzer import analyze_resume
from job_matcher import match_job
from memory import save_memory, load_memory
from report_generator import create_pdf_report
from interview_coach import generate_interview_questions

st.set_page_config(
    page_title="AI Career Coach Agent",
    page_icon="🚀",
    layout="centered"
)

st.title("🚀 AI Career Coach Agent")
st.subheader("Your AI-powered career planning assistant")

menu = st.sidebar.selectbox(
    "Choose Feature",
    [
        "Career Roadmap",
        "Resume Analyzer",
        "Job Match Analyzer",
        "Interview Coach",
        "Saved Profile"
    ]
)

# ================= CAREER ROADMAP =================

if menu == "Career Roadmap":

    st.header("Career Roadmap Generator")

    goal = st.text_input("Career Goal")
    skills = st.text_area("Current Skills")

    def plot_skill_gap():
        labels = ["Python", "ML", "DL", "MLOps", "Cloud"]
        values = [80, 60, 40, 30, 20]

        fig, ax = plt.subplots()
        ax.bar(labels, values)
        ax.set_title("Skill Gap Analysis")
        ax.set_ylabel("Skill Level")
        st.pyplot(fig)

    if st.button("Generate Roadmap"):

        if not goal or not skills:
            st.warning("Please enter both Career Goal and Skills.")

        else:
            with st.spinner("Generating roadmap..."):

                try:
                    save_memory({
                        "goal": goal,
                        "skills": skills
                    })

                    result = generate_roadmap(goal, skills)

                    st.success("Roadmap generated!")
                    st.write(result)

                    plot_skill_gap()

                    pdf_file = create_pdf_report(
                        goal,
                        skills,
                        result
                    )

                    with open(pdf_file, "rb") as file:
                        st.download_button(
                            label="📄 Download Career Report",
                            data=file,
                            file_name="career_report.pdf",
                            mime="application/pdf"
                        )

                except Exception as e:
                    st.error(f"Error: {e}")

# ================= RESUME ANALYZER =================

elif menu == "Resume Analyzer":

    st.header("Resume Analyzer")

    resume = st.text_area("Paste Resume")

    if st.button("Analyze Resume"):

        if not resume:
            st.warning("Please paste your resume.")

        else:
            with st.spinner("Analyzing resume..."):

                try:
                    result = analyze_resume(resume)

                    st.success("Analysis complete!")
                    st.write(result)

                except Exception as e:
                    st.error(f"Error: {e}")

# ================= JOB MATCH ANALYZER =================

elif menu == "Job Match Analyzer":

    st.header("Job Match Analyzer")

    resume = st.text_area("Resume")
    job = st.text_area("Job Description")

    if st.button("Calculate Match"):

        if not resume or not job:
            st.warning("Please fill both Resume and Job Description.")

        else:
            with st.spinner("Calculating match score..."):

                try:
                    result = match_job(resume, job)

                    st.success("Match analysis complete!")
                    st.write(result)

                except Exception as e:
                    st.error(f"Error: {e}")

# ================= INTERVIEW COACH =================

elif menu == "Interview Coach":

    st.header("AI Interview Coach")

    role = st.text_input("Target Role")

    if st.button("Generate Questions"):

        if not role:
            st.warning("Please enter a target role.")

        else:
            with st.spinner("Generating interview questions..."):

                try:
                    result = generate_interview_questions(role)

                    st.success("Questions generated!")
                    st.write(result)

                except Exception as e:
                    st.error(f"Error: {e}")

# ================= SAVED PROFILE =================

elif menu == "Saved Profile":

    st.header("Saved Profile")

    memory = load_memory()

    if memory:
        st.json(memory)
    else:
        st.info("No saved profile found yet.")
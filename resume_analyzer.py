from career_agent import ask_agent

def analyze_resume(resume_text):

    prompt = f"""
    Analyze this resume.

    Give:

    1. Strengths
    2. Weaknesses
    3. Missing Skills
    4. ATS Score (out of 100)
    5. Improvement Suggestions

    Resume:
    {resume_text}
    """

    return ask_agent(prompt)
from career_agent import ask_agent

def match_job(resume, job_description):

    prompt = f"""
    Compare the resume with the job description.

    Provide:

    1. Match Score (0-100)
    2. Matching Skills
    3. Missing Skills
    4. Improvement Suggestions
    5. Learning Roadmap

    Resume:
    {resume}

    Job Description:
    {job_description}
    """

    return ask_agent(prompt)
from career_agent import ask_agent

def generate_interview_questions(goal):

    prompt = f"""
    Generate 10 interview questions for:

    {goal}

    Include:
    - Technical Questions
    - Behavioral Questions
    - Scenario Based Questions
    """

    return ask_agent(prompt)
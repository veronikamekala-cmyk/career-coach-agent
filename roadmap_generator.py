from career_agent import ask_agent

def generate_roadmap(goal, skills):

    prompt = f"""
    You are an expert career coach.

    Career Goal:
    {goal}

    Current Skills:
    {skills}

    Create:

    1. Skill Gap Analysis
    2. 3 Month Learning Roadmap
    3. Weekly Study Plan
    4. 3 Portfolio Projects
    5. Interview Preparation Plan
    """

    return ask_agent(prompt)
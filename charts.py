import matplotlib.pyplot as plt

def create_skill_chart():

    skills = [
        "Python",
        "Machine Learning",
        "Deep Learning",
        "NLP",
        "Transformers",
        "RAG",
        "Deployment"
    ]

    levels = [8, 5, 3, 2, 1, 1, 4]

    plt.figure(figsize=(8,4))
    plt.bar(skills, levels)

    plt.title("Current Skill Assessment")
    plt.ylabel("Skill Level (1-10)")

    plt.tight_layout()
    plt.savefig("skills_chart.png")

    return "skills_chart.png"
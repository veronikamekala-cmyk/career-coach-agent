from roadmap_generator import generate_roadmap
from resume_analyzer import analyze_resume
from job_matcher import match_job
from memory import save_memory, load_memory

while True:

    print("\n=== AI Career Coach Agent ===")
    print("1. Generate Career Roadmap")
    print("2. Analyze Resume")
    print("3. Job Match Analyzer")
    print("4. View Saved Profile")
    print("5. Exit")

    choice = input("\nChoose option: ")

    if choice == "1":

        goal = input("\nCareer Goal: ")
        skills = input("Current Skills: ")

        memory = {
            "goal": goal,
            "skills": skills
        }

        save_memory(memory)

        result = generate_roadmap(goal, skills)

        print("\n=== CAREER ROADMAP ===\n")
        print(result)

    elif choice == "2":

        print("\nPaste your resume below.")
        print("Type END on a new line when finished.\n")

        lines = []

        while True:
            line = input()

            if line.strip().upper() == "END":
                break

            lines.append(line)

        resume = "\n".join(lines)

        print("\nAnalyzing resume...\n")

        result = analyze_resume(resume)

        print("\n=== RESUME ANALYSIS ===\n")
        print(result)

    elif choice == "3":

        print("\nPaste Resume")
        print("Type END on a new line when finished.\n")

        resume_lines = []

        while True:
            line = input()

            if line.strip().upper() == "END":
                break

            resume_lines.append(line)

        resume = "\n".join(resume_lines)

        print("\nPaste Job Description")
        print("Type END on a new line when finished.\n")

        job_lines = []

        while True:
            line = input()

            if line.strip().upper() == "END":
                break

            job_lines.append(line)

        job_description = "\n".join(job_lines)

        print("\nCalculating Job Match...\n")

        result = match_job(resume, job_description)

        print("\n=== JOB MATCH ANALYSIS ===\n")
        print(result)

    elif choice == "4":

        memory = load_memory()

        print("\n=== SAVED PROFILE ===\n")

        if memory:
            print(f"Career Goal: {memory.get('goal', 'Not set')}")
            print(f"Skills: {memory.get('skills', 'Not set')}")
        else:
            print("No profile saved yet.")

    elif choice == "5":

        print("\nGoodbye!")
        break

    else:

        print("\nInvalid option. Please choose 1, 2, 3, 4, or 5.")
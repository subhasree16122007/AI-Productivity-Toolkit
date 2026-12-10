
# AI Productivity Toolkit
# Codomax Generative AI Internship - Module 02

import json


def structured_output():
    student = {
        "name": "Subhasree",
        "department": "AI and Data Science",
        "year": "Second Year",
        "skills": ["Python", "Java", "C++"]
    }

    print("\nSTRUCTURED OUTPUT")
    print(json.dumps(student, indent=4))


def summarization():
    print("\nTEXT SUMMARIZATION")
    text = input("Enter a paragraph: ")

    sentences = text.split(".")
    summary = ". ".join(
        sentence.strip() for sentence in sentences[:2]
        if sentence.strip()
    )

    print("\nSummary:")
    print(summary)


def email_assistant():
    print("\nEMAIL ASSISTANT")

    receiver = input("Enter receiver name: ")
    purpose = input("Enter email purpose: ")

    email = f"""
Subject: {purpose}

Dear {receiver},

I hope you are doing well.

I am writing this email regarding {purpose}.
Thank you for your time and consideration.

Best Regards,
Subhasree
"""

    print("\nGenerated Email:")
    print(email)


def resume_assistant():
    print("\nRESUME ASSISTANT")

    skills = input("Enter your skills: ")
    education = input("Enter your education: ")

    print("\nRESUME CONTENT")
    print("Education:", education)
    print("Technical Skills:", skills)


def coding_assistant():
    print("\nCODING ASSISTANT")

    problem = input("Describe your coding problem: ")

    print("\nProblem Description:")
    print(problem)

    print("\nSuggested Prompt:")
    print(
        "Act as a programming assistant. "
        "Explain the following coding problem "
        "and suggest a beginner-friendly solution: "
        + problem
    )


def research_assistant():
    print("\nRESEARCH ASSISTANT")

    topic = input("Enter your research topic: ")

    print("\nResearch Prompt:")
    print(
        "Act as a research assistant. "
        "Explain the topic, key concepts, "
        "applications, and important points about: "
        + topic
    )


while True:

    print("\n==============================")
    print("   AI PRODUCTIVITY TOOLKIT")
    print("==============================")

    print("1. Structured Output")
    print("2. Text Summarization")
    print("3. Email Assistant")
    print("4. Resume Assistant")
    print("5. Coding Assistant")
    print("6. Research Assistant")
    print("7. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        structured_output()

    elif choice == "2":
        summarization()

    elif choice == "3":
        email_assistant()

    elif choice == "4":
        resume_assistant()

    elif choice == "5":
        coding_assistant()

    elif choice == "6":
        research_assistant()

    elif choice == "7":
        print("\nThank you for using AI Productivity Toolkit!")
        break

    else:
        print("\nInvalid choice. Please try again.")

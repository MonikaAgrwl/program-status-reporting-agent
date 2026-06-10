from ollama import chat
from prompts import STATUS_PROMPT

def calculate_rag(updates):

    text = updates.lower()

    red_keywords = [
        "critical",
        "blocked",
        "major delay",
        "missed milestone"
    ]

    amber_keywords = [
        "risk",
        "issue",
        "shortage",
        "unstable",
        "delay"
    ]

    for word in red_keywords:
        if word in text:
            return "RED"

    for word in amber_keywords:
        if word in text:
            return "AMBER"

    return "GREEN"

def generate_report(updates):

    rag_status = calculate_rag(updates)
    print("Calculated RAG Status:", rag_status)

    prompt = STATUS_PROMPT.format(
        updates=updates,
        rag_status=rag_status
    )

    response = chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]

def calculate_metrics(updates):

    risks = 0
    issues = 0
    completed = 0

    current_section = ""

    for line in updates.split("\n"):

        line = line.strip()

        if line.lower().startswith("risk"):
            current_section = "risk"

        elif line.lower().startswith("issue"):
            current_section = "issue"

        elif line.lower().startswith("completed"):
            current_section = "completed"

        elif line.startswith("-"):

            if current_section == "risk":
                risks += 1

            elif current_section == "issue":
                issues += 1

            elif current_section == "completed":
                completed += 1

    return {
        "risks": risks,
        "issues": issues,
        "completed": completed
    }

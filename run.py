from src.backend.ai.agent import chat_with_agent
#scenario1: Score a resume
print(chat_with_agent(
    "Score this resume: 'I know Python, SQL, and data analysis.' "
    "Job: Data Analyst"
))
#scenario2: extract skills
print(chat_with_agent(
    "Extract skills from this resume: 'Python, SQL, teamwork, Git, ML projects'"
))
#scenario3: compare 2 resumes
print(chat_with_agent(
    "Compare these two resumes. Resume A: 'Python, SQL.' Resume B: 'Java, C++.' Job: Python developer."
))
#scenario4: error handling
print(chat_with_agent("Score resume: 'Hi' for job Python developer"))





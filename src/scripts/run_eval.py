from time import time
from src.backend.ai.gemini_router import handle_user_message

queries = [
    "Score this resume: Python SQL ML. Job: Data Engineer" for _ in range(30)
] + [
    "Extract skills from: I know Python teamwork docker" for _ in range(10)
] + [
    "Compare resumes: A=Python B=Java job: Backend developer" for _ in range(10)
]

latencies = []
responses = []

start = time()

for q in queries:
    t0 = time()
    r = handle_user_message(q)
    t1 = time()
    latencies.append(t1 - t0)
    responses.append(r)

end = time()

print("Total queries:", len(queries))
print("Total time seconds:", round(end - start, 2))
print("Avg latency:", round(sum(latencies)/len(latencies), 3))
print("p95 latency:", round(sorted(latencies)[int(len(latencies)*0.95)], 3))

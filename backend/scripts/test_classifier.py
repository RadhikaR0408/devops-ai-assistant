from app.routing.classifier import classify_query

questions = [
    "Why is my Pod crashing?",
    "How do Docker volumes work?",
    "Explain Terraform state.",
    "How does Jenkins pipeline work?",
    "What is an EC2 instance?",
    "What is DevOps?",
]

for question in questions:
    print(f"{question} -> {classify_query(question)}")
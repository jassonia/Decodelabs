print("🤖 Interview Bot: Hello! Welcome to the mock interview.")
print("Type 'bye' to end the interview.\n")

while True:
    user = input("You: ").lower()

    if "hello" in user or "hi" in user:
        print("🤖 Interview Bot: Hello! Can you introduce yourself?")

    elif "my name is" in user or "i am" in user:
        print("🤖 Interview Bot: Nice to meet you. What are your strengths?")

    elif "strength" in user:
        print("🤖 Interview Bot: That's great. What programming languages do you know?")

    elif "python" in user or "java" in user or "c++" in user:
        print("🤖 Interview Bot: Good. Why are you interested in this internship?")

    elif "internship" in user:
        print("🤖 Interview Bot: Excellent. Tell me about a project you have worked on.")

    elif "project" in user:
        print("🤖 Interview Bot: Interesting project! Where do you see yourself in five years?")

    elif "five years" in user or "developer" in user:
        print("🤖 Interview Bot: That's a good goal. Do you have any questions for us?")

    elif "question" in user:
        print("🤖 Interview Bot: We will provide training and mentorship during the internship.")

    elif "thank you" in user or "thanks" in user:
        print("🤖 Interview Bot: You're welcome!")
    
    elif "bye" in user:
        break 

    else:
        print("🤖 Interview Bot: Could you please elaborate on that?")
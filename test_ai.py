from services.guardian_ai import ask_guardian

question = input("You: ")

response = ask_guardian(question)

print("\nGuardian AI:")
print(response)
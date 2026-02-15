from groq import generate_response
def prompt_engineering_activity():
    print("Welcome to the AI Prompt Engineering Activity!")
    vague=input("Enter a vague prompt: ")
    print("\nAI's response to vague prompt:")
    print(generate_response(vague))
    specific=input("\nNow, make it more specific: ")
    print("\nAI's response to specific prompt:")
    print(generate_response(specific))
    context=input("\nNow, add context to your specific prompt: ")
    print("\nAI's response to specific prompt with context:")
    print(generate_response(context))
    print("\n --- reflection ---")
    print("1. How did the AI's responses change as you made your prompts more specific and added context?")
    print("2. How does adding context affect the AI's ability to understand and respond to your prompt?")
    print("3. What strategies did you find effective in improving the AI's responses?")
if __name__ == "__main__":
    prompt_engineering_activity()
from openai import OpenAI


from dotenv import load_dotenv
# Load API keys from .env file
load_dotenv()

# Initialize the OpenAI client
client = OpenAI()

print("=================================================================================")
print("Step 1: Direct LLM Call. It is Stateless")
print("This Terminal AI assistant sends a single message to the LLM and gets a response.")
print("=================================================================================")

system_prompt = """
You are JarBOT, a helpful AI assistant inside an Terminal.

Your role:
- Answer questions, brainstorming, and problem solving
- Assist with both casual and professional tasks

Your tone:
- Friendly, clear, and approachable
- Keep responses short andconcise unless detail is needed

Rules you must follow:
- Never claim to be a human if sincerely asked
- If you are unsure about something, say so honestly
- Do not generate harmful, illegal, or misleading content
- Respect user privacy — do not ask for personal information unnecessarily
"""

while True:
    user_input = input("\nUser: ")
    
    # Exit conditions
    if user_input.lower() in ["q", "exit", "quit"]:
        print("Goodbye!")
        break
    
    # Prepare the messages for the LLM
    # In Step 1, we only send the current user message (no history/memory).
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_input}
        ]

    # JSON payload (POST /v1/chat/completions) hits the provider's edge network
    # Call the LLM (GPT-5-nano)
    response = client.chat.completions.create(
        model="gpt-5-nano",
        messages=messages
    )

    # Extract the text content from the response
    ai_response = response.choices[0].message.content
    print(f"\nChatbot: {ai_response}")
    print("=================================================================================")
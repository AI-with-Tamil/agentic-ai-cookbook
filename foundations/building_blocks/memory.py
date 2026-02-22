from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

client = OpenAI()

# This list will store the conversation history.
# By sending the full history every time, the LLM "remembers" previous turns.
conversation_history = []

print("==================================================================")
print("--------------        [ Chat with Memory ]          --------------")
print("The AI will remember your previous topics.")
print("==================================================================")

system_prompt = """
You are a helpful assistant. 
Keep responses short and concise unless detail is needed.
You have a short term memory."""

conversation_history.append({"role": "system", "content": system_prompt})

while True:
    user_input = input("\nUser: ")
    
    if user_input.lower() in ["q", "exit", "quit"]:
        break

    # 1. Save the user's message to the history
    conversation_history.append({"role": "user", "content": user_input})

    # 2. Send the ENTIRE history to the LLM
    response = client.chat.completions.create(
        model="gpt-5-nano",
        messages=conversation_history
    )

    # 3. Get the AI's response
    ai_message = response.choices[0].message.content
    print(f"Chatbot: {ai_message}")

    # 4. Save the AI's response to the history so it remembers what it said
    # conversation_history.append({"role": "assistant", "content": ai_message})
    print("==================================================================")
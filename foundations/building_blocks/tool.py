import json
from datetime import datetime

from openai import OpenAI
from dotenv import load_dotenv

# Load the API key from the .env file and create the AI client
load_dotenv()
client = OpenAI()


# ============================================================
# STEP 1 — Write your Python functions (the actual tools)
# ============================================================

def get_datetime_info():
    """Returns both the current time AND today's date together."""
    now = datetime.now()
    return {
        "time": now.strftime("%H:%M:%S"),   # e.g. "14:35:22"
        "date": now.strftime("%Y-%m-%d")    # e.g. "2025-06-10"
    }

def get_weather(city: str):
    """Returns the weather for a given city (simulated data)."""
    weather_data = {
        "tokyo":    "Sunny, 25°C",
        "london":   "Rainy, 15°C",
        "new york": "Cloudy, 20°C",
        "paris":    "Windy, 18°C",
    }
    return weather_data.get(city.lower(),
                            f"Sorry, no weather data for '{city}'.")

def calculator(a: float, b: float, operation: str):
    """Performs basic arithmetic: add, subtract, multiply, or divide."""
    if operation == "add":      return a + b
    if operation == "subtract": return a - b
    if operation == "multiply": return a * b
    if operation == "divide":
        if b == 0:
            return "Error: Cannot divide by zero."
        return a / b
    return f"Error: Unknown operation '{operation}'."


# ============================================================
# STEP 2 — CONVERT TO OPENAI JSON SCHEMA
# ============================================================

tools = [
    {
        "type": "function",
        "function": {
            "name": "get_datetime_info",
            "description": "Get the current time and today's date.",
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the current weather for a specific city.",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "The city name, e.g. Tokyo or London"
                    }
                },
                "required": ["city"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "Perform basic math: add, subtract, multiply, or divide.",
            "parameters": {
                "type": "object",
                "properties": {
                    "a":         {"type": "number", "description": "First number"},
                    "b":         {"type": "number", "description": "Second number"},
                    "operation": {"type": "string",
                                  "enum": ["add", "subtract", "multiply", "divide"],
                                  "description": "The math operation to perform"}
                },
                "required": ["a", "b", "operation"]
            }
        }
    }
]



# ============================================================
# STEP 3 — The Chat Loop (where everything comes together)
# ============================================================

print("=" * 100)
print("         Agentic Tools Demo — 3 Tools Available")
print("=" * 100)

while True:
    user_query = input("\nYou: ")

    if user_query.lower() in ["q", "quit", "exit"]:
        print("Goodbye!")
        break

    # Build the conversation — start with the user's message
    messages = [{"role": "user", "content": user_query}]

    # The Agentic Loop
    # We keep looping until the AI gives a final text answer.
    # one after another before it can answer (e.g. get the time, then check the weather, then do a calculation).
    while True:

        # Ask the AI what to do next.
        # We pass tools_definition so the AI knows what's available.
        response = client.chat.completions.create(
            model="gpt-5-nano",
            messages=messages,
            tools=tools # Pass the JSON schema ( tool definition )
        )

        ai_message = response.choices[0].message

        # Always add the AI's reply to the conversation history
        # so it remembers what it already said/did.
        messages.append(ai_message)
        
        # tool_calls might look like:
        # [
        #   {
        #     "id": "call_abc123",
        #     "type": "function",
        #     "function": {
        #       "name": "get_weather",
        #       "arguments": '{"city": "Paris"}'
        #     }
        #   }
        # ]
        
        # Case A: AI is done — it has a final answer
        if not ai_message.tool_calls:
            print(f"\nChatbot: {ai_message.content}")
            break   # exit the inner loop; ask the user for the next query

        # Case B: AI wants to use one or more tools
        print(f"\n[AI wants to use {len(ai_message.tool_calls)} tool(s)]")
        print(f"\n{ai_message.tool_calls}")

        for tool_call in ai_message.tool_calls:
            name = tool_call.function.name
            args = json.loads(tool_call.function.arguments or "{}")

            # ── DEBUG: Show exactly what the AI requested ──────────────────
            print("\n" + "-" * 60)
            print(" AI REQUESTED A TOOL CALL:")
            print(f"   Tool Name  : {name}")
            print(f"   Arguments  : {json.dumps(args)}")
            print("-" * 60)
            # ──────────────────────────────────────────────────────────────

            print(f"  → Calling '{name}' with args: {args}")

            # Call the right function based on the tool name the AI picked.
            # This is the simplest possible way — just check the name and call it!
            if name == "get_datetime_info":
                result = str(get_datetime_info())
            elif name == "get_weather":
                result = get_weather(city=args["city"])
            elif name == "calculator":
                result = str(calculator(a=args["a"], b=args["b"], operation=args["operation"]))
            else:
                result = f"Error: Unknown tool '{name}'."

            print(f"  ← Result: {result}")

            # Send the tool result back to the AI.
            # The AI doesn't automatically know what happened —
            # we must explicitly tell it the outcome.
            messages.append({
                "role":         "tool",
                "tool_call_id": tool_call.id,   # links result to the right call
                "content":      result
            })

        # Loop again → AI will now read the tool results and
        # either call more tools OR give the final answer.
        print("\n[Sending results back to AI…]")
        print("=" * 100)
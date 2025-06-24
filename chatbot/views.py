from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from openai import OpenAI
import json

with open("../api_key.txt", "r") as f:
    client = OpenAI(api_key=f.read().strip())

@csrf_exempt
def chatbot_view(request):
    response_text = ""
    user_input = ""

    if request.method == "GET":
        # Clear conversation on page reload (GET request)
        if "messages" in request.session:
            del request.session["messages"]

    # Initialize conversation history if not in session
    if "messages" not in request.session:
        request.session["messages"] = [
            {
                "role": "system",
                "content": (
                    "You are a travel assistant. When the user asks about a trip, "
                    "extract the destination, travel dates, and budget, and use the "
                    "function 'search_trip' to find options."
                )
            }
        ]

    if request.method == "POST":
        user_input = request.POST.get("message")

        if user_input:
            messages = request.session["messages"]

            # Append user message
            messages.append({"role": "user", "content": user_input})

            functions = [
                {
                    "name": "search_trip",
                    "description": "Search for travel options based on destination, travel dates, and budget.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "destination": {"type": "string"},
                            "start_date": {"type": "string"},
                            "end_date": {"type": "string"},
                            "budget": {"type": "number"},
                        },
                        "required": ["destination", "start_date", "end_date", "budget"]
                    }
                }
            ]

            try:
                response = client.chat.completions.create(
                    model="gpt-4",
                    messages=messages,
                    functions=functions,
                    function_call="auto"
                )

                message = response.choices[0].message

                if message.function_call:
                    args = json.loads(message.function_call.arguments)

                    fake_result = (
                        f"Found a round trip to {args['destination']} from "
                        f"{args['start_date']} to {args['end_date']} for £{args['budget'] - 20}."
                    )

                    messages.append(message.to_dict())  # assistant message with function call
                    messages.append({
                        "role": "function",
                        "name": "search_trip",
                        "content": fake_result
                    })

                    final_response = client.chat.completions.create(
                        model="gpt-4",
                        messages=messages
                    )
                    response_text = final_response.choices[0].message.content
                    messages.append({"role": "assistant", "content": response_text})

                else:
                    response_text = message.content
                    messages.append({"role": "assistant", "content": response_text})

                # Keep only the last 6 messages plus system prompt at index 0
                # system prompt stays at messages[0]
                request.session["messages"] = [messages[0]] + messages[-6:]

            except Exception as e:
                response_text = f"Error: {e}"

    return render(request, "chatbot/chat.html", {"response": response_text, "user_input": user_input})

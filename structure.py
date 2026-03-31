import ollama
import json

# Call the Ollama model and send messages to it
response = ollama.chat(
    model="llama3",
    messages=[
        {
            "role": "system",
            "content": (
                # Instructing the model to return only structured JSON output
                "You are a strict JSON generator. "
                "Return ONLY valid JSON. No text, no explanation, no markdown. "
                "Format exactly like this: "
                "{\"name\": string, \"date\": string, \"participants\": [string]}"
            )
        },
        {
            "role": "user",
            "content": "Alice and Bob are going to a science fair on Friday."
        }
    ]
)

# Print raw model output for debugging purposes
print("RAW OUTPUT:\n", response["message"]["content"])

# Try converting the model output (string) into a Python dictionary
try:
    event = json.loads(response["message"]["content"])

    # Print extracted structured data
    print("\nPARSED RESULT")
    print("Name:", event["name"])
    print("Date:", event["date"])
    print("Participants:", event["participants"])

# Handle cases where model does not return valid JSON
except json.JSONDecodeError:
    print("\nError: Model did not return valid JSON")
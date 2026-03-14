from classifier import classify_intent
from router import route_and_respond
import json

def log_route(intent_data, user_message, final_response):

    log_entry = {
        "intent": intent_data.get("intent"),
        "confidence": intent_data.get("confidence"),
        "user_message": user_message,
        "final_response": final_response
    }

    with open("route_log.jsonl", "a") as f:
        f.write(json.dumps(log_entry) + "\n")


def main():

    user_message = input("Enter your message: ")

    intent_data = classify_intent(user_message)

    print("\nDetected Intent:", intent_data["intent"])
    print("Confidence:", intent_data["confidence"])

    final_response = route_and_respond(user_message, intent_data)

    print("\nResponse:\n")
    print(final_response)

    log_route(intent_data, user_message, final_response)


if __name__ == "__main__":
    main()
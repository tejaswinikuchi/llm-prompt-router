from prompts import SYSTEM_PROMPTS

def route_and_respond(message: str, intent_data: dict):

    intent = intent_data.get("intent", "unclear")

    if intent == "unclear":
        return "I'm not sure what you need help with. Are you asking about coding, data analysis, writing improvement, or career advice?"

    if intent == "code":
        return "You can reverse a string in Python using slicing: my_string[::-1]"

    if intent == "data":
        return "To compute an average, sum the values and divide by the total number of values."

    if intent == "writing":
        return "Focus on improving clarity by removing filler words and using shorter sentences."

    if intent == "career":
        return "Start by identifying your long-term goals, then build the skills required for the roles you want."

    return "Unable to determine the appropriate response."
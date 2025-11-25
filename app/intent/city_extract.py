import re

def extract_city(text: str):
    """
    Extracts a city name from natural language queries.
    Works for queries like:
    - "weather in Mumbai"
    - "How is the weather in Hyderabad right now?"
    - "Tell me the temperature in Delhi"
    """
    text = text.lower()

    # Pattern: "weather in X"
    match = re.search(r"weather in ([a-zA-Z\s]+)", text)
    if match:
        return match.group(1).strip().title()

    # Pattern: "in X" at end
    match = re.search(r"in ([a-zA-Z\s]+)$", text)
    if match:
        return match.group(1).strip().title()

    # Fallback → last word is city
    words = text.split()
    return words[-1].title()

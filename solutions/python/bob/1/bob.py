def response(hey_bob):
    text = hey_bob.strip()

    # Check for silence
    if not text:
        return "Fine. Be that way!"

    # Check for yelling and question
    if text.isupper() and any(char.isalpha() for char in text) and text.endswith("?"):
        return "Calm down, I know what I'm doing!"

    # Check for yelling
    if text.isupper() and any(char.isalpha() for char in text):
        return "Whoa, chill out!"

    # Check for question
    if text.endswith("?"):
        return "Sure."

    # Default response
    return "Whatever."

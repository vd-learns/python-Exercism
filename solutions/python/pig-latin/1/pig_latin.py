
def translate(text):
    words = text.split()
    result = []

    for word in words:

        # Special vowel sounds
        if word.startswith(("xr", "yt")):
            result.append(word + "ay")
            continue

        # Starts with a vowel
        if word[0] in "aeiou":
            result.append(word + "ay")
            continue

        index = 0

        while index < len(word):

            # Stop at a vowel
            if word[index] in "aeiou":
                break

            # Treat qu as one consonant sound
            if word[index:index + 2] == "qu":
                index += 2
                break

            # y acts as a vowel after initial consonants
            if word[index] == "y" and index > 0:
                break

            index += 1

        result.append(word[index:] + word[:index] + "ay")

    return " ".join(result)

import replicate

def generate_explanation(user_input, learning_mode):
    """
    Generates an explanation using Granite via Replicate.
    """

    topic = user_input["topic"]
    level = user_input["level"]

    if learning_mode == "understanding":
        prompt = (
            f"Explain the topic '{topic}' to a {level} student using a simple "
            f"real-life analogy and step-by-step reasoning."
        )
    else:
        prompt = (
            f"Explain the topic '{topic}' in a way that is easy to memorize. "
            f"Use short points or a mnemonic suitable for a {level} student."
        )

    output = replicate.run(
        "ibm-granite/granite-4.0-h-small",
        input={
            "prompt": prompt,
            "max_new_tokens": 250,
            "temperature": 0.4,
        }
    )

    explanation = "".join(output)
    return explanation

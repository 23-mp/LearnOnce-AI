import replicate

def generate_questions(user_input, learning_mode):
    """
    Generates self-check questions using Granite via Replicate
    based on the learning mode.
    """

    topic = user_input["topic"]
    level = user_input["level"]

    if learning_mode == "understanding":
        prompt = (
            f"Generate 3 conceptual questions to test deep understanding of "
            f"the topic '{topic}' for a {level} student."
        )
    else:
        prompt = (
            f"Generate 3 short recall-based questions to test memorization of "
            f"the topic '{topic}' for a {level} student."
        )

    output = replicate.run(
        "ibm-granite/granite-4.0-h-small",
        input={
            "prompt": prompt,
            "max_new_tokens": 200,
            "temperature": 0.4,
        }
    )

    questions_text = "".join(output)
    questions = [
        q.strip()
        for q in questions_text.split("\n")
        if q.strip()
    ]

    return questions

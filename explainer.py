def generate_explanation(user_input, learning_mode):
    topic = user_input["topic"]

    if learning_mode == "understanding":
        explanation = (
            f"{topic} is a concept that needs clear understanding.\n\n"
            f"Think of it like a real-life process where each step depends on the previous one.\n"
            f"First, understand what {topic} means.\n"
            f"Then, see how it works step by step.\n"
            f"Finally, connect it to real-world examples."
        )
        return explanation

    elif learning_mode == "memorization":
        explanation = (
            f"{topic} is best learned by memorization.\n\n"
            f"Try creating a mnemonic or short phrase to remember key points.\n"
            f"Repeat it multiple times and recall without looking."
        )
        return explanation

    else:
        return "No explanation available."

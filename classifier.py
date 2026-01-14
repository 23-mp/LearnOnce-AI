def classify_learning_mode(user_input):
    # Extract topic and subject
    topic = user_input["topic"].lower()
    subject = user_input["subject"].lower()

    # Keywords that usually indicate memorization
    memorization_keywords = [
        "list", "formula", "table", "definitions",
        "laws", "rules", "dates", "facts"
    ]

    # Check if any memorization keyword is in the topic
    for word in memorization_keywords:
        if word in topic:
            return "memorization"

    # Subjects that are usually concept-heavy
    concept_subjects = ["physics", "chemistry", "maths", "computer science", "biology"]

    if subject in concept_subjects:
        return "understanding"

    # Default fallback
    return "understanding"
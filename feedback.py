def give_feedback(questions):
    """
    Collects user answers and provides simple feedback.
    """

    print("\nAnswer the following questions:\n")

    for i, question in enumerate(questions, start=1):
        print(f"Q{i}. {question}")
        answer = input("Your answer: ")

        if len(answer.strip()) < 10:
            print("→ Try to explain a bit more.\n")
        else:
            print("→ Good attempt!\n")

    print("Self-check complete. Revise the topic if needed.")
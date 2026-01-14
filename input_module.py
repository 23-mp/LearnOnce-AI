def get_user_input():
    # Ask the user for subject
    subject = input("Enter subject: ").strip()

    # Ask the user for topic
    topic = input("Enter topic: ").strip()

    # Ask the user for learning level
    level = input("Enter level (school/college/beginner): ").strip()

    # Store inputs in a dictionary
    user_input = {
        "subject": subject,
        "topic": topic,
        "level": level
    }

    # Return the collected input
    return user_input

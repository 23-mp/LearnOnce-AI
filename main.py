from input_module import get_user_input
from classifier import classify_learning_mode
from explainer import generate_explanation
from feedback import give_feedback
from self_check import generate_questions
import time

data = get_user_input()
mode = classify_learning_mode(data)
explanation = generate_explanation(data, mode)

print("\nLearning mode:", mode)
print("\nExplanation:\n", explanation)

time.sleep(12)  # wait to avoid Replicate rate limit

questions = generate_questions(data, mode)

print("\nSelf-check questions:")
for q in questions:
    print("-", q)

give_feedback(questions)
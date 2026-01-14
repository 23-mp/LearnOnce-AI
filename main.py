from input_module import get_user_input
from classifier import classify_learning_mode
from explainer import generate_explanation

data = get_user_input()
mode = classify_learning_mode(data)
explanation = generate_explanation(data, mode)

print("\nLearning mode:", mode)
print("\nExplanation:\n", explanation)
from input_module import get_user_input
from classifier import classify_learning_mode

data = get_user_input()
mode = classify_learning_mode(data)

print("Learning mode decided:", mode)
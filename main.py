# change groq --> hf to use huggingface 
# change hf --> groq to use groq
from groq import generate_response
# from hf import generate_reponse

def run_activity():
    print("ZERO-SHOT, ONE-SHOT & FEW-SHOT LEARNING ACTIVITY")

    category = input("Enter a category (e.g., animal, food, city): ").strip()
    item = input(f"Enter a specific {category} to classify: ").strip()

    if not category or not item:
        print("Please fill in both fields to run the activity")
        return

    # zero shot examples
    zero_shot = f"Is {item} a {category}? Answer yes or no."
    print("\n--- ZERO-SHOT LEARNING ---")
    print(f"Response: {generate_response(zero_shot, temperature=0.3, max_tokens=1024)}")

    # One-shot example
    one_shot = f"""Example:
    Category: fruit
    Item: apple
    Answer: Yes, apple is a fruit.
    
    Now you try:
    Category: {category}
    Item: {item}
    Answer:"""
    print("\n--- ONE-SHOT LEARNING --- ")
    print(f"Response: {generate_response(one_shot, temperature=0.3, max_tokens=1024)}")

    # few_shot example (kept same as your original prompt format)
    few_shot = f"""Example 1:
    Category: fruit
    Item: apple
    Answer: Yes, apple is a fruit.
        
    Now you try:
    Category: {category}
    Item: {item}
    Answer:"""
    print("\n--- FEW-SHOT LEARNING --- ")
    print(f"Response: {generate_response(few_shot, temperature=0.3, max_tokens=1024)}")
    # reflection questions
    print("\n--- REFLECTION QUESTIONS --- ")
    print("1. How did the response differ between zero-shot, one-shot, and few-shot?")
    print("2. Which approach gave the most helpful response?")
    print("3. How did the examples infuence the model's output?")

if __name__ == "__main__":
    run_activity()

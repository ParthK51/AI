
# Elementary Chatbot for "Pizza-Go" Customer Service

def chatbot_response(user_input):
    user_input = user_input.lower()

    # Simple rule-based logic using keyword matching
    if "hello" in user_input or "hi" in user_input:
        return "Hello! Welcome to Pizza-Go. How can I help you with your order today?"
    
    elif "menu" in user_input:
        return "Our menu includes: Margherita, Pepperoni, Veggie Delight, and BBQ Chicken. Which one would you like?"
    
    elif "order" in user_input:
        return "To place an order, please provide your pizza choice and delivery address."
    
    elif "price" in user_input or "cost" in user_input:
        return "Our pizzas start from $10.99 for a medium and $14.99 for a large."
    
    elif "delivery" in user_input or "status" in user_input:
        return "Standard delivery takes 30-45 minutes. Can I have your order ID to check the status?"
    
    elif "payment" in user_input:
        return "We accept Credit Cards, PayPal, and Cash on Delivery."
    
    elif "offer" in user_input or "discount" in user_input:
        return "Currently, we have a 'Buy 1 Get 1 Free' offer on Large Pepperoni pizzas!"
    
    elif "bye" in user_input or "quit" in user_input or "exit" in user_input:
        return "Thank you for choosing Pizza-Go! Have a great meal."
    
    else:
        return "I'm sorry, I didn't quite catch that. You can ask about our 'menu', 'prices', 'delivery status', or 'current offers'."

def run_chatbot():
    print("------------------------------------------")
    print("      Welcome to Pizza-Go Support Bot     ")
    print("------------------------------------------")
    print("Type 'exit' or 'bye' to end the session.\n")
    
    while True:    
        prompt = input("You: ").strip()
        
        response = chatbot_response(prompt)
        print(f"Bot: {response}")
        
        if any(word in prompt.lower() for word in ['exit', 'bye', 'quit']):
            break

if __name__ == "__main__":
    run_chatbot()

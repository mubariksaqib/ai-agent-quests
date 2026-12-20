import json

# --- MOCK AI: Bina API key ke tool call simulate karta hai ---
def mock_ai_call(user_query):
    print(f"User Query: {user_query}")
    print("\n[AI thinking]: I need to look up the price using get_price tool...")
    return {"tool": "get_price", "arguments": {"product_name": "laptop"}}

# --- LOCAL TOOL FUNCTION ---
def get_price(product_name: str) -> str:
    with open("products.json", "r") as file:
        data = json.load(file)
    price = data.get(product_name.lower())
    if price:
        return f"The price of {product_name} is ${price}."
    return f"Product '{product_name}' not found."

# --- TOOL-USE LOOP ---
query = "What is the price of a laptop?"
ai_decision = mock_ai_call(query)

if ai_decision["tool"] == "get_price":
    result = get_price(**ai_decision["arguments"])
    print(f"\n[Tool Result]: {result}")
    print(f"[AI Final Answer]: Based on the local file, {result}")

# Data Set

# --- STEP 1: THE RAW DATA STREAM ---
# A list of dictionaries representing live store events

live_stream = [
    {"event": "page_view", "user": "User_A", "amount": 0.0, "item": "homepage"},
    {"event": "add_to_cart", "user": "User_B", "amount": 120.50, "item": "Leather Jacket"},
    {"event": "add_to_cart", "user": "User_A", "amount": 45.00, "item": "Running Shoes"},
    {"event": "purchase", "user": "User_B", "amount": 120.50, "item": "Leather Jacket"},
    {"event": "add_to_cart", "user": "User_C", "amount": 550.00, "item": "Pro Camera Lens"},
    {"event": "add_to_cart", "user": "User_A", "amount": 15.00, "item": "Socks"},
    {"event": "purchase", "value": "User_C", "amount": 550.00, "item": "Pro Camera Lens"}
]


# --- STEP 2: INITIALIZING OUR COLLECTIONS ---
added_to_cart_users = set()
purchased_users = set()

print("--- PROCESSING REAL-TIME STREAM ---")

# Loop through the list of events
for event in live_stream:
    
    # Logic 1: Track user behavior using Sets
    if event["event"] == "add_to_cart":
        added_to_cart_users.add(event["user"])
        
    elif event["event"] == "purchase":
        # Note: If handling the messy data bug in User_C where the key accidentally 
        # became 'value' instead of 'user', students will see why data cleaning matters!
        user_key = event.get("user") if event.get("user") else event.get("value")
        purchased_users.add(user_key)
        
        # Logic 2: Real-time VIP Router
        if event["amount"] > 200.00:
            print(f"🚨 ALERT: VIP Purchase detected! {user_key} spent ${event['amount']}!")

print("\n--- STREAM PROCESSING COMPLETE ---")


# --- STEP 3: SET MATHEMATICS FOR THE BUSINESS ---

# Abandoned carts = Users who added to cart BUT never purchased
abandoned_users = added_to_cart_users.difference(purchased_users)

# --- FINAL REPORT ---
print(f"Total Unique Users who interacted with carts: {len(added_to_cart_users)}")
print(f"Total Successful Customers: {len(purchased_users)}")
print(f"Target List for Marketing Emails (Abandoned Carts): {abandoned_users}")
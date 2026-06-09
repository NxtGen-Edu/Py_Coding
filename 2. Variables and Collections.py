clicks =10
print(clicks)

#String
name=" Aditya "
name2="CAS"
print(name)  # Remove leading and trailing whitespace
print(name2)   
print("The college name is", name.strip(), name2)

#List
student_names=["Ram", "Siva","Kavya","Dhruv", "Jenny"]
print(student_names)
print("First student:", student_names[0])  # Accessing the first item
print("Last student:", student_names[-1])  # Accessing the last item        
print("all students:", " , ".join(student_names)) # Joining list items into a string

# A live stream of stock prices for Company X
live_prices = [150.25, 150.30, 150.28, 150.45]

# A new tick arrives in real-time
live_prices.append(150.90)
print(live_prices)
# Calculate real-time metrics
latest_price = live_prices[-1]  # Gets the most recent price
print(latest_price)
print(len(live_prices  ))
average_price = sum(live_prices) / len(live_prices)
print("Average price:", average_price)



#Dictionaries
# A real-time event tracking a user purchase
purchase_event = {
    "event_id": "evt_99821",
    "timestamp": "2026-06-09 09:30:00",
    "user_id": "usr_4401",
    "cart_total": 89.99,
    "items": ["shoes", "socks"]
}

# Real-time routing: If the cart total is high, trigger an alert
if purchase_event["cart_total"] > 50.00:
    print(f"Alert: High-value transaction from User {purchase_event['user_id']}")
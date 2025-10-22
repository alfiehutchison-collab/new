import streamlit as st

# Product catalog
products = {
    "A1": {"name": "Snickers", "price": 1.00, "stock": 5},
    "A2": {"name": "Starburst", "price": 1.00, "stock": 5},
    "B1": {"name": "Doritos", "price": 2.75, "stock": 5},
    "B2": {"name": "Chocolate Pumpkin", "price": 1.25, "stock": 5},
    "C1": {"name": "Protein Bar", "price": 2.25, "stock": 5},
    "C2": {"name": "Gummy Bears", "price": 1.00, "stock": 5},
    "C3": {"name": "Mystery Snack", "price": 1.99, "stock": 5}
}

# Session state
if "selected" not in st.session_state:
    st.session_state.selected = []
if "loyalty_points" not in st.session_state:
    st.session_state.loyalty_points = 0
if "cash_in_machine" not in st.session_state:
    st.session_state.cash_in_machine = 50.00

st.title("Smart Vending Machine")

# Admin code entry
admin_code = st.text_input("Enter admin code (optional)")
if admin_code == "7243":
    for item in products.values():
        item["stock"] = 5
    st.success("All items restocked.")
    st.stop()
elif admin_code == "5550":
    st.info(f"Cash in machine: £{st.session_state.cash_in_machine:.2f}")
    st.session_state.cash_in_machine = 0.00
    st.success("Cash withdrawn.")
    st.stop()

# Product selection
st.subheader("Select Items")
for code, item in products.items():
    if item["stock"] > 0:
        if st.button(f"{code}: {item['name']} (£{item['price']:.2f})"):
            st.session_state.selected.append(code)

# Display selected items
if st.session_state.selected:
    st.subheader("Selected Items")
    total = 0
    item_counts = {}
    for code in st.session_state.selected:
        item = products[code]
        total += item["price"]
        if code not in item_counts:
            item_counts[code] = {"name": item["name"], "price": item["price"], "qty": 1}
        else:
            item_counts[code]["qty"] += 1
    for item in item_counts.values():
        line_total = item["qty"] * item["price"]
        st.write(f"{item['qty']} x {item['name']} @ £{item['price']:.2f} = £{line_total:.2f}")

    # Discount and loyalty
    code_input = st.text_input("Enter discount or loyalty codes")
    if "SAVE10" in code_input.upper():
        total *= 0.90
        st.write("10% discount applied")
    if "LOYALTY123" in code_input.upper():
        total *= 0.95
        st.write("5% loyalty discount applied")

    subtotal = round(total, 2)
    tax = round(subtotal * 0.10, 2)
    final_total = round(subtotal + tax, 2)

    st.write(f"Subtotal: £{subtotal:.2f}")
    st.write(f"Tax: £{tax:.2f}")
    st.write(f"Total to Pay: £{final_total:.2f}")

    # Payment
    payment_method = st.radio("Choose payment method", ["Cash", "Card"])
    amount = st.number_input("Enter payment amount (£)", min_value=0.0)
    if st.button("Confirm Payment"):
        if amount >= final_total:
            st.success("Payment accepted")
            st.write(f"Change: £{amount - final_total:.2f}")
            st.session_state.cash_in_machine += final_total
            st.session_state.loyalty_points += int(final_total)
            st.write(f"Loyalty points earned: {int(final_total)} (Total: {st.session_state.loyalty_points})")
            st.write("Thank you for shopping!")
            for code in st.session_state.selected:
                products[code]["stock"] -= 1
            st.session_state.selected = []
        else:
            st.error("Insufficient payment")
else:
    st.info("No items selected yet.")

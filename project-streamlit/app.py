import streamlit as st

# 1. Page setup
st.set_page_config(page_title="Expense Tracker", page_icon="💸", layout="centered")

# 2. Session state (remembers expenses across clicks)
if "expenses" not in st.session_state:
    st.session_state.expenses = []

# 3. Sidebar (author info + bonus budget limit)
with st.sidebar:
    st.header("💸 Expense Tracker")
    st.write("Built by **Srivardhan** for Buildathon 2")
    budget = st.number_input("Budget limit (₹)", min_value=100, max_value=100000, value=3000, step=100)
    if st.button("Clear all expenses"):
        st.session_state.expenses = []
        st.rerun()

# 4. Title
st.title("💸 Personal Expense Tracker")
st.write("Add your daily expenses, track your total spending, and see a breakdown by category.")

# 5. Inputs (Item, Amount, Category)
with st.container(border=True):
    col1, col2, col3 = st.columns([2, 1, 2])
    item = col1.text_input("Item", placeholder="e.g. Canteen lunch")
    amount = col2.number_input("Amount (₹)", min_value=1, max_value=50000, value=50)
    category = col3.selectbox("Category", ["Food", "Travel", "Study", "Other"])

    if st.button("Add Expense ➕", type="primary", use_container_width=True):
        if item.strip():
            st.session_state.expenses.append({
                "Item": item.strip(),
                "Category": category,
                "Amount (₹)": amount,
            })
            st.success(f"Added {item.strip()} — ₹{amount} ({category})")
        else:
            st.warning("Please enter an item name first.")

# 6. Totals & budget warning
total_spent = sum(e["Amount (₹)"] for e in st.session_state.expenses)
remaining = budget - total_spent

m1, m2, m3 = st.columns(3)
m1.metric("Total Spent", f"₹{total_spent}")
m2.metric("Remaining Budget", f"₹{remaining}")
m3.metric("Entries", len(st.session_state.expenses))

if total_spent > budget:
    st.error("🚨 Warning: You have exceeded your budget limit!")
elif total_spent >= budget * 0.8:
    st.warning("⚠️ Heads up: You've used over 80% of your budget.")

# 7. Category bar chart & expense table
if st.session_state.expenses:
    totals = {}
    for e in st.session_state.expenses:
        cat = e["Category"]
        totals[cat] = totals.get(cat, 0) + e["Amount (₹)"]

    chart_data = {
        "Category": list(totals.keys()),
        "Amount (₹)": list(totals.values()),
    }

    st.subheader("📊 Spending by Category")
    st.bar_chart(chart_data, x="Category", y="Amount (₹)")

    st.subheader("🧾 All Expenses")
    st.table(st.session_state.expenses)
else:
    st.info("No expenses yet—add your first one above!")
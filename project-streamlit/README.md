# 💸 Personal Expense Tracker

> A simple Streamlit web app that helps students log daily expenses, monitor their budget limit, and visualize spending by category.

**Tool:** Streamlit · **Made by:** Srivardhan (711726ucs339) · **Event:** Buildathon 2

## ✨ Features
- Add expenses with item name, amount (₹), and category (Food, Travel, Study, Other) stored in `st.session_state`
- Live KPI cards showing Total Spent, Remaining Budget, and number of entries
- Sidebar budget limit with automatic warnings at 80% and over-budget alerts
- Interactive category bar chart and full expense table

## ▶️ How to run
```powershell
# Install the library this project needs
pip install -r requirements.txt

# Start the app (opens in the browser)
streamlit run app.py

#🧠 What I learned
#How st.session_state keeps data alive across Streamlit button clicks and reruns

#How to combine Streamlit layouts (st.columns, st.sidebar, st.metric) with st.bar_chart
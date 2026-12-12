import streamlit as st

st.set_page_config(page_title="BMI Calculator", page_icon="💪", layout="centered")

# --- Hero banner ---
st.markdown(
    """
    <div style="
        background: linear-gradient(135deg, #2563eb, #06b6d4);
        padding: 24px;
        border-radius: 16px;
        color: white;
        text-align: center;
        margin-bottom: 20px;
    ">
        <h1 style="margin: 0; color: white;">💪 BMI & Wellness Dashboard</h1>
        <p style="margin: 6px 0 0; opacity: 0.9;">
            Check your Body Mass Index, healthy weight range, and daily water goal.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# --- Remember history across reruns ---
if "history" not in st.session_state:
    st.session_state.history = []

# --- Sidebar reference ---
with st.sidebar:
    st.header("📊 BMI Reference")
    st.table({
        "Category": ["🔵 Underweight", "🟢 Normal", "🟠 Overweight", "🔴 Obese"],
        "BMI": ["< 18.5", "18.5 – 24.9", "25 – 29.9", "30+"],
    })
    st.caption("Formula: weight (kg) ÷ height (m)²")

# --- Input card ---
with st.container(border=True):
    name = st.text_input("Your name", placeholder="e.g. Srivardhan")
    col1, col2 = st.columns(2)
    height_cm = col1.slider("Height (cm)", min_value=100, max_value=230, value=170)
    weight_kg = col2.slider("Weight (kg)", min_value=25, max_value=180, value=65)
    calculate = st.button("Calculate my BMI 🚀", type="primary", use_container_width=True)

if calculate:
    display_name = name.strip() or "Friend"
    height_m = height_cm / 100
    bmi = weight_kg / (height_m ** 2)
    min_healthy = 18.5 * (height_m ** 2)
    max_healthy = 24.9 * (height_m ** 2)
    water_l = weight_kg * 0.033

    if bmi < 18.5:
        category, color, emoji = "Underweight", "#3b82f6", "🔵"
        tip = "Add healthy calories: nuts, milk, eggs, and bananas."
        st.warning(f"{display_name}, your BMI is **{bmi:.1f}** ({category})")
    elif bmi < 25:
        category, color, emoji = "Normal", "#22c55e", "🟢"
        tip = "Great! Keep up the regular activity and balanced meals."
        st.success(f"{display_name}, your BMI is **{bmi:.1f}** ({category})")
        st.balloons()
    elif bmi < 30:
        category, color, emoji = "Overweight", "#f59e0b", "🟠"
        tip = "Try a 30-minute brisk walk every day and watch portion sizes."
        st.warning(f"{display_name}, your BMI is **{bmi:.1f}** ({category})")
    else:
        category, color, emoji = "Obese", "#ef4444", "🔴"
        tip = "Talk to a doctor or nutritionist about a steady, healthy plan."
        st.error(f"{display_name}, your BMI is **{bmi:.1f}** ({category})")

    # Save to session history
    st.session_state.history.append({
        "Check": f"#{len(st.session_state.history) + 1} ({display_name})",
        "BMI": round(bmi, 1),
    })

    # --- Visual BMI gauge bar ---
    pos_pct = min(max((bmi - 12) / (40 - 12) * 100, 0), 100)
    st.markdown(
        f"""
        <div style="margin: 18px 0 8px;">
            <div style="font-size: 14px; font-weight: 600; margin-bottom: 6px;">
                Your Position on the BMI Scale ({emoji} {category})
            </div>
            <div style="position: relative; height: 22px; border-radius: 11px; overflow: hidden; display: flex;">
                <div style="width: 23%; background: #3b82f6;"></div>
                <div style="width: 23%; background: #22c55e;"></div>
                <div style="width: 18%; background: #f59e0b;"></div>
                <div style="width: 36%; background: #ef4444;"></div>
            </div>
            <div style="position: relative; height: 24px;">
                <div style="
                    position: absolute;
                    left: calc({pos_pct:.1f}% - 10px);
                    top: -2px;
                    font-size: 18px;
                    color: {color};
                ">▲</div>
            </div>
            <div style="display: flex; justify-content: space-between; font-size: 12px; color: gray;">
                <span>12</span><span>18.5</span><span>25</span><span>30</span><span>40+</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # --- 3-column metric cards ---
    m1, m2, m3 = st.columns(3)
    m1.metric("Your BMI", f"{bmi:.1f}", f"{bmi - 22.0:+.1f} vs ideal")
    m2.metric("Healthy Weight", f"{min_healthy:.0f}–{max_healthy:.0f} kg")
    m3.metric("Water Goal", f"{water_l:.1f} L / day")

    st.info(f"💡 **Tip:** {tip}")

    # --- Tabs for charts ---
    tab1, tab2 = st.tabs(["📊 BMI Comparison", "📈 Session History"])

    with tab1:
        chart_data = {
            "Benchmark": ["Underweight (<18.5)", "Ideal Target", "Your BMI", "Overweight (25)", "Obese (30)"],
            "BMI Value": [18.5, 22.0, round(bmi, 1), 25.0, 30.0],
        }
        st.bar_chart(chart_data, x="Benchmark", y="BMI Value")

    with tab2:
        st.line_chart(st.session_state.history, x="Check", y="BMI")
        if st.button("Clear history"):
            st.session_state.history = []
            st.rerun()
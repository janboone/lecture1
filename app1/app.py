import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="Lecture 1", layout="wide")

st.title("Compounded Interest")

st.header("Interactive: Compounded Interest Scenarios")
st.markdown("#### Scenario 1: High deposit, lower interest rate")
deposit1 = st.slider("Monthly deposit (Scenario 1)", min_value=50, max_value=2000, value=500, step=50, key="deposit1")
rate1 = st.slider("Monthly interest rate (%) (Scenario 1)", min_value=0.0, max_value=2.0, value=0.3, step=0.01, key="rate1") / 100

st.markdown("#### Scenario 2: Low deposit, higher interest rate")
deposit2 = st.slider("Monthly deposit (Scenario 2)", min_value=10, max_value=1000, value=100, step=10, key="deposit2")
rate2 = st.slider("Monthly interest rate (%) (Scenario 2)", min_value=0.0, max_value=2.0, value=1.0, step=0.01, key="rate2") / 100

calculate = st.button("Calculate", key="calculate_button")

if calculate: 
    months = 20 * 12  # 20 years
    balances1 = []
    balances2 = []
    b1 = 0
    b2 = 0
    for m in range(months + 1):
        balances1.append(b1)
        balances2.append(b2)
        b1 = b1 * (1 + rate1) + deposit1
        b2 = b2 * (1 + rate2) + deposit2

    years = np.arange(months + 1) / 12

    fig, ax = plt.subplots()
    ax.plot(years, balances1, label=f"Scenario 1: €{deposit1}/mo, {rate1*100:.2f}%/mo")
    ax.plot(years, balances2, label=f"Scenario 2: €{deposit2}/mo, {rate2*100:.2f}%/mo")
    ax.set_xlabel("Years")
    ax.set_ylabel("Account Balance (€)")
    ax.set_title("Compounded Interest: Two Scenarios")
    ax.legend()
    ax.grid(True)
    st.pyplot(fig)

    st.markdown("""
**Try adjusting the sliders above and press "Calculate"!**  
Notice how even a small increase in the interest rate can have a dramatic effect on the final balance, especially over long periods. This is the "power of compounded interest."
""")
else:
    st.info('Adjust the sliders and press "Calculate" to see the results.')

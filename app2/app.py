import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="Lecture 1", layout="wide")

st.header("Interactive: Employment Dynamics Simulation")
st.markdown("Set the probabilities and run the simulation:")

p_fired = st.slider("Probability of being fired (per employed person, per step)", min_value=0.0, max_value=0.5, value=0.05, step=0.01)
p_hired = st.slider("Probability of finding a job (per unemployed person, per step)", min_value=0.0, max_value=0.5, value=0.10, step=0.01)
n_people = 20
n_steps = st.slider("Number of time steps", min_value=20, max_value=200, value=100, step=10)

run_sim = st.button("Run Simulation", key="run_employment_sim")

if run_sim:
    employed = n_people
    unemployed = 0
    employed_hist = [employed]
    unemployed_hist = [unemployed]

    for t in range(n_steps):
        fired = np.random.binomial(employed, p_fired)
        hired = np.random.binomial(unemployed, p_hired)
        employed = employed - fired + hired
        unemployed = n_people - employed
        employed_hist.append(employed)
        unemployed_hist.append(unemployed)

    steps = np.arange(n_steps + 1)

    fig, ax = plt.subplots()
    ax.plot(steps, employed_hist, label="Employed")
    ax.plot(steps, unemployed_hist, label="Unemployed")
    ax.set_xlabel("Time step")
    ax.set_ylabel("Number of people")
    ax.set_title("Employment and Unemployment Over Time")
    ax.legend()
    ax.grid(True)
    st.pyplot(fig)

    st.markdown("""
**Try changing the probabilities and rerun the simulation!**  
Notice how the number of employed and unemployed people fluctuates over time, depending on the probabilities.
""")
else:
    st.info('Set the probabilities and press "Run Simulation" to see the results.')

st.divider()

st.header("Parameter Sweep: Long-run Unemployment Rate")
st.markdown(
        """
Explore how the long-run unemployment rate depends on the probability of finding a job.

- The probability of being fired is set by the slider above.
- The probability of finding a job is swept from 0.1 to 0.9.
- For each value, we simulate the process and compute the average unemployment rate in the long run (last 50 steps).
- The analytic steady-state unemployment rate $u$ solves:  
  $$
  p_{\\text{fired}} \\cdot (1-u) = p_{\\text{hired}} \\cdot u
  $$
  so
  $$
  u = \\frac{p_{\\text{fired}}}{p_{\\text{fired}} + p_{\\text{hired}}}
  $$
"""
    )

sweep_btn = st.button("Sweep Parameter", key="sweep_button")
if sweep_btn:
    n_people = 20
    n_steps = 200
    sweep_p_hired = np.linspace(0.1, 0.9, 30)
    avg_unemp = []
    analytic_unemp = []
    for p_h in sweep_p_hired:
        employed = n_people
        unemployed = 0
        unemployed_hist = [unemployed]
        for t in range(n_steps):
            fired = np.random.binomial(employed, p_fired)
            hired = np.random.binomial(unemployed, p_h)
            employed = employed - fired + hired
            unemployed = n_people - employed
            unemployed_hist.append(unemployed)
        # Average unemployment rate over last 50 steps
        avg_unemp.append(np.mean(unemployed_hist[-50:]) / n_people)
        # Analytic steady-state
        u_analytic = p_fired / (p_fired + p_h)
        analytic_unemp.append(u_analytic)

    fig, ax = plt.subplots()
    ax.plot(sweep_p_hired, avg_unemp, label="Simulated (last 50 steps)")
    ax.plot(sweep_p_hired, analytic_unemp, '--', label="Analytic steady-state")
    ax.set_xlabel("Probability of finding a job")
    ax.set_ylabel("Unemployment rate")
    ax.set_title("Long-run Unemployment Rate vs. Probability of Finding a Job")
    ax.legend()
    ax.grid(True)
    st.pyplot(fig)

    st.markdown(
            """
The plot shows the average unemployment rate (from simulation) and the analytic steady-state value as a function of the probability of finding a job.

- The analytic solution matches the simulation well, especially for larger populations and longer runs.
- Try changing the probability of being fired and rerun the sweep!
"""
        )
else:
    st.info('Press "Sweep Parameter" to run the parameter sweep and see the results.')

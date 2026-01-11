import streamlit as st

st.set_page_config(page_title="LLM Model Selection Referee")

st.title("🧠 LLM Model Selection Referee")
st.write(
    "This tool helps you choose the right Large Language Model "
    "by comparing options and explaining trade-offs."
)

st.divider()

# -------------------------
# User Inputs
# -------------------------
use_case = st.selectbox(
    "Primary use case",
    ["Chatbot", "Code generation", "Document analysis", "AI agents"]
)

cost_sensitivity = st.selectbox(
    "Cost sensitivity",
    ["Low", "Medium", "High"]
)

long_context = st.selectbox(
    "Need long context handling?",
    ["No", "Yes"]
)

safety_importance = st.selectbox(
    "Safety & alignment importance",
    ["Low", "High"]
)

latency_sensitivity = st.selectbox(
    "Latency sensitivity",
    ["Low", "High"]
)

st.divider()

# -------------------------
# Decision Logic (Dynamic)
# -------------------------
scores = {
    "OpenAI (ChatGPT-5 / 5.1)": 0,
    "Claude (Anthropic)": 0,
    "Gemini (Google)": 0
}

reasons = {
    "OpenAI (ChatGPT-5 / 5.1)": [],
    "Claude (Anthropic)": [],
    "Gemini (Google)": []
}

# Use case logic
if use_case == "Code generation":
    scores["OpenAI (ChatGPT-5 / 5.1)"] += 3
    reasons["OpenAI (ChatGPT-5 / 5.1)"].append("Strongest coding and reasoning capabilities")
elif use_case == "Document analysis":
    scores["Claude (Anthropic)"] += 3
    reasons["Claude (Anthropic)"].append("Excels at long-form document understanding")
elif use_case == "AI agents":
    scores["OpenAI (ChatGPT-5 / 5.1)"] += 2
    reasons["OpenAI (ChatGPT-5 / 5.1)"].append("Mature agent tooling and ecosystem")

# Cost sensitivity
if cost_sensitivity == "High":
    scores["Gemini (Google)"] += 2
    reasons["Gemini (Google)"].append("More cost-effective for high-volume usage")
elif cost_sensitivity == "Low":
    scores["OpenAI (ChatGPT-5 / 5.1)"] += 1

# Long context
if long_context == "Yes":
    scores["Claude (Anthropic)"] += 3
    reasons["Claude (Anthropic)"].append("Industry-leading context window")

# Safety
if safety_importance == "High":
    scores["Claude (Anthropic)"] += 2
    reasons["Claude (Anthropic)"].append("More conservative and safety-focused responses")

# Latency
if latency_sensitivity == "High":
    scores["Gemini (Google)"] += 1
    reasons["Gemini (Google)"].append("Optimized for lower latency in GCP environments")

# Winner
winner = max(scores, key=scores.get)

# -------------------------
# UI Output
# -------------------------
if st.button("Compare Models"):
    st.subheader("🔍 Model Comparison (Dynamic)")

    for model, score in scores.items():
        st.markdown(f"### {model}")
        st.markdown(f"**Score:** {score}")
        if reasons[model]:
            st.markdown("**Why it scored points:**")
            for r in reasons[model]:
                st.markdown(f"- {r}")
        else:
            st.markdown("_No strong alignment with selected constraints_")

    st.divider()
    st.subheader("✅ Recommendation")
    st.success(f"**Best Fit: {winner}**")

    st.markdown("### Why this model?")
    for r in reasons[winner]:
        st.markdown(f"- {r}")

    st.markdown("""
### Trade-offs
Choosing this model means accepting trade-offs in areas like cost, ecosystem maturity,
or safety alignment compared to the other options. The goal is not the *best model*,
but the *best fit for your constraints*.
""")


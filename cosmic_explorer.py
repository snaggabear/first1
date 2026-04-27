import streamlit as st
import pandas as pd

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Cosmic Explorer",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Sidebar ───────────────────────────────────────────────────────────────────
st.sidebar.title("🚀 Cosmic Explorer")
st.sidebar.markdown("---")
choice = st.sidebar.radio(
    "Navigate to:",
    ["🏠 Home", "🧠 Space Quiz", "🛰️ Mission Planner"],
)

# ═══════════════════════════════════════════════════════════════════════════════
# HOME
# ═══════════════════════════════════════════════════════════════════════════════
if choice == "🏠 Home":
    st.title("🚀 Cosmic Explorer")
    st.subheader("Your Interstellar Adventure Awaits!")
    st.markdown("---")

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("🪐 Planets", "8")
    col2.metric("⭐ Stars (Milky Way)", "200B+")
    col3.metric("🌌 Observable Universe", "93B ly")
    col4.metric("🔭 Possibilities", "∞")

    st.markdown("---")
    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            st.subheader("🧠 Space Quiz")
            st.write("Think you know your cosmos? Test your knowledge with our interstellar trivia challenge. Earn your astronaut wings! 🌟")

    with col2:
        with st.container(border=True):
            st.subheader("🛰️ Mission Planner")
            st.write("Design your own space mission — name your spacecraft, pick your launch date, and get a personalised mission briefing. 🚀")

    st.info("✨ Use the sidebar to navigate between sections.")


# ═══════════════════════════════════════════════════════════════════════════════
# SPACE QUIZ
# ═══════════════════════════════════════════════════════════════════════════════
elif choice == "🧠 Space Quiz":
    st.title("🧠 Space Quiz")
    st.caption("Test your cosmic knowledge — 3 questions, no peeking!")
    st.markdown("---")

    with st.container(border=True):
        q1 = st.radio(
            "🪐 Q1: What is the largest planet in our solar system?",
            ["Earth", "Jupiter", "Mars"],
        )

    with st.container(border=True):
        q2 = st.radio(
            "👨‍🚀 Q2: Who was the first human to travel into space?",
            ["Neil Armstrong", "Buzz Aldrin", "Yuri Gagarin"],
        )

    with st.container(border=True):
        q3 = st.radio(
            "🌌 Q3: What galaxy do we live in?",
            ["Milky Way Galaxy", "Andromeda Galaxy", "Whirlpool Galaxy"],
        )

    st.markdown("---")

    if st.button("🚀 Submit Quiz", use_container_width=True):
        score = 0
        score += 1 if q1 == "Jupiter" else 0
        score += 1 if q2 == "Yuri Gagarin" else 0
        score += 1 if q3 == "Milky Way Galaxy" else 0

        if score == 3:
            st.success(f"🏆 Perfect score: {score}/3 — You're a true astronaut!")
        elif score == 2:
            st.success(f"🌟 Great work! {score}/3 — Almost there!")
        elif score == 1:
            st.warning(f"🌍 Keep exploring! {score}/3 — You'll get there!")
        else:
            st.error(f"☄️ {score}/3 — Time to study the cosmos!")

        results = pd.DataFrame({
            "Question": [
                "Largest planet in solar system?",
                "First human in space?",
                "Our galaxy?",
            ],
            "Your Answer": [q1, q2, q3],
            "Correct Answer": ["Jupiter", "Yuri Gagarin", "Milky Way Galaxy"],
            "Result": [
                "✅" if q1 == "Jupiter"          else "❌",
                "✅" if q2 == "Yuri Gagarin"     else "❌",
                "✅" if q3 == "Milky Way Galaxy" else "❌",
            ],
        })
        st.subheader("📋 Quiz Results")
        st.table(results)


# ═══════════════════════════════════════════════════════════════════════════════
# MISSION PLANNER
# ═══════════════════════════════════════════════════════════════════════════════
elif choice == "🛰️ Mission Planner":
    st.title("🛰️ Mission Planner")
    st.caption("Design your very own space mission.")
    st.markdown("---")

    with st.container(border=True):
        st.subheader("🛸 Mission Details")
        col1, col2 = st.columns(2)
        with col1:
            spacecraft = st.text_input("🚀 Spacecraft name", "Star Explorer")
            spaceship_type = st.selectbox(
                "🛸 Spaceship type",
                ["Rocket", "Shuttle", "Space Station", "Deep Space Probe"],
            )
        with col2:
            launch_date = st.date_input("📅 Launch date")
            launch_time = st.time_input("⏰ Launch time")

    with st.container(border=True):
        st.subheader("💬 Mission Motto")
        category = st.selectbox(
            "Choose a motivational theme:",
            ["Exploration", "Discovery", "Adventure"],
        )
        quotes = {
            "Exploration": "To explore the universe is to explore ourselves.",
            "Discovery":   "Discovery is seeing what everybody else has seen, and thinking what nobody else has thought.",
            "Adventure":   "Space is an adventure worth taking.",
        }
        st.info(f'✨ "{quotes[category]}"')

    st.markdown("---")

    if st.button("💾 Save Mission", use_container_width=True):
        st.success(
            f"✅ Mission '{spacecraft}' confirmed! "
            f"Launching on {launch_date} at {launch_time} aboard a {spaceship_type}. "
            f"Godspeed, Commander! 🚀"
        )
        st.balloons()

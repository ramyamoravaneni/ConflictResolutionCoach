import streamlit as st
st.set_page_config(
    page_title="Conflict Resolution Coach",
    page_icon="🕊️",
    layout="centered"
)
if "page" not in st.session_state:
    st.session_state.page = 1
for key in ["conflict_text", "emotion", "emotion_level", "conflict_type", "summary"]:
    if key not in st.session_state:
        st.session_state[key] = ""
TOTAL_STEPS = 6
with st.sidebar:
    st.title("🤖 Agent Status")
    st.write("**System Type:** Multi-Agent")
    st.write("**Agents Used:**")
    st.write("• Conflict Listener")
    st.write("• Emotion Analyzer")
    st.write("• Conflict Classifier")
    st.write("• Solution Mediator")
    st.write("• Communication Coach")
    st.divider()
    st.write("**Detected Emotion:**")
    st.info(st.session_state.emotion or "—")
    st.write("**Conflict Type:**")
    st.info(st.session_state.conflict_type or "—")
if st.session_state.page == 1:
    st.title("🕊️ Conflict Resolution Coach")
    st.write("AI-based real-time mediation system")

    st.caption("Step 1 of 6 – System Start")
    if st.button("Start"):
        st.session_state.page = 2
        st.rerun()
elif st.session_state.page == 2:
    st.header("📝 Conflict Listener Agent")
    st.caption("Step 2 of 6 – Understanding the conflict")

    st.session_state.conflict_text = st.text_area(
        "Describe the conflict between the two persons:"
    )
    if st.button("Next"):
        st.session_state.page = 3
        st.rerun()
elif st.session_state.page == 3:
    st.header("💭 Emotion Analyzer Agent")
    st.caption("Step 3 of 6 – Detecting emotions")
    text = st.session_state.conflict_text.lower()
    if any(w in text for w in ["angry", "frustrated", "blame", "ignored"]):
        emotion = "Anger / Frustration"
        level = "High"
    elif any(w in text for w in ["sad", "hurt", "upset"]):
        emotion = "Sadness"
        level = "Medium"
    elif any(w in text for w in ["stress", "pressure", "worried"]):
        emotion = "Stress"
        level = "Medium"
    else:
        emotion = "Neutral"
        level = "Low"
    st.success(f"Detected Emotion: {emotion}")
    st.write(f"Emotion Intensity: **{level}**")
    st.session_state.emotion = emotion
    st.session_state.emotion_level = level
    if st.button("Next"):
        st.session_state.page = 4
        st.rerun()
elif st.session_state.page == 4:
    st.header("⚖️ Conflict Classifier Agent")
    st.caption("Step 4 of 6 – Identifying conflict type")

    text = st.session_state.conflict_text.lower()

    if any(w in text for w in ["team", "manager", "leader", "work"]):
        ctype = "Workplace / Team Conflict"
    elif any(w in text for w in ["friend", "roommate", "family"]):
        ctype = "Personal Relationship Conflict"
    elif any(w in text for w in ["teacher", "professor"]):
        ctype = "Academic Authority Conflict"
    else:
        ctype = "General Communication Conflict"
    st.info(ctype)
    st.session_state.conflict_type = ctype
    if st.button("Next"):
        st.session_state.page = 5
        st.rerun()
elif st.session_state.page == 5:
    st.header("🧠 Neutral Conflict Summary")
    st.caption("Step 5 of 6 – Objective understanding")
    summary = (
        f"This conflict appears to be a **{st.session_state.conflict_type}**. "
        f"The emotional state involved shows **{st.session_state.emotion}** "
        f"with **{st.session_state.emotion_level} intensity**. "
        "The issue mainly arises due to communication gaps and unmet expectations."
    )
    st.write(summary)
    st.session_state.summary = summary
    if st.button("Next"):
        st.session_state.page = 6
        st.rerun()
elif st.session_state.page == 6:
    st.header("🤝 Resolution & Communication Coach")
    st.caption("Step 6 of 6 – Conflict resolution")
    if st.session_state.conflict_type == "Workplace / Team Conflict":
        st.write("✔ Define roles clearly")
        st.write("✔ Share feedback privately")
        st.write("✔ Schedule regular check-ins")
        msg = "Let’s clearly define our roles and communicate openly to work better as a team."
    elif st.session_state.conflict_type == "Personal Relationship Conflict":
        st.write("✔ Express feelings calmly")
        st.write("✔ Avoid blame")
        st.write("✔ Listen actively")
        msg = "I value our relationship and want to talk calmly to understand each other."
    elif st.session_state.conflict_type == "Academic Authority Conflict":
        st.write("✔ Request a one-to-one discussion")
        st.write("✔ Ask for constructive feedback")
        st.write("✔ Stay respectful")
        msg = "I would like to discuss my concerns and understand how I can improve."
    else:
        st.write("✔ Improve communication")
        st.write("✔ Clarify misunderstandings")
        msg = "Let’s communicate calmly and resolve this misunderstanding."
    st.subheader("🗣️ Suggested Communication")
    st.info(msg)
    if st.button("Restart"):
        st.session_state.page = 1
        st.rerun()
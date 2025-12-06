import streamlit as st

# -----------------------------------------------------------
# SCENARIO BANK
# -----------------------------------------------------------

scenarios = [
    {
        "id": 1,
        "title": "U12 Player on a U15 Team",
        "prompt": (
            "A club wants to register a U12 player on a U15 IModel team. "
            "They argue the player is highly skilled and has previously played 'up' "
            "in other leagues. What do you tell them, and which rule supports your answer?"
        ),
        "ideal_answer": (
            "Under IModel rules, a player can only be rostered to a team that is within "
            "two birth years of their age. U12 players cannot be registered to any IModel "
            "team (U13+). Even highly skilled players must follow the eligibility rules. "
            "Therefore, the U12 player is not permitted to join the U15 team."
        ),
        "key_points": [
            "two years",
            "u12",
            "not permitted",
            "eligibility",
            "u13"
        ],
        "policy_reference": "Section 7 – Player Eligibility (IModel Rules & Regulations, 2025)"
    },
    {
        "id": 2,
        "title": "Call-Up Limits",
        "prompt": (
            "A U14 coach wants to call up four players from their U13 team for a game because "
            "several players are away. Can they do this? Explain the rule and any limits."
        ),
        "ideal_answer": (
            "No, the coach cannot call up four players. The maximum number of call-ups allowed "
            "per game is three. Call-ups must come from the same club and must be within the "
            "two-year age window. The coach must proceed with a maximum of three call-ups."
        ),
        "key_points": [
            "three",
            "max",
            "call ups",
            "limit",
            "same club"
        ],
        "policy_reference": "Section 7(c) – Call-Ups (IModel Rules & Regulations, 2025)"
    },
    {
        "id": 3,
        "title": "36-Hour Forfeit Scenario",
        "prompt": (
            "A team emails 36 hours before kickoff to say they cannot field enough players and "
            "request a reschedule without penalty. What do you tell them?"
        ),
        "ideal_answer": (
            "Because the notice is less than 48 hours before kickoff, the game is considered "
            "a forfeit. The team will be fined according to the IModel fee structure, and the "
            "game will not be rescheduled. Only notice given more than 48 hours in advance "
            "avoids the fine, and even then only once per season."
        ),
        "key_points": [
            "less than 48",
            "forfeit",
            "fine",
            "not rescheduled",
            "one time"
        ],
        "policy_reference": "Section 15(d–e) – Rescheduled Games (IModel Rules & Regulations, 2025)"
    },
    {
        "id": 4,
        "title": "Parent Sideline Misconduct",
        "prompt": (
            "During a match, a parent repeatedly shouts at the referee. Warnings do not stop the "
            "behavior. As a team or club official, what does the Code of Conduct require you to do?"
        ),
        "ideal_answer": (
            "The Code of Conduct requires that clubs ensure parents behave respectfully toward "
            "match officials. Clubs are responsible for parent conduct. Persistent abuse must be "
            "addressed immediately, and violations may result in discipline or fines."
        ),
        "key_points": [
            "club responsible",
            "conduct",
            "respect",
            "officials",
            "discipline"
        ],
        "policy_reference": "Appendix A – Code of Conduct (IModel Rules & Regulations, 2025)"
    }
]


# -----------------------------------------------------------
# EVALUATION FUNCTION
# -----------------------------------------------------------

def evaluate_answer(user_answer, scenario):
    text = user_answer.lower()
    hits = sum(1 for k in scenario["key_points"] if k in text)
    score = hits / len(scenario["key_points"])
    return score


# -----------------------------------------------------------
# STREAMLIT APPLICATION
# -----------------------------------------------------------

def main():
    st.title("IModel Policy Simulation Lab")
    st.write("Practice real decision-making scenarios using the IModel Rules & Regulations.")

    # Scenario selector
    selected = st.selectbox(
        "Choose a scenario:",
        scenarios,
        format_func=lambda s: f"{s['id']}. {s['title']}"
    )

    st.markdown("### Scenario")
    st.write(selected["prompt"])

    user_answer = st.text_area("How would you respond? Explain your reasoning:")

    if st.button("Get Coaching Feedback"):
        if not user_answer.strip():
            st.warning("Please enter your response first.")
        else:
            score = evaluate_answer(user_answer, selected)

            # Determine score level
            if score >= 0.75:
                level = "Strong"
                msg = "You captured most of the key rules and reasoning."
            elif score >= 0.40:
                level = "Partial"
                msg = "You're on the right track but missed some key details."
            else:
                level = "Needs Improvement"
                msg = "You missed several key rules. Review the policy reference."

            st.subheader(f"AI Coach Feedback: {level}")
            st.write(msg)

            st.markdown("### Ideal Response")
            st.write(selected["ideal_answer"])

            st.markdown("### Policy Reference")
            st.write(selected["policy_reference"])

            st.markdown("---")
            st.markdown("#### Reflection Question")
            st.write("What part of this rule would be hardest to remember during a real call?")


if __name__ == "__main__":
    main()

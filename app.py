import streamlit as st
import pandas as pd

# -----------------------------
# Page config (Mobile friendly)
# -----------------------------
st.set_page_config(
    page_title="Weekly Duty Schedule",
    layout="wide"
)

st.title("📅 Weekly Duty Schedule")

# -----------------------------
# Schedule Data
# -----------------------------
data = {
    "Day": [
        "Sunday", "Monday", "Tuesday", "Wednesday",
        "Thursday", "Friday", "Saturday"
    ],
    "Morning (8am-4pm)": [
        "Kamran, Luqman",
        "Minhaj, Luqman",
        "Minhaj, Luqman",
        "Minhaj, Luqman",
        "Minhaj, Luqman",
        "Minhaj, Luqman",
        "Minhaj, Kamran"
    ],
    "Mid (12pm-8pm)": [
        "",
        "Kamran",
        "Kamran, Talib",
        "Kamran",
        "Kamran",
        "",
        ""
    ],
    "Evening (4pm-12am)": [
        "Arif, Tabish",
        "Arif, Tabish",
        "Arif, Tabish",
        "Talib, Tabish",
        "Arif, Talib",
        "Arif, Tabish",
        "Arif, Tabish"
    ],
    "Night (12am-8am)": [
        "Sikandar, Talib",
        "Sikandar, Fahad",
        "Sikandar, Fahad",
        "Sikandar, Fahad",
        "Sikandar, Fahad",
        "Sikandar, Fahad",
        "Talib, Fahad"
    ],
    "Weekly Off": [
        "Minhaj, Fahad",
        "Talib",
        "",
        "Arif",
        "Tabish",
        "Kamran, Talib (Changeover)",
        "Luqman, Sikandar"
    ]
}

df = pd.DataFrame(data)

# -----------------------------
# Sidebar - Staff List
# -----------------------------
staff_members = [
    "Arif", "Tabish", "Kamran", "Luqman",
    "Minhaj", "Talib", "Sikandar", "Fahad"
]

st.sidebar.header("👤 Staff Members")

# Toggle logic using session_state
if "selected_person" not in st.session_state:
    st.session_state.selected_person = None

for person in staff_members:
    if st.sidebar.button(person, use_container_width=True):
        if st.session_state.selected_person == person:
            st.session_state.selected_person = None
        else:
            st.session_state.selected_person = person

selected = st.session_state.selected_person

# -----------------------------
# Highlight Function
# -----------------------------
def highlight_person(val):
    if selected and isinstance(val, str) and selected in val:
        return (
            "background-color: #cfe8ff;"
            "color: #000000;"
            "font-weight: bold;"
        )
    return ""

# -----------------------------
# Display Table
# -----------------------------
st.subheader("🗓 Weekly Schedule")

styled_df = df.style.applymap(highlight_person)

st.dataframe(
    styled_df,
    use_container_width=True,
    hide_index=True
)

# -----------------------------
# Selected Person Info
# -----------------------------
if selected:
    st.markdown(f"### 🔍 Schedule for **{selected}**")

    person_rows = df[df.apply(
        lambda row: row.astype(str).str.contains(selected).any(), axis=1
    )]

    st.dataframe(
        person_rows,
        use_container_width=True,
        hide_index=True
    )

# -----------------------------
# Footer Note
# -----------------------------
st.markdown("---")
st.info("ℹ️ **Majid is on Leaves**")

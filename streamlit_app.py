import streamlit as st
import pandas as pd
USERNAME = "admin"
PASSWORD = "admin123"


@st.cache_data
def load_data():
    df = pd.read_csv(r"D:\residential energy saver-2\data\energy_data.csv")
    # Optional: standardize column names (no spaces)
    df.rename(columns=lambda x: x.strip().replace(" ", "_"), inplace=True)
    return df


def show_login():
    st.title("🔐 Energy Manager Login")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    if st.button("Login"):
        if username == USERNAME and password == PASSWORD:
            st.session_state.logged_in = True
            st.session_state.username = username
            st.success("✅ Login successful!")
            st.rerun()
        else:
            st.error("❌ Invalid username or password")


def show_dashboard():
    st.sidebar.title("🏢 Block & Floor Selection")
    block = st.sidebar.selectbox("Select Block", ["A", "B", "C","D","E","F"])
    floor = st.sidebar.selectbox("Select Floor", ["1", "2", "3", "4"])
    show = st.sidebar.checkbox("Show Rooms")

    df = load_data()
    if show:
        filtered = df[(df["Block"] == block) & (df["Floor"] == int(floor))]
        st.write(f"### Energy Usage for Block {block}, Floor {floor}")
        st.dataframe(filtered)

        
        metadata_cols = ['Block', 'Floor', 'Room_ID', 'Energy_Used_kWh', 'Human_Present', 'Running_Hours']
        appliance_cols = [col for col in df.columns if col not in metadata_cols]

        for _, row in filtered.iterrows():
            st.markdown(f"*Room {row['Room_ID']}*")
            st.text(f"Energy Used: {row['Energy_Used_kWh']} kWh | Occupied: {row['Human_Present']}")

            
            appliance_status = []
            for app in appliance_cols:
                status = "On" if row[app] > 0 else "Off"
                appliance_status.append(f"{app}: {status}")
            st.text(" | ".join(appliance_status))
            st.markdown("---")


if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if st.session_state.logged_in:
    show_dashboard()
else:
    show_login()

import streamlit as st
import plotly.express as px
import pandas as pd
import time

# ---------------- CONFIG ----------------
st.set_page_config(
    page_title="Interactive Dashboard",
    page_icon="⚡",
    layout="wide"
)

# ---------------- SIDEBAR ----------------
st.sidebar.title("⚡ Interactive App")
page = st.sidebar.radio("Navigate", ["Home", "Charts", "Data Table", "Calculator"])

st.sidebar.markdown("---")
st.sidebar.write("Made for share.streamlit.io 🚀")


# ---------------- HOME PAGE ----------------
if page == "Home":
    st.title("✨ Interactive Streamlit App")
    st.write("This app has interactive UI, animations, charts, and a clean UX.")

    # Loading animation
    with st.spinner("Loading components..."):
        time.sleep(1)

    # Cards section
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Users", "1,240", "+120")
    with col2:
        st.metric("Engagement", "87%", "+12%")
    with col3:
        st.metric("Bounce Rate", "21%", "-4%")

    st.markdown("---")
    st.subheader("📌 About This App")
    st.write("""
    - Clean modern UI  
    - Sidebar navigation  
    - Animated elements  
    - Interactive charts  
    - Data table  
    - Mini calculator  
    """)

# ---------------- CHARTS PAGE ----------------
if page == "Charts":
    st.title("📈 Interactive Charts")

    df = px.data.gapminder().query("year == 2007")

    option = st.selectbox("Select a chart type", ["Scatter Plot", "Bar Chart", "Bubble Chart"])

    if option == "Scatter Plot":
        fig = px.scatter(df, x="gdpPercap", y="lifeExp",
                         size="pop", color="continent", hover_name="country")
        st.plotly_chart(fig, use_container_width=True)

    elif option == "Bar Chart":
        fig = px.bar(df, x="continent", y="pop", color="continent")
        st.plotly_chart(fig, use_container_width=True)

    elif option == "Bubble Chart":
        fig = px.scatter(df, x="lifeExp", y="pop", size="gdpPercap",
                         color="continent", hover_name="country")
        st.plotly_chart(fig, use_container_width=True)


# ---------------- DATA TABLE PAGE ----------------
if page == "Data Table":
    st.title("📄 View Sample Data")

    df = px.data.tips()
    st.dataframe(df, use_container_width=True)

    st.download_button("Download CSV", df.to_csv(index=False), "data.csv")


# ---------------- CALCULATOR PAGE ----------------
if page == "Calculator":
    st.title("🧮 Mini Calculator")

    col1, col2 = st.columns(2)

    with col1:
        a = st.number_input("Enter first number", value=0.0)
    with col2:
        b = st.number_input("Enter second number", value=0.0)

    operation = st.selectbox("Operation", ["+", "-", "*", "/", "%", "^"])

    if st.button("Calculate"):
        try:
            if operation == "+":
                result = a + b
            elif operation == "-":
                result = a - b
            elif operation == "*":
                result = a * b
            elif operation == "/":
                result = a / b if b != 0 else "Error: Divide by zero"
            elif operation == "%":
                result = a % b if b != 0 else "Error: Modulo by zero"
            elif operation == "^":
                result = a ** b

            st.success(f"Result: {result}")
        except:
            st.error("Invalid input")

    st.markdown("---")
    st.caption("A simple calculator inside an interactive app.")

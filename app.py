import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/clickstream.csv")

# Title
st.title("📊 Amazon-like Clickstream Analysis")

# Show dataset
st.subheader("Dataset")
st.write(df)

# -----------------------------
# Most Visited Pages
# -----------------------------
st.subheader("Most Visited Pages")

page_counts = df["Page"].value_counts()

fig = plt.figure()
page_counts.plot(kind='bar')

plt.xlabel("Pages")
plt.ylabel("Visits")
plt.title("Most Visited Pages")

st.pyplot(fig)

# -----------------------------
# User Clickstream
# -----------------------------
st.subheader("User Clickstream")

user = st.selectbox("Select User", df["User"].unique())

user_data = df[df["User"] == user]

path = " → ".join(user_data["Page"].tolist())

st.write(path)

# -----------------------------
# Recommendations
# -----------------------------
st.subheader("Recommendations")

st.write("Recommended Products:")
st.write(["Mobile", "Headphones", "Electronics"])

st.write("Customers Also Bought:")
st.write(["Earphones", "Charger"])

st.write("Marketing Action:")
st.write("Send Discount Email")
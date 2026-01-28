import streamlit as st
import math
import pandas as pd
import random
import matplotlib.pyplot as plt

st.set_page_config(layout="wide")

st.title("Nearby Restaurant Finder — Demonstrating Euclidean Distance")

st.markdown("""

Distance is computed using the Euclidean formula:

**d = √((x − ux)² + (y − uy)²)**
""")

# Sidebar
st.sidebar.header("User Location")

ux = st.sidebar.slider("User X", -10.0, 10.0, 0.0)
uy = st.sidebar.slider("User Y", -10.0, 10.0, 0.0)

num_restaurants = st.sidebar.slider("Number of Restaurants", 5, 30, 10)
top_k = st.sidebar.slider("Show nearest K", 1, num_restaurants, 5)

# Generate random restaurants
random.seed(42)
restaurants = []

for i in range(num_restaurants):
    restaurants.append({
        "name": f"Restaurant {i+1}",
        "x": random.uniform(-10, 10),
        "y": random.uniform(-10, 10),
    })

# Distance function
def euclidean(x1, y1, x2, y2):
    return math.sqrt((x1 - x2)**2 + (y1 - y2)**2)

rows = []
for r in restaurants:
    d = euclidean(ux, uy, r["x"], r["y"])
    rows.append({
        "Restaurant": r["name"],
        "X": r["x"],
        "Y": r["y"],
        "Distance": round(d, 3)
    })

df = pd.DataFrame(rows).sort_values(by="Distance")

nearest = df.head(top_k)

# Layout
left, right = st.columns(2)

with left:
    st.subheader("Restaurants Sorted by Distance")
    st.dataframe(nearest, use_container_width=True)

with right:
    st.subheader("2D Map View")

    fig, ax = plt.subplots()

    # Plot all restaurants
    ax.scatter(df["X"], df["Y"])
    ax.scatter(nearest["X"], nearest["Y"], s=120)

    # Plot user
    ax.scatter([ux], [uy], marker="*", s=200)

    for _, row in df.iterrows():
        ax.text(row["X"] + 0.1, row["Y"] + 0.1, row["Restaurant"], fontsize=8)

    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_title("User and Restaurants in 2D Space")

    st.pyplot(fig)

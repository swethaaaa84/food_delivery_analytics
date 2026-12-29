"""Food delivery dashboard. Run: streamlit run dashboard.py (needs Zomato Dataset.csv)."""
import pandas as pd
import plotly.express as px
import streamlit as st

TIME = "Time_taken (min)"
COLORS = ["#F4A261", "#E76F9F", "#8AB4F8", "#80CBC4"]

st.set_page_config(page_title="Food Delivery Dashboard", layout="wide")
st.markdown("""<style>
[data-testid="stHeader"] {background:transparent;}
h4 {color:#8AB4F8 !important;}
.stApp {background:linear-gradient(135deg,#2b1424,#111c33); color:#eee;}
[data-testid="stSidebar"] {background:#1f1f24;}
[data-testid="stSidebar"] label, [data-testid="stSidebar"] h2 {color:#eee !important;}
.title {background:#2d2d31; border:1px solid #45557a; border-radius:8px; padding:12px;
        text-align:center; color:#f1e3a6; font-size:30px; font-weight:700; margin-bottom:12px;}
.card {background:#2d2d31; border:1px solid #45557a; border-radius:10px; padding:14px;
       text-align:center; margin-bottom:12px;}
.card b {display:block; font-size:30px; color:white;}
.card span {color:#8AB4F8;}
</style>""", unsafe_allow_html=True)


@st.cache_data
def load():
    df = pd.read_csv("Zomato Dataset.csv")
    df["Date"] = pd.to_datetime(df.Order_Date, format="%d-%m-%Y", errors="coerce")
    df.loc[df.Delivery_person_Ratings > 5, "Delivery_person_Ratings"] = None
    for col in ["City", "Road_traffic_density", "Weather_conditions"]:
        df[col] = df[col].fillna("Unknown").astype(str).str.strip()
    return df


def show(fig, title):
    st.markdown(f"#### {title}")
    fig.update_layout(title_text="", template="plotly_dark", height=330,
                      paper_bgcolor="#2d2d31", plot_bgcolor="#2d2d31",
                      font=dict(color="white", family="Arial, sans-serif"),
                      legend=dict(font=dict(color="white")),
                      margin=dict(l=20, r=20, t=20, b=20))
    fig.update_xaxes(tickfont_color="white", title_font_color="white")
    fig.update_yaxes(tickfont_color="white", title_font_color="white")
    st.plotly_chart(fig, theme=None)


df = load()
with st.sidebar:
    st.header("Filters")
    for label, col in [("City", "City"), ("Traffic", "Road_traffic_density"),
                       ("Weather", "Weather_conditions")]:
        picked = st.multiselect(label, sorted(df[col].unique()), placeholder="All")
        if picked:
            df = df[df[col].isin(picked)]

st.markdown('<div class="title">Food Delivery Intelligence Dashboard</div>',
            unsafe_allow_html=True)
if df.empty:
    st.info("No orders match these filters. Remove one to continue.")
    st.stop()

cards = [(f"{len(df):,}", "Total orders"),
         (f"{df[TIME].mean():.1f} min", "Average delivery time"),
         (f"{df.Delivery_person_Ratings.mean():.2f}", "Average rider rating"),
         (f"{(df[TIME] > 30).mean():.1%}", "Orders over 30 min")]
for col, (value, label) in zip(st.columns(4), cards):
    col.markdown(f'<div class="card"><b>{value}</b><span>{label}</span></div>',
                 unsafe_allow_html=True)

left, right = st.columns(2)
with left:
    daily = df.groupby("Date").size().reset_index(name="Orders")
    show(px.area(daily, x="Date", y="Orders", color_discrete_sequence=[COLORS[1]]),
         "Daily order trend")
with right:
    traffic = df.groupby("Road_traffic_density")[TIME].mean().sort_values().reset_index()
    show(px.bar(traffic, x=TIME, y="Road_traffic_density", orientation="h",
                color_discrete_sequence=[COLORS[0]], labels={"Road_traffic_density": ""}),
         "Delivery time by traffic")

left, right = st.columns(2)
with left:
    show(px.pie(df, names="Type_of_vehicle", hole=0.6, color_discrete_sequence=COLORS),
         "Orders by vehicle type")
with right:
    lat, lon = "Delivery_location_latitude", "Delivery_location_longitude"
    valid = df[df[lat].between(6, 38) & df[lon].between(68, 98)]
    spots = (valid.assign(la=valid[lat].round(0), lo=valid[lon].round(0))
             .groupby(["la", "lo"]).size().reset_index(name="Orders"))
    fig = px.scatter(spots, x="lo", y="la", size="Orders", render_mode="svg",
                     labels={"lo": "Longitude", "la": "Latitude"},
                     color_discrete_sequence=[COLORS[1]])
    show(fig, "Where orders are delivered")

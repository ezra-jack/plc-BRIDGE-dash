import streamlit as st
import os

from src.bridge import load_data, window, data_path
from src.kpis import throughput_pph, scrap_rate, oee_simple

try:
    from src.generator import generate as generate_data
except Exception:
    generate_data = None

st.set_page_config(page_title="PLC → MES Bridge", layout="wide")
st.title("PLC → MES Bridge")

# Status panel
path = data_path()
exists = os.path.exists(path)
st.sidebar.markdown("### Data Status")
st.sidebar.write(f"**Path:** `{path}`")
st.sidebar.write(f"**File exists:** `{exists}`")

win_minutes = st.sidebar.slider("Window (minutes)", 5, 60, 10, step=5)

# Button to generate quick sample data 
if st.sidebar.button("Generate sample data (300s)"):
    if generate_data:
        generate_data(seconds=300, live=False)
        st.sidebar.success("Generated 300s of sample data.")
    else:
        st.sidebar.error("Generator import failed. Run: python src/generator.py --seconds 300")

df = load_data()

if df.empty:
    st.info(
        "No data to display.\n\n"
        "Use the sidebar button **Generate sample data (300s)** or run:\n\n"
        "`python src/generator.py --seconds 300`\n\n"
        "Once the file exists, the dashboard will populate."
    )
else:
    dfw = window(df, minutes=win_minutes)
    tpph = throughput_pph(dfw)
    sr = scrap_rate(dfw)
    oee, A, Q = oee_simple(dfw)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Throughput (pph)", f"{tpph:,.1f}")
    c2.metric("Scrap Rate", f"{sr*100:.1f}%")
    c3.metric("OEE (A×Q)", f"{oee*100:.1f}%")
    c4.metric("A | Q", f"{A*100:.0f}% | {Q*100:.0f}%")

    st.subheader("Line Speed (simple trend)")
    try:
        st.line_chart(dfw.set_index("timestamp")[["line_speed"]])
    except Exception:
        st.warning("Unable to plot line speed — check that the CSV has 'timestamp' and 'line_speed' columns.")
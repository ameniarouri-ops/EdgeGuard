"""Streamlit demonstration dashboard."""

import pandas as pd
import plotly.express as px
import streamlit as st

from edgeguard.detector import RobustBaselineDetector
from edgeguard.features import extract_features
from edgeguard.sources.synthetic import SyntheticVibrationSource
from edgeguard.storage import EventStore

st.set_page_config(page_title="EdgeGuard", page_icon="📈", layout="wide")
st.title("EdgeGuard | Machine condition monitor")
st.caption("Software prototype · synthetic vibration stream · not a safety instrument")

source = SyntheticVibrationSource()
baseline = [extract_features(source.next_window("normal"), source.sample_rate_hz) for _ in range(40)]
detector = RobustBaselineDetector().fit(baseline)

with st.sidebar:
    st.subheader("Demo controls")
    scenario = st.selectbox("Simulated operating condition", ["normal", "imbalance", "impact"])
    windows = st.slider("Windows to analyse", min_value=1, max_value=20, value=8)
    run = st.button("Run analysis", type="primary")

if run:
    store = EventStore()
    records = []
    signal = None
    for _ in range(windows):
        signal = source.next_window(scenario)
        result = {
            "timestamp": pd.Timestamp.now(tz="UTC").isoformat(),
            "features": extract_features(signal, source.sample_rate_hz),
        }
        result.update(detector.score(result["features"]))
        records.append(result)
        if result["is_anomaly"]:
            store.add(result)

    last = records[-1]
    c1, c2, c3 = st.columns(3)
    c1.metric("Latest status", str(last["severity"]).upper())
    c2.metric("Anomaly score", f'{last["score"]:.2f}')
    c3.metric("Flagged windows", f'{sum(r["is_anomaly"] for r in records)} / {len(records)}')

    st.subheader("Latest vibration window")
    st.plotly_chart(
        px.line(
            x=[i / source.sample_rate_hz for i in range(len(signal))],
            y=signal,
            labels={"x": "Time (s)", "y": "Acceleration (arbitrary units)"},
        ),
        use_container_width=True,
    )
    st.subheader("Feature readings")
    st.dataframe(pd.DataFrame([r["features"] for r in records]), use_container_width=True)
    st.subheader("Detection explanation")
    for reason in last["reasons"]:
        st.write(f"- {reason}")
    st.subheader("Recent flagged events")
    history = store.recent()
    if history:
        st.dataframe(pd.DataFrame(history), use_container_width=True)
    else:
        st.info("No flagged events in the local event store.")
else:
    st.info("Choose a simulated condition and select **Run analysis** to generate a reproducible demo.")
    st.write("The detector learns its healthy reference from 40 simulated normal windows on startup.")

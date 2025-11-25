# src/dashboard.py
import streamlit as st
import json
from pathlib import Path
import pandas as pd
import time
import os

PROJECT_ROOT = Path(__file__).resolve().parents[1]
LOG_DIR = PROJECT_ROOT / "logs"
AUDIO_DIR = PROJECT_ROOT / "src" / "tmp_audio"
CONFIG_PATH = PROJECT_ROOT / "config.json"

st.set_page_config(page_title="GuardianVoice Dashboard", layout="wide")

def load_config():
    default = {"ALERT_THRESHOLD": 0.6, "ESCALATE_THRESHOLD": 0.85}
    if CONFIG_PATH.exists():
        try:
            c = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
            default.update(c)
        except Exception:
            pass
    return default

def list_logs():
    files = sorted(LOG_DIR.glob("incident_*.json"), key=lambda p: p.stat().st_mtime, reverse=True)
    rows = []
    for f in files:
        try:
            j = json.loads(f.read_text(encoding="utf-8"))
            j["_path"] = f
            # friendly timestamp
            j["_ts"] = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(j.get("ts", f.stat().st_mtime)))
            rows.append(j)
        except Exception:
            continue
    return rows

def main():
    st.title("GuardianVoice — Incident Dashboard")
    st.sidebar.header("Controls")
    cfg = load_config()
    alert_th = st.sidebar.slider("Alert threshold", 0.0, 1.0, float(cfg.get("ALERT_THRESHOLD", 0.6)), 0.01)
    escalate_th = st.sidebar.slider("Escalate threshold", 0.0, 1.0, float(cfg.get("ESCALATE_THRESHOLD", 0.85)), 0.01)
    if st.sidebar.button("Save thresholds"):
        cfg["ALERT_THRESHOLD"] = float(alert_th)
        cfg["ESCALATE_THRESHOLD"] = float(escalate_th)
        CONFIG_PATH.write_text(json.dumps(cfg, indent=2), encoding="utf-8")
        st.sidebar.success("Saved config.json (run_guardian will pick this up next loop)")

    st.sidebar.markdown("---")
    st.sidebar.markdown("**Live actions**")
    if st.sidebar.button("Refresh logs"):
        st.experimental_rerun()

    rows = list_logs()
    st.metric("Total incidents", len(rows))
    if rows:
        # summary dataframe
        df = pd.DataFrame([{
            "time": r.get("_ts"),
            "risk": r.get("risk"),
            "action": r.get("action"),
            "transcript": (r.get("transcript") or "")[:120],
            "file": str(r.get("audio_file", "")),
        } for r in rows])
        st.subheader("Recent incidents")
        st.dataframe(df, use_container_width=True, height=240)

        # detail panel
        st.subheader("Selected incident")
        sel = st.selectbox("Choose incident (newest first)", options=list(range(len(rows))), format_func=lambda i: f"{i+1} — {rows[i].get('_ts')} — risk {rows[i].get('risk'):.3f}")
        rec = rows[sel]
        col1, col2 = st.columns([2,1])
        with col1:
            st.markdown("**Transcript**")
            st.write(rec.get("transcript", ""))
            st.markdown("**Normalized / Flags**")
            st.json({"flags": rec.get("flags"), "ml_prob": rec.get("ml_prob"), "action": rec.get("action"), "risk": rec.get("risk")})
            # play audio if exists
            audio_path = rec.get("audio_file")
            if audio_path and Path(audio_path).exists():
                st.audio(str(Path(audio_path).resolve()), format="audio/wav")
            else:
                st.info("No audio file available for this incident.")
        with col2:
            st.metric("Risk score", value=f"{rec.get('risk'):.3f}")
            st.metric("Action", value=rec.get("action"))
            st.markdown("**Quick actions**")
            if st.button("Mark as reviewed"):
                # append reviewed flag
                try:
                    rec_path = Path(rec["_path"])
                    data = json.loads(rec_path.read_text(encoding="utf-8"))
                    data["reviewed"] = True
                    rec_path.write_text(json.dumps(data, indent=2), encoding="utf-8")
                    st.success("Marked reviewed")
                except Exception as e:
                    st.error("Failed to mark reviewed: " + str(e))
            if st.button("Delete incident"):
                try:
                    Path(rec["_path"]).unlink()
                    st.success("Deleted incident file")
                    st.rerun()
                except Exception as e:
                    st.error("Failed to delete: " + str(e))
    else:
        st.info("No incidents yet. Run the guardian and produce some logs.")

    st.markdown("---")
    st.caption("GuardianVoice dashboard — reads logs from ./logs and audio from ./src/tmp_audio. Use Save thresholds to update config.json.")

if __name__ == "__main__":
    main()

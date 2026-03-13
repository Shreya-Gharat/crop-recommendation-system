import streamlit as st
import pickle
import pandas as pd

st.set_page_config(
    page_title="Crop Advisor",
    page_icon="🌾",
    layout="centered"
)

# ─── Load Model ───────────────────────────────────────────────────────────────
@st.cache_resource
def load_model():
    with open("crop_model.pkl", "rb") as f:
        return pickle.load(f)

model = load_model()

# ─── Crop Insights ────────────────────────────────────────────────────────────
CROP_INSIGHTS = {
    "rice":        {"N": 80,  "P": 47,  "K": 40,  "note": "Thrives in waterlogged fields with high humidity."},
    "maize":       {"N": 77,  "P": 48,  "K": 43,  "note": "Grows well in well-drained loamy soil."},
    "chickpea":    {"N": 40,  "P": 68,  "K": 80,  "note": "Drought-resistant, suits dry and cool climates."},
    "kidneybeans": {"N": 20,  "P": 67,  "K": 20,  "note": "Needs moderate rainfall and well-drained soil."},
    "pigeonpeas":  {"N": 20,  "P": 67,  "K": 20,  "note": "Highly drought-tolerant, suits semi-arid regions."},
    "mothbeans":   {"N": 20,  "P": 45,  "K": 20,  "note": "Extremely drought-tolerant, suited for arid zones."},
    "mungbean":    {"N": 20,  "P": 47,  "K": 20,  "note": "Short-duration crop, good for crop rotation."},
    "blackgram":   {"N": 40,  "P": 67,  "K": 19,  "note": "Suits warm and humid conditions."},
    "lentil":      {"N": 18,  "P": 68,  "K": 19,  "note": "Cool-season crop, low water requirement."},
    "pomegranate": {"N": 18,  "P": 18,  "K": 40,  "note": "Drought-resistant, suits semi-arid climate."},
    "banana":      {"N": 100, "P": 82,  "K": 50,  "note": "Needs high humidity and warm temperatures."},
    "mango":       {"N": 20,  "P": 27,  "K": 30,  "note": "Suits tropical and subtropical climates."},
    "grapes":      {"N": 23,  "P": 132, "K": 200, "note": "Needs well-drained soil and warm dry summers."},
    "watermelon":  {"N": 100, "P": 10,  "K": 50,  "note": "Thrives in sandy loam soil with high temperatures."},
    "muskmelon":   {"N": 100, "P": 17,  "K": 50,  "note": "Needs warm climate and good drainage."},
    "apple":       {"N": 20,  "P": 134, "K": 200, "note": "Requires cold winters and well-drained hilly terrain."},
    "orange":      {"N": 20,  "P": 16,  "K": 10,  "note": "Suits subtropical climate with moderate rainfall."},
    "papaya":      {"N": 49,  "P": 59,  "K": 50,  "note": "Fast-growing, needs warm weather and good drainage."},
    "coconut":     {"N": 21,  "P": 16,  "K": 30,  "note": "Thrives in coastal tropical regions with high humidity."},
    "cotton":      {"N": 118, "P": 46,  "K": 20,  "note": "Needs high temperature and low humidity during boll formation."},
    "jute":        {"N": 78,  "P": 46,  "K": 40,  "note": "Thrives in warm humid climate, needs alluvial soil."},
    "coffee":      {"N": 101, "P": 28,  "K": 29,  "note": "Grows best in hilly areas with moderate rainfall."},
}

# ─── CSS ──────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
  .stApp, [data-testid="stAppViewContainer"] { background-color: #0a2006; }
  [data-testid="stHeader"] { background-color: #0a2006; }
  #MainMenu, footer { visibility: hidden; }
  .block-container { padding-top: 0 !important; max-width: 760px; }

  p, label, span, div, h1, h2, h3 { color: #e8f5e0; }

  .section-label {
    font-size: 11px; font-weight: 700;
    color: rgba(153,238,68,0.75) !important;
    text-transform: uppercase; letter-spacing: 0.1em; margin-bottom: 4px;
  }

  .stTextInput input, .stNumberInput input {
    background: rgba(255,255,255,0.07) !important;
    border: 0.5px solid rgba(255,255,255,0.15) !important;
    border-radius: 8px !important;
    color: #fff !important;
    font-weight: 600 !important;
  }
  .stTextInput label, .stNumberInput label, .stSlider label {
    color: rgba(255,255,255,0.45) !important;
    font-size: 11px !important;
    font-weight: 700 !important;
    text-transform: uppercase !important;
    letter-spacing: 0.07em !important;
  }

  div[data-testid="stButton"] button[kind="primary"] {
    background: linear-gradient(135deg, #2a7010, #5ab820) !important;
    border: none !important;
    border-radius: 12px !important;
    color: #fff !important;
    font-size: 16px !important;
    font-weight: 800 !important;
    box-shadow: 0 4px 20px rgba(80,180,20,0.3) !important;
  }

  hr { border-color: rgba(255,255,255,0.07) !important; margin: 16px 0 !important; }

  .result-box {
    background: linear-gradient(135deg,rgba(80,180,40,0.15),rgba(40,120,20,0.2));
    border: 1px solid rgba(100,200,60,0.4); border-radius: 16px;
    padding: 28px; text-align: center; margin: 20px 0 16px;
  }
  .why-card {
    padding: 10px 14px; margin-bottom: 7px;
    background: rgba(255,255,255,0.04); border-radius: 9px;
    font-size: 14px; color: #b0d890 !important; line-height: 1.5;
    border-left: 3px solid rgba(100,200,60,0.4);
  }
  .stat-row { display: flex; gap: 8px; margin: 4px 0 16px; }
  .stat-card {
    flex: 1; background: rgba(255,255,255,0.04);
    border: 0.5px solid rgba(255,255,255,0.08);
    border-radius: 10px; padding: 10px; text-align: center;
  }
  .stat-val { font-size: 18px; font-weight: 900; color: #99ee44 !important; }
  .stat-lbl { font-size: 9px; color: rgba(255,255,255,0.3) !important;
    text-transform: uppercase; letter-spacing: 0.06em; margin-top: 2px; }
</style>
""", unsafe_allow_html=True)



# ─── Hero Header ──────────────────────────────────────────────────────────────
st.markdown("""
<div style="text-align:center;padding:52px 10px 36px;position:relative;
  background:radial-gradient(ellipse 70% 60% at 50% 0%, rgba(80,180,40,0.18) 0%, transparent 70%);">
  <h1 style="font-size:42px;font-weight:900;color:#fff;margin:0 0 6px;
    letter-spacing:-0.03em;line-height:1.1;">
    🌾 Crop Advisor
  </h1>
  <p style="font-size:16px;font-weight:600;color:#99ee44;margin:0 0 16px;letter-spacing:0.02em;">
    Grow the right crop. Every season.
  </p>
  <p style="font-size:15px;color:rgba(255,255,255,0.4);margin:0 0 24px;line-height:1.7;">
    ML-powered recommendations based on your<br/>soil nutrients and weather conditions.
  </p>
  <div style="display:flex;gap:8px;justify-content:center;flex-wrap:wrap;">
    <span style="background:rgba(153,238,68,0.1);border:0.5px solid rgba(153,238,68,0.25);
      border-radius:20px;padding:6px 16px;font-size:12px;color:#88cc44;">🧪 Soil Analysis</span>
    <span style="background:rgba(153,238,68,0.1);border:0.5px solid rgba(153,238,68,0.25);
      border-radius:20px;padding:6px 16px;font-size:12px;color:#88cc44;">🤖 ML Prediction</span>
    <span style="background:rgba(153,238,68,0.1);border:0.5px solid rgba(153,238,68,0.25);
      border-radius:20px;padding:6px 16px;font-size:12px;color:#88cc44;">📊 Why this crop</span>
  </div>
</div>
""", unsafe_allow_html=True)

st.markdown("<hr/>", unsafe_allow_html=True)

# ─── Weather Inputs ───────────────────────────────────────────────────────────
st.markdown('<p class="section-label">🌦 Weather Conditions</p>', unsafe_allow_html=True)
col1, col2 = st.columns(2)
with col1:
    temperature = st.number_input("Temperature (°C)", 0.0, 50.0, 25.0, 0.1)
with col2:
    humidity = st.number_input("Humidity (%)", 0.0, 100.0, 70.0, 0.1)

st.markdown("<hr/>", unsafe_allow_html=True)

# ─── Soil Inputs ──────────────────────────────────────────────────────────────
st.markdown('<p class="section-label">🧪 Soil Parameters</p>', unsafe_allow_html=True)

col3, col4, col5 = st.columns(3)
with col3:
    N = st.number_input("Nitrogen (N)", 0, 200, 60)
with col4:
    P = st.number_input("Phosphorus (P)", 0, 200, 50)
with col5:
    K = st.number_input("Potassium (K)", 0, 200, 40)

col6, col7 = st.columns(2)
with col6:
    ph = st.slider("Soil pH", 0.0, 14.0, 6.5, 0.1)
with col7:
    rainfall = st.number_input("Rainfall (mm)", 0.0, 500.0, 100.0, 1.0)

# ─── Stats ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="stat-row">
  <div class="stat-card"><div class="stat-val">22</div><div class="stat-lbl">Crop types</div></div>
  <div class="stat-card"><div class="stat-val">99%</div><div class="stat-lbl">Accuracy</div></div>
  <div class="stat-card"><div class="stat-val">2200+</div><div class="stat-lbl">Data samples</div></div>
</div>
""", unsafe_allow_html=True)

# ─── Predict ─────────────────────────────────────────────────────────────────
if st.button("🌱 Get My Crop Recommendation", type="primary", use_container_width=True):
    inp = pd.DataFrame(
        [[N, P, K, temperature, humidity, ph, rainfall]],
        columns=["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]
    )
    prediction = model.predict(inp)[0]

    # Result
    st.markdown(f"""
    <div class="result-box">
      <p style="color:#7acc50;font-size:12px;letter-spacing:0.15em;
        margin:0 0 8px;text-transform:uppercase;">Recommended Crop</p>
      <h2 style="font-size:44px;color:#c8f090;margin:0;
        font-weight:900;letter-spacing:0.05em;">
        🌾 {prediction.upper()}
      </h2>
    </div>
    """, unsafe_allow_html=True)

    # Why this crop
    st.markdown('<p class="section-label">📊 Why this crop?</p>', unsafe_allow_html=True)
    ins = CROP_INSIGHTS.get(prediction.lower(), {})
    reasons = []
    if abs(N - ins.get("N", 50)) <= 25:
        reasons.append(f"✅ Nitrogen (N={N}) suits {prediction.title()} — ideal ~{ins.get('N', 50)}")
    if abs(P - ins.get("P", 50)) <= 25:
        reasons.append(f"✅ Phosphorus (P={P}) matches {prediction.title()} — ideal ~{ins.get('P', 50)}")
    if abs(K - ins.get("K", 50)) <= 25:
        reasons.append(f"✅ Potassium (K={K}) is right for {prediction.title()} — ideal ~{ins.get('K', 50)}")
    if 5.5 <= ph <= 7.5:
        reasons.append(f"✅ Soil pH ({ph}) is in a healthy neutral range")
    if temperature >= 20:
        reasons.append(f"✅ Temperature ({temperature}°C) supports growth of {prediction.title()}")
    if humidity >= 50:
        reasons.append(f"✅ Humidity ({humidity}%) is adequate for {prediction.title()}")
    if ins.get("note"):
        reasons.append(f"💡 About {prediction.title()}: {ins['note']}")

    for r in reasons:
        st.markdown(f'<div class="why-card">{r}</div>', unsafe_allow_html=True)

# ─── Footer ───────────────────────────────────────────────────────────────────
st.markdown("""
<hr/>
<p style="text-align:center;color:rgba(255,255,255,0.2);font-size:11px;
  margin-top:8px;font-style:italic;">
  Built with Python · Scikit-learn · Streamlit · AWS EC2 &nbsp;|&nbsp; Data: Kaggle
</p>
""", unsafe_allow_html=True)
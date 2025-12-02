import streamlit as st

# ================== PAGE CONFIG ==================
st.set_page_config(
    page_title="Sales Growth Dashboard",
    page_icon="📊",
    layout="wide"
)

# ================== STYLE (RESPONSIVE + GEN-Z + MILLENIAL + BOOMERS) ==================
st.markdown("""
    <style>

    /* Background */
    .main {
        background-color: #f8f9fa;
    }

    /* Responsive Title */
    h1 {
        font-family: 'Segoe UI', sans-serif;
        font-size: clamp(22px, 3vw, 36px);
    }

    h2, h3 {
        font-family: 'Segoe UI', sans-serif;
        font-size: clamp(16px, 2vw, 22px);
    }

    p {
        font-size: clamp(14px, 2vw, 16px);
    }

    /* Result Cards */
    .result-box {
        padding: 18px;
        border-radius: 16px;
        background: white;
        box-shadow: 0 6px 14px rgba(0,0,0,0.05);
        text-align: center;
        margin-bottom: 16px;
        transition: 0.2s ease;
    }

    .result-box:hover {
        transform: scale(1.02);
    }

    .big-font {
        font-size: clamp(14px, 2vw, 18px);
        font-weight: 600;
        color: #666;
    }

    /* Responsive Container */
    .block-container {
        padding: 1.5rem 1rem;
    }

    </style>
""", unsafe_allow_html=True)


# ================== FUNCTION ==================
def rupiah(angka):
    return f"Rp {angka:,.0f}".replace(",", ".")


# ================== HEADER ==================
st.title("📊 Growth & Contribution Dashboard")
st.write("Masukkan data penjualan untuk melihat **pertumbuhan** & **kontribusi** secara otomatis")

st.divider()


# ================== INPUT SECTION ==================
st.subheader("📥 Input Data")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("### 🛍️ Sales")
    TY = st.number_input("Sales This Year (TY)", min_value=0.0, step=10000.0)
    LY = st.number_input("Sales Last Year (LY)", min_value=0.0, step=10000.0)
    LW = st.number_input("Sales Last Week (LW)", min_value=0.0, step=10000.0)

with col2:
    st.markdown("### 🧾 SNT")
    SNT_TY = st.number_input("SNT TY", min_value=0.0, step=10000.0)
    SNT_LW = st.number_input("SNT LW", min_value=0.0, step=10000.0)

with col3:
    st.markdown("### 🏢 B2B")
    B2B_TY = st.number_input("B2B TY", min_value=0.0, step=10000.0)
    B2B_LW = st.number_input("B2B LW", min_value=0.0, step=10000.0)


st.divider()
st.subheader("🚀 Result")


# ================== PERHITUNGAN ==================
# Growth LY
growth_ly = ((TY - LY) / LY) * 100 if LY != 0 else None

# Growth LW
growth_lw = ((TY - LW) / LW) * 100 if LW != 0 else None

# Growth SNT
growth_snt = ((SNT_TY - SNT_LW) / SNT_LW) * 100 if SNT_LW != 0 else None

# Growth B2B
growth_b2b = ((B2B_TY - B2B_LW) / B2B_LW) * 100 if B2B_LW != 0 else None

# Contribution
contrib_snt = (SNT_TY / TY) * 100 if TY != 0 else None
contrib_b2b = (B2B_TY / TY) * 100 if TY != 0 else None


# ================== RESPONSIVE RESULT GRID ==================
row1 = st.columns([1,1])
row2 = st.columns([1,1])
row3 = st.columns([1,1])

with row1[0]:
    st.markdown(f"""
    <div class="result-box">
    <p class="big-font">Growth vs LY</p>
    <h2>{growth_ly:.2f}%</h2>
    </div>
    """ if growth_ly is not None else "<div class='result-box'>Growth LY<br>❌</div>", unsafe_allow_html=True)

with row1[1]:
    st.markdown(f"""
    <div class="result-box">
    <p class="big-font">Growth vs LW</p>
    <h2>{growth_lw:.2f}%</h2>
    </div>
    """ if growth_lw is not None else "<div class='result-box'>Growth LW<br>❌</div>", unsafe_allow_html=True)

with row2[0]:
    st.markdown(f"""
    <div class="result-box">
    <p class="big-font">Growth SNT</p>
    <h2>{growth_snt:.2f}%</h2>
    </div>
    """ if growth_snt is not None else "<div class='result-box'>Growth SNT<br>❌</div>", unsafe_allow_html=True)

with row2[1]:
    st.markdown(f"""
    <div class="result-box">
    <p class="big-font">Growth B2B</p>
    <h2>{growth_b2b:.2f}%</h2>
    </div>
    """ if growth_b2b is not None else "<div class='result-box'>Growth B2B<br>❌</div>", unsafe_allow_html=True)

with row3[0]:
    st.markdown(f"""
    <div class="result-box">
    <p class="big-font">Contribution SNT</p>
    <h2>{contrib_snt:.2f}%</h2>
    </div>
    """ if contrib_snt is not None else "<div class='result-box'>Contribution SNT<br>❌</div>", unsafe_allow_html=True)

with row3[1]:
    st.markdown(f"""
    <div class="result-box">
    <p class="big-font">Contribution B2B</p>
    <h2>{contrib_b2b:.2f}%</h2>
    </div>
    """ if contrib_b2b is not None else "<div class='result-box'>Contribution B2B<br>❌</div>", unsafe_allow_html=True)


st.divider()
st.caption("✅ Responsive for Mobile • Tablet • Laptop • Desktop")

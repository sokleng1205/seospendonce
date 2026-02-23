import streamlit as st

# --- 1. SEO & PAGE CONFIGURATION ---
# These keywords help Google rank your site in the USA/EU
st.set_page_config(
    page_title="Bling Self-Defense | Stylish Pepper Spray for Women",
    page_icon="✨",
    layout="wide"
)

# --- 2. CUSTOM STYLING (Modern UI) ---
st.markdown("""
    <style>
    .main { background-color: #fafafa; }
    .stButton>button { 
        width: 100%; 
        border-radius: 8px; 
        background-color: #000000; 
        color: white; 
        font-weight: bold;
        height: 3em;
    }
    .stButton>button:hover { background-color: #444444; border: none; }
    </style>
    """, unsafe_allow_input=True)

# --- 3. HERO SECTION ---
st.title("✨ Stay Safe, Stay Stylish")
st.markdown("#### The #1 Best-Selling Bling Pepper Spray for Modern Women in the USA & Europe.")
st.write("Our luxury self-defense keychains combine maximum protection with a premium diamond finish.")
st.divider()

# --- 4. PRODUCT GRID ---
# Using your provided Wed2C link
shop_url = "https://spendonce.wed2c.com/goodsDetails?jobsProductId=1621318383247261696&recommendProductId=2602211602460355700&hyId=kibt-fe-cj"

col1, col2, col3 = st.columns(3)

with col1:
    st.image("https://p16-oec-va.ibyteimg.com/tos-va-i-b39130-us/866d548348634f598424217117865910~tplv-b39130-resize:800:800.image", use_container_width=True)
    st.subheader("Rainbow Sparkle")
    st.write("⭐⭐⭐⭐⭐ (120+ Reviews)")
    st.link_button("SHOP NOW - 50% OFF", url=shop_url)

with col2:
    st.image("https://p16-oec-va.ibyteimg.com/tos-va-i-b39130-us/5e17448554904838a183578765439487~tplv-b39130-resize:800:800.image", use_container_width=True)
    st.subheader("Rose Pink Crystal")
    st.write("🔥 *Limited Stock Available*")
    st.link_button("SHOP NOW - 50% OFF", url=shop_url)

with col3:
    st.image("https://p16-oec-va.ibyteimg.com/tos-va-i-b39130-us/1188285525284617a868581655848529~tplv-b39130-resize:800:800.image", use_container_width=True)
    st.subheader("Ocean Blue Diamond")
    st.write("✈️ *Fast Shipping to USA/EU*")
    st.link_button("SHOP NOW - 50% OFF", url=shop_url)

# --- 5. TRUST & FEATURES (SEO Keywords) ---
st.divider()
f1, f2, f3 = st.columns(3)
with f1:
    st.markdown("### 🔒 Reliable")
    st.write("Police-strength formula with 10ft spray range.")
with f2:
    st.markdown("### 💎 Discrete")
    st.write("Looks like a luxury keychain. Fits in any purse.")
with f3:
    st.markdown("### 🌍 Global Shipping")
    st.write("Fast delivery across North America and Europe.")

# --- 6. CUSTOMER INQUIRY FORM ---
st.write("---")
st.header("📩 Wholesale & Bulk Inquiries")
with st.form("contact_form"):
    email = st.text_input("Your Email Address")
    subject = st.selectbox("I am interested in:", ["Single Purchase", "Bulk/Wholesale", "Shipping Question"])
    msg = st.text_area("How can we help you?")
    
    if st.form_submit_button("Send Inquiry"):
        if email:
            st.success("Thank you! Our team will contact you within 24 hours.")
        else:
            st.error("Please provide a valid email.")
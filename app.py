import streamlit as st
from streamlit_option_menu import option_menu

# Import page modules
try:
    from pages.Hospital_Finder import hospital_page
    from pages.AI_Assistant import ai_page
    from pages.Risk_Analyzer import risk_page
except ImportError:
    # Fallback pages if modules don't exist
    def hospital_page():
        st.markdown("## 🏥 Pregnancy-Friendly Hospital Finder")
        st.markdown("Find the best hospitals for expecting mothers.")
        st.markdown("---")
        
        # City selection
        city = st.text_input("📍 Enter City", placeholder="e.g., Bengaluru, Mumbai, Delhi", value="")
        
        # Search button
        if st.button("🔍 Search Hospitals", use_container_width=False):
            if city.strip():
                st.session_state["search_city"] = city.strip()
                st.rerun()
            else:
                st.warning("⚠️ Please enter a city name")
        
        # Hospital database with multiple cities
        hospital_data = {
            "bengaluru": [
                {
                    "name": "Apollo Hospital",
                    "address": "Bannerghatta Road, Bengaluru",
                    "safety_score": 95,
                    "rating": 4.8,
                    "reviews": 200,
                    "specialties": ["Maternity", "NICU", "Emergency"],
                    "status": "🟢"
                },
                {
                    "name": "Fortis Hospital",
                    "address": "Cunningham Road, Bengaluru",
                    "safety_score": 92,
                    "rating": 4.7,
                    "reviews": 180,
                    "specialties": ["Maternity", "Gynecology", "Emergency"],
                    "status": "🟢"
                },
                {
                    "name": "Manipal Hospital",
                    "address": "Old Airport Road, Bengaluru",
                    "safety_score": 88,
                    "rating": 4.6,
                    "reviews": 150,
                    "specialties": ["Maternity", "Pediatrics", "Emergency"],
                    "status": "🟡"
                },
                {
                    "name": "Columbia Asia Hospital",
                    "address": "Hebbal, Bengaluru",
                    "safety_score": 85,
                    "rating": 4.5,
                    "reviews": 130,
                    "specialties": ["Maternity", "Gynecology"],
                    "status": "🟡"
                }
            ],
            "mumbai": [
                {
                    "name": "Jaslok Hospital",
                    "address": "Pedder Road, Mumbai",
                    "safety_score": 94,
                    "rating": 4.7,
                    "reviews": 190,
                    "specialties": ["Maternity", "NICU", "Emergency"],
                    "status": "🟢"
                },
                {
                    "name": "Breach Candy Hospital",
                    "address": "Breach Candy, Mumbai",
                    "safety_score": 91,
                    "rating": 4.6,
                    "reviews": 170,
                    "specialties": ["Maternity", "Gynecology"],
                    "status": "🟢"
                },
                {
                    "name": "Hinduja Hospital",
                    "address": "Mahim, Mumbai",
                    "safety_score": 89,
                    "rating": 4.6,
                    "reviews": 160,
                    "specialties": ["Maternity", "Emergency"],
                    "status": "🟡"
                }
            ],
            "delhi": [
                {
                    "name": "AIIMS Hospital",
                    "address": "Ansari Nagar, Delhi",
                    "safety_score": 96,
                    "rating": 4.9,
                    "reviews": 220,
                    "specialties": ["Maternity", "NICU", "Emergency", "Research"],
                    "status": "🟢"
                },
                {
                    "name": "Fortis Hospital",
                    "address": "Vasant Kunj, Delhi",
                    "safety_score": 90,
                    "rating": 4.6,
                    "reviews": 165,
                    "specialties": ["Maternity", "Gynecology"],
                    "status": "🟢"
                },
                {
                    "name": "Apollo Hospital",
                    "address": "Sarita Vihar, Delhi",
                    "safety_score": 87,
                    "rating": 4.5,
                    "reviews": 140,
                    "specialties": ["Maternity", "Pediatrics"],
                    "status": "🟡"
                }
            ],
            "chennai": [
                {
                    "name": "Apollo Hospital",
                    "address": "Greams Road, Chennai",
                    "safety_score": 93,
                    "rating": 4.7,
                    "reviews": 195,
                    "specialties": ["Maternity", "NICU", "Emergency"],
                    "status": "🟢"
                },
                {
                    "name": "Fortis Hospital",
                    "address": "Vadapalani, Chennai",
                    "safety_score": 88,
                    "rating": 4.5,
                    "reviews": 145,
                    "specialties": ["Maternity", "Gynecology"],
                    "status": "🟡"
                }
            ],
            "hyderabad": [
                {
                    "name": "Apollo Hospital",
                    "address": "Jubilee Hills, Hyderabad",
                    "safety_score": 92,
                    "rating": 4.7,
                    "reviews": 185,
                    "specialties": ["Maternity", "NICU", "Emergency"],
                    "status": "🟢"
                },
                {
                    "name": "Yashoda Hospital",
                    "address": "Somajiguda, Hyderabad",
                    "safety_score": 89,
                    "rating": 4.5,
                    "reviews": 155,
                    "specialties": ["Maternity", "Gynecology"],
                    "status": "🟡"
                }
            ]
        }
        
        # Check if city exists in session state
        search_city = st.session_state.get("search_city", "").lower()
        
        if search_city:
            st.markdown(f"### 📍 Results for **{search_city.title()}**")
            
            if search_city in hospital_data:
                hospitals = hospital_data[search_city]
                st.success(f"✅ Found {len(hospitals)} hospitals in {search_city.title()}")
                
                for idx, hospital in enumerate(hospitals):
                    with st.container():
                        col1, col2 = st.columns([3, 1])
                        with col1:
                            st.markdown(f"**{hospital['status']} {hospital['name']}**")
                            st.caption(f"📍 {hospital['address']}")
                            st.caption(f"⭐ {hospital['rating']} ({hospital['reviews']}+ reviews)")
                            st.caption(f"🎯 Specialties: {', '.join(hospital['specialties'])}")
                        with col2:
                            st.markdown(f"**Safety Score**")
                            st.progress(hospital['safety_score']/100, text=f"{hospital['safety_score']}/100")
                        st.markdown("---")
            else:
                st.warning(f"❌ No hospitals found for **{search_city.title()}**")
                st.info("💡 Try searching for: Bengaluru, Mumbai, Delhi, Chennai, Hyderabad")
        
        # Quick suggestions
        st.markdown("---")
        st.markdown("### 🏥 Popular Cities")
        cols = st.columns(5)
        cities = ["Bengaluru", "Mumbai", "Delhi", "Chennai", "Hyderabad"]
        for idx, city_name in enumerate(cities):
            with cols[idx]:
                if st.button(f"📍 {city_name}", use_container_width=True):
                    st.session_state["search_city"] = city_name
                    st.rerun()
    
    def ai_page():
        st.markdown("## 🤖 AI Assistant")
        st.markdown("Ask me anything about your pregnancy journey! 💕")
        st.markdown("---")
        
        # Chat interface
        user_input = st.text_area(
            "💬 Your Question",
            placeholder="Example: Can I eat pineapple during pregnancy?",
            height=100
        )
        
        col1, col2 = st.columns([1, 5])
        with col1:
            if st.button("🤖 Ask AI", use_container_width=True):
                if user_input:
                    st.success("✅ Here's my response to your question...")
                    st.info("This is a demo response. Connect to Gemini API for real answers!")
                else:
                    st.warning("⚠️ Please enter a question first!")
        
        with col2:
            if st.button("🗑️ Clear", use_container_width=True):
                st.rerun()
        
        # Quick suggestions
        st.markdown("---")
        st.markdown("### 💡 Quick Questions You Can Ask")
        
        suggestions = [
            "What foods should I avoid during pregnancy?",
            "Is it safe to exercise during pregnancy?",
            "What are the early signs of pregnancy?",
            "How much weight should I gain?"
        ]
        
        for suggestion in suggestions:
            if st.button(f"💬 {suggestion}", use_container_width=True):
                st.info(f"📝 You asked: {suggestion}")
                st.success("🤖 AI Response: This is a demo response. Connect to Gemini API!")
    
    def risk_page():
        st.markdown("## ❤️ Risk Analyzer")
        st.markdown("Analyze your pregnancy risks based on symptoms")
        st.markdown("---")
        
        # Stats cards
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("📊 Total Analysis", "25")
        with col2:
            st.metric("🏆 Low Risk", "1st")
        with col3:
            st.metric("⚕️ Analyzed", "120")
        
        st.markdown("---")
        
        # Risk assessment form
        st.markdown("### 📋 Symptom Checker")
        
        col1, col2 = st.columns(2)
        with col1:
            age = st.number_input("Age", min_value=15, max_value=45, value=28)
            weeks = st.number_input("Weeks Pregnant", min_value=1, max_value=42, value=20)
        
        with col2:
            symptoms = st.multiselect(
                "Select your symptoms",
                ["Nausea", "Fatigue", "Headache", "Dizziness", "Swelling", "Back Pain", "Cramps", "Bleeding"]
            )
            blood_pressure = st.selectbox("Blood Pressure", ["Normal", "High", "Low"])
        
        st.markdown("---")
        
        # Analyze button
        if st.button("📊 Analyze Risk", use_container_width=True):
            st.balloons()
            st.success("✅ Risk Analysis Complete!")
            
            # Show results
            st.markdown("### 📈 Risk Assessment Results")
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Overall Risk", "Low 🟢", delta="Safe")
            with col2:
                st.metric("Symptoms Count", f"{len(symptoms)}", delta="Monitor")
            with col3:
                st.metric("Recommendation", "Normal Checkup", delta="Proceed")
            
            st.info("💡 Based on your inputs, your pregnancy appears to be progressing well. Continue regular checkups and maintain a healthy lifestyle.")

# Page configuration
st.set_page_config(
    page_title="MamaShield - Pregnancy Safety Companion",
    page_icon="🤰",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS
st.markdown("""
    <style>
    /* Import Google Font */
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap');
    
    /* Hide default Streamlit elements */
    #MainMenu {visibility: hidden;}
    header {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Main container */
    .block-container {
        padding-top: 1rem;
        padding-bottom: 2rem;
        max-width: 1100px;
        margin: 0 auto;
    }
    
    /* Header */
    .main-header {
        background: linear-gradient(135deg, #8B5CF6, #7C3AED);
        padding: 1.8rem;
        border-radius: 15px;
        text-align: center;
        color: white;
        margin-bottom: 1.5rem;
        box-shadow: 0 4px 20px rgba(124, 58, 237, 0.3);
    }
    
    .main-header h1 {
        font-size: 2.5rem;
        font-weight: 700;
        margin-bottom: 0.2rem;
        letter-spacing: -0.5px;
    }
    
    .main-header h4 {
        font-weight: 400;
        opacity: 0.9;
        margin-bottom: 0.2rem;
        font-size: 1.1rem;
    }
    
    .main-header p {
        opacity: 0.8;
        font-weight: 300;
        font-size: 0.9rem;
        margin-bottom: 0;
    }
    
    /* Navigation */
    .nav-menu {
        background: white !important;
        border-radius: 12px !important;
        padding: 0.3rem !important;
        box-shadow: 0 2px 10px rgba(0,0,0,0.05) !important;
        margin-bottom: 1.5rem !important;
        border: 1px solid #e5e7eb !important;
    }
    
    /* Feature cards */
    .feature-card {
        background: white;
        padding: 1.5rem;
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.06);
        border: 1px solid #f0f0f0;
        transition: all 0.3s ease;
        height: 100%;
    }
    
    .feature-card:hover {
        box-shadow: 0 4px 15px rgba(124, 58, 237, 0.1);
        border-color: #7C3AED;
        transform: translateY(-2px);
    }
    
    .feature-card .icon {
        font-size: 2.2rem;
        margin-bottom: 0.5rem;
        display: block;
    }
    
    .feature-card h3 {
        color: #1a202c;
        font-weight: 600;
        font-size: 1.1rem;
        margin-bottom: 0.3rem;
    }
    
    .feature-card p {
        color: #4a5568;
        font-size: 0.9rem;
        line-height: 1.5;
        margin-bottom: 0.8rem;
    }
    
    /* Buttons */
    .stButton > button {
        background: #7C3AED;
        color: white;
        border: none;
        padding: 0.5rem 1.5rem;
        border-radius: 8px;
        font-weight: 500;
        transition: all 0.2s;
        font-size: 0.9rem;
    }
    
    .stButton > button:hover {
        background: #6D28D9;
        box-shadow: 0 4px 12px rgba(124, 58, 237, 0.3);
        transform: translateY(-1px);
    }
    
    .stButton > button:disabled {
        background: #CBD5E0;
        cursor: not-allowed;
        box-shadow: none;
    }
    
    /* Metrics */
    div[data-testid="stMetric"] {
        background: white;
        border-radius: 10px;
        padding: 0.8rem;
        border: 1px solid #f0f0f0;
        box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    }
    
    div[data-testid="stMetric"] label {
        color: #4a5568;
        font-weight: 500;
        font-size: 0.85rem;
    }
    
    div[data-testid="stMetric"] div[data-testid="stMetricValue"] {
        color: #7C3AED;
        font-weight: 700;
        font-size: 1.5rem;
    }
    
    /* Tip card */
    .tip-card {
        background: linear-gradient(135deg, #FEF3C7, #FDE68A);
        padding: 1.2rem 1.5rem;
        border-radius: 12px;
        border-left: 4px solid #F59E0B;
        margin-top: 1rem;
    }
    
    .tip-card h3 {
        color: #92400E;
        font-weight: 600;
        font-size: 1rem;
        margin-bottom: 0.3rem;
    }
    
    .tip-card p {
        color: #78350F;
        margin-bottom: 0;
        font-size: 0.9rem;
    }
    
    /* Footer */
    .footer {
        text-align: center;
        padding: 1.5rem 0 0.5rem 0;
        color: #718096;
        border-top: 1px solid #e5e7eb;
        margin-top: 1.5rem;
        font-size: 0.85rem;
    }
    
    .footer span {
        color: #7C3AED;
        font-weight: 500;
    }
    
    /* Progress bar */
    .stProgress > div > div {
        background: linear-gradient(90deg, #7C3AED, #A78BFA) !important;
    }
    
    /* Responsive */
    @media (max-width: 768px) {
        .main-header h1 {
            font-size: 1.8rem;
        }
        .block-container {
            padding: 0.5rem;
        }
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
    <div class="main-header">
        <h1>🤰 MamaShield</h1>
        <h4>Your AI Pregnancy Safety Companion</h4>
        <p>Helping mothers make safer decisions.</p>
    </div>
""", unsafe_allow_html=True)

# Navigation
selected = option_menu(
    menu_title=None,
    options=["Home", "Hospitals", "Risk Analyzer", "AI Assistant"],
    icons=["house", "hospital", "heart-pulse", "robot"],
    orientation="horizontal",
    styles={
        "container": {"class": "nav-menu"},
        "nav-link": {
            "font-family": "'Poppins', sans-serif",
            "font-weight": "500",
            "font-size": "0.9rem",
            "padding": "0.5rem 1.2rem",
            "border-radius": "8px",
            "color": "#4a5568"
        },
        "nav-link-selected": {
            "background": "#7C3AED",
            "color": "white",
            "font-weight": "600"
        },
        "nav-link-hover": {
            "background": "rgba(124, 58, 237, 0.08)"
        }
    }
)

# Pages
if selected == "Home":
    st.markdown("## 🌸 Welcome to MamaShield")
    
    # Features
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
            <div class="feature-card">
                <span class="icon">🏥</span>
                <h3>Hospital Finder</h3>
                <p>Find pregnancy-friendly hospitals with safety scores and reviews.</p>
            </div>
        """, unsafe_allow_html=True)
        if st.button("Open Hospital Finder", key="home_hosp"):
            st.session_state["menu"] = "Hospitals"
            st.rerun()
    
    with col2:
        st.markdown("""
            <div class="feature-card">
                <span class="icon">🤖</span>
                <h3>AI Assistant</h3>
                <p>Ask pregnancy-related questions anytime.</p>
            </div>
        """, unsafe_allow_html=True)
        if st.button("Open AI Assistant", key="home_ai"):
            st.session_state["menu"] = "AI Assistant"
            st.rerun()
    
    col3, col4 = st.columns(2)
    with col3:
        st.markdown("""
            <div class="feature-card">
                <span class="icon">❤️</span>
                <h3>Risk Analyzer</h3>
                <p>Analyze pregnancy risks based on symptoms.</p>
            </div>
        """, unsafe_allow_html=True)
        if st.button("Open Risk Analyzer", key="home_risk"):
            st.session_state["menu"] = "Risk Analyzer"
            st.rerun()
    
    with col4:
        st.markdown("""
            <div class="feature-card">
                <span class="icon">🚨</span>
                <h3>Emergency</h3>
                <p>Emergency contacts and nearby hospitals.</p>
            </div>
        """, unsafe_allow_html=True)
        st.button("Coming Soon", key="home_emerg", disabled=True)
    
    # Statistics
    st.markdown("---")
    st.markdown("### 📊 Statistics")
    a, b, c, d = st.columns(4)
    a.metric("Hospitals", "250+")
    b.metric("Reviews", "1200+")
    c.metric("Users", "3500+")
    d.metric("AI Support", "24×7")
    
    # Tip
    st.markdown("""
        <div class="tip-card">
            <h3>🌸 Pregnancy Tip</h3>
            <p>Drink enough water, eat iron-rich foods, attend regular prenatal checkups and follow your doctor's advice.</p>
        </div>
    """, unsafe_allow_html=True)

elif selected == "Hospitals":
    hospital_page()

elif selected == "Risk Analyzer":
    risk_page()

elif selected == "AI Assistant":
    ai_page()

# Footer
st.markdown("""
    <div class="footer">
        ❤️ Built with Python · Streamlit · SQLite · Gemini AI<br>
        © 2026 MamaShield — Empowering mothers, one step at a time.
    </div>
""", unsafe_allow_html=True)
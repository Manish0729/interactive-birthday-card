import streamlit as st
from datetime import datetime, timedelta

# Page configuration
st.set_page_config(
    page_title="Interactive Birthday Card - Learning Project",
    page_icon="🎂",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Add a learning disclaimer
st.markdown("""
<div style="text-align: center; padding: 10px; background: rgba(255, 255, 255, 0.1); border-radius: 10px; margin-bottom: 20px;">
    <p style="color: #666; font-size: 0.9rem; margin: 0;">
        📚 <strong>Learning Project:</strong> This is a demo interactive birthday card built with Streamlit for educational purposes. 
        Features include animations, interactive elements, and responsive design.
    </p>
</div>
""", unsafe_allow_html=True)

# Initialize session state
if 'sections_unlocked' not in st.session_state:
    st.session_state.sections_unlocked = []
if 'unlock_code_entered' not in st.session_state:
    st.session_state.unlock_code_entered = False
if 'gift_opened' not in st.session_state:
    st.session_state.gift_opened = False
if 'birth_time_unlocked' not in st.session_state:
    st.session_state.birth_time_unlocked = False
if 'constellation_unlocked' not in st.session_state:
    st.session_state.constellation_unlocked = False



# Custom CSS
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Dancing+Script:wght@400;600;700&family=Poppins:wght@300;400;500;600;700&display=swap');
    
    .main {
        background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 25%, #dee2e6 50%, #ced4da 75%, #adb5bd 100%);
        min-height: 100vh;
    }
    
    .stApp {
        background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 25%, #dee2e6 50%, #ced4da 75%, #adb5bd 100%);
    }
    
    .birthday-title {
        font-family: 'Dancing Script', cursive;
        font-size: 5rem;
        font-weight: 700;
        text-align: center;
        background: linear-gradient(45deg, #e74c3c, #f39c12, #8e44ad, #e91e63);
        background-size: 400% 400%;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        animation: gradientShift 3s ease-in-out infinite, glow 2s ease-in-out infinite alternate;
        margin: 2rem 0;
        text-shadow: 0 0 30px rgba(255, 255, 255, 0.5);
    }
    
    /* Mobile Responsive Design */
    @media (max-width: 768px) {
        .birthday-title {
            font-size: 3.5rem;
            margin: 1rem 0;
        }
        
        .container {
            padding: 0 1rem;
        }
        
        .stButton > button {
            font-size: 1.5rem !important;
            padding: 0.5rem !important;
            min-height: 60px !important;
        }
        
        .section-content {
            padding: 1rem !important;
        }
        
        .section-content h3 {
            font-size: 1.5rem !important;
        }
        
        .section-content p {
            font-size: 1rem !important;
        }
        
        .stExpander > div > div {
            padding: 0.5rem !important;
        }
        
        .stMarkdown h2 {
            font-size: 2rem !important;
        }
        
        .stMarkdown h3 {
            font-size: 1.3rem !important;
        }
    }
    
    @media (max-width: 480px) {
        .birthday-title {
            font-size: 2.8rem;
        }
        
        .stButton > button {
            font-size: 1.2rem !important;
            padding: 0.3rem !important;
            min-height: 50px !important;
        }
        
        .section-content h3 {
            font-size: 1.3rem !important;
        }
        
        .section-content p {
            font-size: 0.9rem !important;
        }
    }
    
    @keyframes gradientShift {
        0%, 100% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
    }
    
    @keyframes glow {
        0%, 100% { text-shadow: 0 0 30px rgba(255, 255, 255, 0.5); }
        50% { text-shadow: 0 0 40px rgba(255, 255, 255, 0.8); }
    }
    
    .section-content {
        background: rgba(255, 255, 255, 0.95);
        padding: 2rem;
        border-radius: 15px;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
        margin: 1rem 0;
        border: 2px solid #e74c3c;
    }
    
    .stMarkdown, h1, h2, h3, p {
        color: #2c3e50 !important;
        font-weight: 500;
    }
    
    .stMarkdown h1, .stMarkdown h2, .stMarkdown h3 {
        color: #495057 !important;
        font-weight: 600;
    }
    
    .stMarkdown p {
        color: #212529 !important;
        font-weight: 400;
    }
    
    .stButton > button {
        cursor: pointer !important;
    }
    
    .stDownloadButton > button {
        cursor: pointer !important;
    }
    
    /* Animated Clock Styles */
    .clock-container {
        position: fixed;
        top: 50%;
        left: 50%;
        transform: translate(-50%, -50%);
        z-index: 10000;
        pointer-events: none;
    }
    
    .clock {
        width: 200px;
        height: 200px;
        border: 8px solid #e74c3c;
        border-radius: 50%;
        background: linear-gradient(135deg, #fff, #f8f9fa);
        box-shadow: 0 0 30px rgba(231, 76, 60, 0.3);
        position: relative;
        animation: clockAppear 2s ease-in-out forwards;
    }
    
    .clock-face {
        width: 100%;
        height: 100%;
        position: relative;
    }
    
    .clock-center {
        width: 12px;
        height: 12px;
        background: #e74c3c;
        border-radius: 50%;
        position: absolute;
        top: 50%;
        left: 50%;
        transform: translate(-50%, -50%);
        z-index: 3;
    }
    
    .hour-hand {
        width: 4px;
        height: 60px;
        background: #e74c3c;
        position: absolute;
        top: 50%;
        left: 50%;
        transform-origin: bottom center;
        transform: translate(-50%, -100%) rotate(0deg);
        border-radius: 2px;
        z-index: 2;
        animation: hourHandSpin 3s ease-in-out forwards;
    }
    
    .minute-hand {
        width: 3px;
        height: 80px;
        background: #e74c3c;
        position: absolute;
        top: 50%;
        left: 50%;
        transform-origin: bottom center;
        transform: translate(-50%, -100%) rotate(0deg);
        border-radius: 2px;
        z-index: 2;
        animation: minuteHandSpin 3s ease-in-out forwards;
    }
    
    .clock-numbers {
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
    }
    
    .clock-number {
        position: absolute;
        font-family: 'Poppins', sans-serif;
        font-weight: 600;
        color: #2c3e50;
        font-size: 18px;
    }
    
    .clock-number:nth-child(1) { top: 8px; left: 50%; transform: translateX(-50%); } /* 12 */
    .clock-number:nth-child(2) { top: 50%; right: 8px; transform: translateY(-50%); } /* 3 */
    .clock-number:nth-child(3) { bottom: 8px; left: 50%; transform: translateX(-50%); } /* 6 */
    .clock-number:nth-child(4) { top: 50%; left: 8px; transform: translateY(-50%); } /* 9 */
    
    @keyframes clockAppear {
        0% { opacity: 0; transform: translate(-50%, -50%) scale(0.5); }
        50% { opacity: 1; transform: translate(-50%, -50%) scale(1.1); }
        100% { opacity: 1; transform: translate(-50%, -50%) scale(1); }
    }
    
    @keyframes hourHandSpin {
        0% { transform: translate(-50%, -100%) rotate(0deg); }
        100% { transform: translate(-50%, -100%) rotate(300deg); }
    }
    
    @keyframes minuteHandSpin {
        0% { transform: translate(-50%, -100%) rotate(0deg); }
        100% { transform: translate(-50%, -100%) rotate(258deg); }
    }
    
    .clock-fade-out {
        animation: clockFadeOut 1s ease-in-out forwards 3s;
    }
    
    @keyframes clockFadeOut {
        0% { opacity: 1; transform: translate(-50%, -50%) scale(1); }
        100% { opacity: 0; transform: translate(-50%, -50%) scale(0.8); }
    }
    
    /* Constellation Styles */
    .constellation-container {
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100vh;
        background: linear-gradient(135deg, #0a0a0a 0%, #1a1a2e 50%, #16213e 100%);
        z-index: 10000;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        opacity: 0;
    }
    
    .constellation-sky {
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background-image: 
            radial-gradient(2px 2px at 20px 30px, #eee, transparent),
            radial-gradient(2px 2px at 40px 70px, rgba(255,255,255,0.8), transparent),
            radial-gradient(1px 1px at 90px 40px, #fff, transparent),
            radial-gradient(1px 1px at 130px 80px, rgba(255,255,255,0.6), transparent),
            radial-gradient(2px 2px at 160px 30px, #fff, transparent);
        background-repeat: repeat;
        background-size: 200px 100px;
        animation: twinkle 4s ease-in-out infinite;
    }
    
    .constellation-text {
        color: #fff;
        font-family: 'Dancing Script', cursive;
        font-size: 2.5rem;
        text-align: center;
        margin-bottom: 3rem;
        opacity: 0;
        animation: textFadeIn 2s ease-in-out 1s forwards;
    }
    
    .constellation-stars {
        position: relative;
        width: 600px;
        height: 400px;
        margin: 2rem 0;
    }
    
    .star {
        position: absolute;
        width: 8px;
        height: 8px;
        background: #fff;
        border-radius: 50%;
        box-shadow: 0 0 10px #fff, 0 0 20px #fff, 0 0 30px #fff;
        opacity: 0;
        animation: starAppear 1s ease-in-out forwards;
    }
    
    .star-label {
        position: absolute;
        color: #fff;
        font-family: 'Poppins', sans-serif;
        font-size: 1rem;
        font-weight: 300;
        opacity: 0;
        animation: labelFadeIn 1s ease-in-out 0.5s forwards;
    }
    
    .constellation-line {
        position: absolute;
        height: 2px;
        background: linear-gradient(90deg, transparent, #fff, transparent);
        opacity: 0;
        animation: lineDraw 2s ease-in-out forwards;
    }
    
    .constellation-heart {
        position: absolute;
        top: 50%;
        left: 50%;
        transform: translate(-50%, -50%);
        width: 200px;
        height: 180px;
        opacity: 0;
        animation: heartReveal 2s ease-in-out 4s forwards;
    }
    
    .constellation-title {
        color: #fff;
        font-family: 'Dancing Script', cursive;
        font-size: 3rem;
        text-align: center;
        margin-top: 2rem;
        opacity: 0;
        animation: titleFadeIn 2s ease-in-out 5s forwards;
    }
    
    @keyframes constellationFadeIn {
        0% { opacity: 0; }
        100% { opacity: 1; }
    }
    
    @keyframes twinkle {
        0%, 100% { opacity: 0.3; }
        50% { opacity: 1; }
    }
    
    @keyframes textFadeIn {
        0% { opacity: 0; transform: translateY(20px); }
        100% { opacity: 1; transform: translateY(0); }
    }
    
    @keyframes starAppear {
        0% { opacity: 0; transform: scale(0); }
        100% { opacity: 1; transform: scale(1); }
    }
    
    @keyframes labelFadeIn {
        0% { opacity: 0; transform: translateY(10px); }
        100% { opacity: 1; transform: translateY(0); }
    }
    
    @keyframes lineDraw {
        0% { width: 0; opacity: 0; }
        100% { width: 100%; opacity: 1; }
    }
    
    @keyframes heartReveal {
        0% { opacity: 0; transform: translate(-50%, -50%) scale(0); }
        100% { opacity: 1; transform: translate(-50%, -50%) scale(1); }
    }
    
    @keyframes titleFadeIn {
        0% { opacity: 0; transform: translateY(20px); }
        100% { opacity: 1; transform: translateY(0); }
    }
    
    @keyframes pulse {
        0%, 100% { opacity: 0.8; }
        50% { opacity: 1; }
    }
</style>
""", unsafe_allow_html=True)

# Floating hearts functionality using st.components.v1.html for better reliability
st.components.v1.html("""
<script>
// Function to create hearts from top (this is the main function that should be called)
function startHeartAnimation() {
    const hearts = ['💕', '❤️', '💖', '💗', '💝'];
    const colors = ['#e74c3c', '#ff69b4', '#ff1493', '#ff6b9d', '#ff8fab'];
    
    for (let i = 0; i < 5; i++) {
        const heart = document.createElement('div');
        heart.innerHTML = hearts[Math.floor(Math.random() * hearts.length)];
        heart.style.position = 'fixed';
        heart.style.left = (Math.random() * window.innerWidth) + 'px';
        heart.style.top = '-50px';
        heart.style.fontSize = (2 + Math.random() * 1.5) + 'rem';
        heart.style.color = colors[Math.floor(Math.random() * colors.length)];
        heart.style.pointerEvents = 'none';
        heart.style.zIndex = '9999';
        heart.style.animation = `floatDown ${3 + Math.random() * 2}s ease-in-out forwards`;
        document.body.appendChild(heart);
        setTimeout(() => heart.remove(), 5000);
    }
}

// Function to create hearts on click
function createHeartsOnClick(e) {
    const hearts = ['💕', '❤️', '💖', '💗', '💝'];
    const colors = ['#e74c3c', '#ff69b4', '#ff1493', '#ff6b9d', '#ff8fab'];
    
    for (let i = 0; i < 3; i++) {
        const heart = document.createElement('div');
        heart.innerHTML = hearts[Math.floor(Math.random() * hearts.length)];
        heart.style.position = 'fixed';
        heart.style.left = (e.clientX + Math.random() * 20 - 10) + 'px';
        heart.style.top = (e.clientY + Math.random() * 20 - 10) + 'px';
        heart.style.fontSize = (1.5 + Math.random() * 1) + 'rem';
        heart.style.color = colors[Math.floor(Math.random() * colors.length)];
        heart.style.pointerEvents = 'none';
        heart.style.zIndex = '9999';
        heart.style.animation = `floatUp ${2 + Math.random()}s ease-out forwards`;
        document.body.appendChild(heart);
        setTimeout(() => heart.remove(), 3000);
    }
}

// Listen for clicks on navigation buttons
document.addEventListener('click', function(e) {
    // Check if clicked element is a navigation button
    if (e.target.closest('.stButton') || e.target.closest('button')) {
        startHeartAnimation();
    } else {
        createHeartsOnClick(e);
    }
});

// Make function globally available
window.startHeartAnimation = startHeartAnimation;

const style = document.createElement('style');
style.textContent = `
@keyframes floatUp {
    0% { opacity: 1; transform: translateY(0) scale(1) rotate(0deg); }
    50% { opacity: 0.8; transform: translateY(-50px) scale(1.2) rotate(180deg); }
    100% { opacity: 0; transform: translateY(-100px) scale(0.5) rotate(360deg); }
}

@keyframes floatDown {
    0% { opacity: 1; transform: translateY(0) scale(1) rotate(0deg); }
    50% { opacity: 0.8; transform: translateY(50px) scale(1.2) rotate(180deg); }
    100% { opacity: 0; transform: translateY(100px) scale(0.5) rotate(360deg); }
}
`;
document.head.appendChild(style);
</script>
""", height=0)

# Main title
st.markdown("""
<div class="container" style="margin-top: -6rem; padding-top: 2rem;">
    <h1 class="birthday-title">🎉 Happy Birthday Priti! 🎂</h1>
    <p style="text-align: center; font-size: 2rem; color: #2c3e50; font-family: 'Poppins', sans-serif; margin-bottom: 3rem; font-weight: 600;">
        (6th September) - My Dearest Love
    </p>
</div>
""", unsafe_allow_html=True)

# Time calculation
def calculate_time_together():
    start_date = datetime(2021, 9, 6)  # 3 years ago
    now = datetime.now()
    time_diff = now - start_date
    days = time_diff.days
    hours = time_diff.seconds // 3600
    return days, hours

# Time together counter
days, hours = calculate_time_together()
st.markdown(f"""
<div style="text-align: center; margin: 2rem 0; color: #2c3e50; font-family: 'Poppins', sans-serif;">
    <p style="font-size: 1.5rem; margin-bottom: 1rem; font-weight: 600;">
        We've been together for <span style="color: #e74c3c; font-weight: bold; font-size: 1.8rem;">{days} days, {hours} hours</span> 💕
    </p>
</div>
""", unsafe_allow_html=True)

# Journey cards
st.markdown('<h2 style="text-align: center; color: #2c3e50; font-family: \'Poppins\', sans-serif; font-size: 2.5rem; margin: 3rem 0 2rem 0; font-weight: 700;">🌟 Your Birthday Journey 🌟</h2>', unsafe_allow_html=True)

col1, col2, col3 = st.columns([1, 1, 1])

with col1:
    # Moon section
    if st.button("🌙", key="moon", help="Click to explore the moon"):
        st.session_state.sections_unlocked = ["moon"]
        # Show hearts using markdown
        st.markdown("""
        <div style="position: fixed; top: 0; left: 0; width: 100%; height: 100vh; pointer-events: none; z-index: 9999;">
            <div style="position: absolute; top: 0; left: 10%; font-size: clamp(2rem, 4vw, 3rem); color: #e74c3c; animation: heartFall 3s ease-in forwards;">💕</div>
            <div style="position: absolute; top: 0; left: 30%; font-size: clamp(2rem, 4vw, 3rem); color: #ff69b4; animation: heartFall 3s ease-in forwards 0.3s;">❤️</div>
            <div style="position: absolute; top: 0; left: 50%; font-size: clamp(2rem, 4vw, 3rem); color: #ff1493; animation: heartFall 3s ease-in forwards 0.6s;">💖</div>
            <div style="position: absolute; top: 0; left: 70%; font-size: clamp(2rem, 4vw, 3rem); color: #ff6b9d; animation: heartFall 3s ease-in forwards 0.9s;">💗</div>
            <div style="position: absolute; top: 0; left: 90%; font-size: clamp(2rem, 4vw, 3rem); color: #ff8fab; animation: heartFall 3s ease-in forwards 1.2s;">💝</div>
        </div>
        <style>
        @keyframes heartFall {
            0% { 
                opacity: 1; 
                transform: translateY(-100px) scale(1); 
            }
            10% { 
                opacity: 1; 
                transform: translateY(0px) scale(1.2); 
            }
            50% { 
                opacity: 1; 
                transform: translateY(200px) scale(1.1); 
            }
            90% { 
                opacity: 0.8; 
                transform: translateY(400px) scale(1); 
            }
            100% { 
                opacity: 0; 
                transform: translateY(600px) scale(0.8); 
            }
        }
        </style>
        """, unsafe_allow_html=True)
        st.rerun()
    
    # Dreams section
    if st.button("💭", key="dreams", help="Click to explore dreams"):
        st.session_state.sections_unlocked = ["dreams"]
        st.markdown("""
        <div style="position: fixed; top: 0; left: 0; width: 100%; height: 100vh; pointer-events: none; z-index: 9999;">
            <div style="position: absolute; top: 0; left: 10%; font-size: clamp(2rem, 4vw, 3rem); color: #e74c3c; animation: heartFall 3s ease-in forwards;">💕</div>
            <div style="position: absolute; top: 0; left: 30%; font-size: clamp(2rem, 4vw, 3rem); color: #ff69b4; animation: heartFall 3s ease-in forwards 0.3s;">❤️</div>
            <div style="position: absolute; top: 0; left: 50%; font-size: clamp(2rem, 4vw, 3rem); color: #ff1493; animation: heartFall 3s ease-in forwards 0.6s;">💖</div>
            <div style="position: absolute; top: 0; left: 70%; font-size: clamp(2rem, 4vw, 3rem); color: #ff6b9d; animation: heartFall 3s ease-in forwards 0.9s;">💗</div>
            <div style="position: absolute; top: 0; left: 90%; font-size: clamp(2rem, 4vw, 3rem); color: #ff8fab; animation: heartFall 3s ease-in forwards 1.2s;">💝</div>
        </div>
        <style>
        @keyframes heartFall {
            0% { 
                opacity: 1; 
                transform: translateY(-100px) scale(1); 
            }
            10% { 
                opacity: 1; 
                transform: translateY(0px) scale(1.2); 
            }
            50% { 
                opacity: 1; 
                transform: translateY(200px) scale(1.1); 
            }
            90% { 
                opacity: 0.8; 
                transform: translateY(400px) scale(1); 
            }
            100% { 
                opacity: 0; 
                transform: translateY(600px) scale(0.8); 
            }
        }
        </style>
        """, unsafe_allow_html=True)
        st.rerun()

with col2:
    # Art section
    if st.button("🎨", key="art", help="Click to explore art"):
        st.session_state.sections_unlocked = ["art"]
        st.markdown("""
        <div style="position: fixed; top: 0; left: 0; width: 100%; height: 100vh; pointer-events: none; z-index: 9999;">
            <div style="position: absolute; top: 0; left: 10%; font-size: clamp(2rem, 4vw, 3rem); color: #e74c3c; animation: heartFall 3s ease-in forwards;">💕</div>
            <div style="position: absolute; top: 0; left: 30%; font-size: clamp(2rem, 4vw, 3rem); color: #ff69b4; animation: heartFall 3s ease-in forwards 0.3s;">❤️</div>
            <div style="position: absolute; top: 0; left: 50%; font-size: clamp(2rem, 4vw, 3rem); color: #ff1493; animation: heartFall 3s ease-in forwards 0.6s;">💖</div>
            <div style="position: absolute; top: 0; left: 70%; font-size: clamp(2rem, 4vw, 3rem); color: #ff6b9d; animation: heartFall 3s ease-in forwards 0.9s;">💗</div>
            <div style="position: absolute; top: 0; left: 90%; font-size: clamp(2rem, 4vw, 3rem); color: #ff8fab; animation: heartFall 3s ease-in forwards 1.2s;">💝</div>
        </div>
        <style>
        @keyframes heartFall {
            0% { 
                opacity: 1; 
                transform: translateY(-100px) scale(1); 
            }
            10% { 
                opacity: 1; 
                transform: translateY(0px) scale(1.2); 
            }
            50% { 
                opacity: 1; 
                transform: translateY(200px) scale(1.1); 
            }
            90% { 
                opacity: 0.8; 
                transform: translateY(400px) scale(1); 
            }
            100% { 
                opacity: 0; 
                transform: translateY(600px) scale(0.8); 
            }
        }
        </style>
        """, unsafe_allow_html=True)
        st.rerun()
    
    # Travel section
    if st.button("✈️", key="travel", help="Click to explore travel"):
        st.session_state.sections_unlocked = ["travel"]
        st.markdown("""
        <div style="position: fixed; top: 0; left: 0; width: 100%; height: 100vh; pointer-events: none; z-index: 9999;">
            <div style="position: absolute; top: 0; left: 10%; font-size: clamp(2rem, 4vw, 3rem); color: #e74c3c; animation: heartFall 3s ease-in forwards;">💕</div>
            <div style="position: absolute; top: 0; left: 30%; font-size: clamp(2rem, 4vw, 3rem); color: #ff69b4; animation: heartFall 3s ease-in forwards 0.3s;">❤️</div>
            <div style="position: absolute; top: 0; left: 50%; font-size: clamp(2rem, 4vw, 3rem); color: #ff1493; animation: heartFall 3s ease-in forwards 0.6s;">💖</div>
            <div style="position: absolute; top: 0; left: 70%; font-size: clamp(2rem, 4vw, 3rem); color: #ff6b9d; animation: heartFall 3s ease-in forwards 0.9s;">💗</div>
            <div style="position: absolute; top: 0; left: 90%; font-size: clamp(2rem, 4vw, 3rem); color: #ff8fab; animation: heartFall 3s ease-in forwards 1.2s;">💝</div>
        </div>
        <style>
        @keyframes heartFall {
            0% { 
                opacity: 1; 
                transform: translateY(-100px) scale(1); 
            }
            10% { 
                opacity: 1; 
                transform: translateY(0px) scale(1.2); 
            }
            50% { 
                opacity: 1; 
                transform: translateY(200px) scale(1.1); 
            }
            90% { 
                opacity: 0.8; 
                transform: translateY(400px) scale(1); 
            }
            100% { 
                opacity: 0; 
                transform: translateY(600px) scale(0.8); 
            }
        }
        </style>
        """, unsafe_allow_html=True)
        st.rerun()

with col3:
    # Love letter section
    if st.button("💌", key="letter", help="Click to read love letter"):
        st.session_state.sections_unlocked = ["letter"]
        st.markdown("""
        <div style="position: fixed; top: 0; left: 0; width: 100%; height: 100vh; pointer-events: none; z-index: 9999;">
            <div style="position: absolute; top: 0; left: 10%; font-size: clamp(2rem, 4vw, 3rem); color: #e74c3c; animation: heartFall 3s ease-in forwards;">💕</div>
            <div style="position: absolute; top: 0; left: 30%; font-size: clamp(2rem, 4vw, 3rem); color: #ff69b4; animation: heartFall 3s ease-in forwards 0.3s;">❤️</div>
            <div style="position: absolute; top: 0; left: 50%; font-size: clamp(2rem, 4vw, 3rem); color: #ff1493; animation: heartFall 3s ease-in forwards 0.6s;">💖</div>
            <div style="position: absolute; top: 0; left: 70%; font-size: clamp(2rem, 4vw, 3rem); color: #ff6b9d; animation: heartFall 3s ease-in forwards 0.9s;">💗</div>
            <div style="position: absolute; top: 0; left: 90%; font-size: clamp(2rem, 4vw, 3rem); color: #ff8fab; animation: heartFall 3s ease-in forwards 1.2s;">💝</div>
        </div>
        <style>
        @keyframes heartFall {
            0% { 
                opacity: 1; 
                transform: translateY(-100px) scale(1); 
            }
            10% { 
                opacity: 1; 
                transform: translateY(0px) scale(1.2); 
            }
            50% { 
                opacity: 1; 
                transform: translateY(200px) scale(1.1); 
            }
            90% { 
                opacity: 0.8; 
                transform: translateY(400px) scale(1); 
            }
            100% { 
                opacity: 0; 
                transform: translateY(600px) scale(0.8); 
            }
        }
        </style>
        """, unsafe_allow_html=True)
        st.rerun()

# Display unlocked sections
if "moon" in st.session_state.sections_unlocked:
    with st.expander("🌙 Moon Magic", expanded=True):
        st.markdown("""
        <div class="section-content">
        <h3 style="color: #e74c3c; text-align: center;">🌙 Moon Magic</h3>
        <p style="text-align: center; font-size: 1.2rem; color: #2c3e50;">
        Just like the moon, you light up my darkest nights and guide me home. 
        You are my constant in this ever-changing world.
        </p>
        <p style="text-align: center; color: #666; font-style: italic;">
        Fun fact: The moon is 238,900 miles away, but you're always in my heart! 💕
        </p>
        </div>
        """, unsafe_allow_html=True)

if "dreams" in st.session_state.sections_unlocked:
    with st.expander("💭 Dreams & Aspirations", expanded=True):
        st.markdown("""
        <div class="section-content">
        <h3 style="color: #e74c3c; text-align: center;">💭 Our Shared Dreams</h3>
        <p style="text-align: center; font-size: 1.2rem; color: #2c3e50; margin-bottom: 1.5rem;">
        You taught me that dreams are not just wishes, but blueprints for our future together. 
        Every dream I have now includes you, because you are the foundation of all my hopes.
        </p>
        <p style="text-align: center; color: #666; font-style: italic; font-size: 1.1rem;">
        "The future belongs to those who believe in the beauty of their dreams." - Eleanor Roosevelt
        </p>
        <p style="text-align: center; color: #e74c3c; font-weight: bold; margin-top: 1rem;">
        Together, we can make any dream come true. 💫
        </p>
        </div>
        """, unsafe_allow_html=True)

if "art" in st.session_state.sections_unlocked:
    with st.expander("🎨 Art & Creativity", expanded=True):
        st.markdown("""
        <div class="section-content">
        <h3 style="color: #e74c3c; text-align: center;">🎨 Your Creative Soul</h3>
        <p style="text-align: center; font-size: 1.2rem; color: #2c3e50;">
        Your creativity inspires me every day. You see beauty in everything, 
        just like how you've painted my world with love and colors.
        </p>
        <p style="text-align: center; color: #666; font-style: italic;">
        "Art washes away from the soul the dust of everyday life." - Pablo Picasso
        </p>
        </div>
        """, unsafe_allow_html=True)

if "travel" in st.session_state.sections_unlocked:
    with st.expander("✈️ Travel Dreams", expanded=True):
        st.markdown("""
        <div class="section-content">
        <h3 style="color: #e74c3c; text-align: center;">✈️ Our Travel Adventures</h3>
        <p style="text-align: center; font-size: 1.2rem; color: #2c3e50;">
        I can't wait to explore the world with you! From romantic Paris to 
        beautiful beaches, every destination will be magical with you by my side.
        </p>
        <p style="text-align: center; color: #666; font-style: italic;">
        "The world is a book, and those who do not travel read only one page." - Saint Augustine
        </p>
        </div>
        """, unsafe_allow_html=True)

if "letter" in st.session_state.sections_unlocked:
    with st.expander("💌 Love Letter", expanded=True):
        # Show only your beautiful Hindi/English letter
        
        # Add the beautiful Hindi/English letter
        st.markdown("""
        <div class="section-content" style="margin-top: 2rem;">
        <h3 style="color: #e74c3c; text-align: center; margin-bottom: 2rem;">💌 My Priti 🤍🌙</h3>
        
        <p style="color: #2c3e50; line-height: 1.8; font-size: 1.1rem; margin-bottom: 1.5rem;">
        Kabhi kabhi lagta hai duniya ki sabse khoobsurat cheez sirf tum ho 🥹💖. Tumhari smile 😊✨, tumhari cuteness 🙈💞, tumhara woh masti karne wala nature 🤭🥳 — sab kuch mujhe ekdum complete feel karata hai 😘. Pata hai, tum jahan bhi jaati ho ✈️🌍, tumhari presence us jagah ko aur zyada beautiful bana deti hai, bilkul waise hi jaise tum meri life ko bana deti ho 💫💝.
        </p>
        
        <p style="color: #2c3e50; line-height: 1.8; font-size: 1.1rem; margin-bottom: 1.5rem;">
        3 saal ka safar 🗓️ abhi tak ek dream jaisa raha hai 🌸. Friendship se shuru hua tha 🤝💌, par aaj lagta hai tum meri dost 👩‍❤️‍👨, meri family 👨‍👩‍👧, meri strength 💪❤️, meri happiness 😍🌹 — sab kuch ban gayi ho. Jo cheezein tumhe pasand hai jaise travel ✈️, music 🎶, art 🎨, moon 🌙… wo sab mujhe tumhari yaad dilaati hain. Tum meri "favourite destination" ho 🏝️ jahan main hamesha rehna chahta hoon 🥰🤍.
        </p>
        
        <p style="color: #2c3e50; line-height: 1.8; font-size: 1.1rem; margin-bottom: 1.5rem;">
        Tumhari ek baat mujhe sabse zyada touch karti hai 💓 — tumhara kind heart 🫂💖. Tum hamesha help karne ke liye ready hoti ho 🤲✨, chaahe koi bhi situation ho. Tum mujhe har waqt yeh realise karati ho ki asli pyaar sirf care & support hota hai 💕. Aur honestly, tum meri duniya ka woh hissa ho jise main kabhi khona nahi chahta 😢❤️‍🩹.
        </p>
        
        <p style="color: #2c3e50; line-height: 1.8; font-size: 1.1rem; margin-bottom: 1.5rem;">
        Main tumse bas ek promise karta hoon 🤞💍, Priti — jitni lambi humari journey hogi 🚗💫, utna hi zyada main tumse pyaar karunga 💘. Fights honge 😡➡️🤗, misunderstandings bhi 😔➡️😊, par kabhi saath nahi chhodunga 👫✨. Shaadi 👰🤵, family 👶🏡, dreams 🌈 — sab tumhare saath hi complete karna chahta hoon. Tum meri present bhi ho 🎁 aur future bhi 🕰️💖.
        </p>
        
        <div style="text-align: center; margin: 2rem 0; padding: 1.5rem; background: rgba(231, 76, 60, 0.1); border-radius: 10px; border-left: 4px solid #e74c3c;">
        <p style="color: #e74c3c; font-size: 1.3rem; font-weight: bold; margin-bottom: 1rem;">
        🌹 "You are not just my love, you are my home." 🏡❤️
        </p>
        <p style="color: #e74c3c; font-size: 1.3rem; font-weight: bold;">
        🌙 "Some people search for happiness all their life, I found mine in you." 💫🤍
        </p>
        </div>
        
        <p style="color: #2c3e50; line-height: 1.8; font-size: 1.1rem; margin-bottom: 1.5rem;">
        Tum meri life ki woh kahani ho 📖✨ jiska har page main hamesha padhna chahta hoon, baar-baar 🔁🥰. Tum meri smile ka reason ho 😘💐 aur meri duaon ka sabse khoobsurat hissa 🕌🤲💝.
        </p>
        
        <p style="color: #2c3e50; line-height: 1.8; font-size: 1.1rem; margin-bottom: 1.5rem;">
        Hamesha rehna mere saath, Cutie Pie 🙈💞🌸🥹
        </p>
        
        <p style="text-align: center; color: #e74c3c; font-size: 1.4rem; font-weight: bold; margin-top: 2rem;">
        Forever yours,<br>Manish 💌💍❤️
        </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Download button
        love_letter_content = """My Priti 🤍🌙

Kabhi kabhi lagta hai duniya ki sabse khoobsurat cheez sirf tum ho 🥹💖. Tumhari smile 😊✨, tumhari cuteness 🙈💞, tumhara woh masti karne wala nature 🤭🥳 — sab kuch mujhe ekdum complete feel karata hai 😘. Pata hai, tum jahan bhi jaati ho ✈️🌍, tumhari presence us jagah ko aur zyada beautiful bana deti hai, bilkul waise hi jaise tum meri life ko bana deti ho 💫💝.

3 saal ka safar 🗓️ abhi tak ek dream jaisa raha hai 🌸. Friendship se shuru hua tha 🤝💌, par aaj lagta hai tum meri dost 👩‍❤️‍👨, meri family 👨‍👩‍👧, meri strength 💪❤️, meri happiness 😍🌹 — sab kuch ban gayi ho. Jo cheezein tumhe pasand hai jaise travel ✈️, music 🎶, art 🎨, moon 🌙… wo sab mujhe tumhari yaad dilaati hain. Tum meri "favourite destination" ho 🏝️ jahan main hamesha rehna chahta hoon 🥰🤍.

Tumhari ek baat mujhe sabse zyada touch karti hai 💓 — tumhara kind heart 🫂💖. Tum hamesha help karne ke liye ready hoti ho 🤲✨, chaahe koi bhi situation ho. Tum mujhe har waqt yeh realise karati ho ki asli pyaar sirf care & support hota hai 💕. Aur honestly, tum meri duniya ka woh hissa ho jise main kabhi khona nahi chahta 😢❤️‍🩹.

Main tumse bas ek promise karta hoon 🤞💍, Priti — jitni lambi humari journey hogi 🚗💫, utna hi zyada main tumse pyaar karunga 💘. Fights honge 😡➡️🤗, misunderstandings bhi 😔➡️😊, par kabhi saath nahi chhodunga 👫✨. Shaadi 👰🤵, family 👶🏡, dreams 🌈 — sab tumhare saath hi complete karna chahta hoon. Tum meri present bhi ho 🎁 aur future bhi 🕰️💖.

🌹 "You are not just my love, you are my home." 🏡❤️
🌙 "Some people search for happiness all their life, I found mine in you." 💫🤍

Tum meri life ki woh kahani ho 📖✨ jiska har page main hamesha padhna chahta hoon, baar-baar 🔁🥰. Tum meri smile ka reason ho 😘💐 aur meri duaon ka sabse khoobsurat hissa 🕌🤲💝.

Hamesha rehna mere saath, Cutie Pie 🙈💞🌸🥹

Forever yours,
Manish 💌💍❤️"""

        if st.download_button(
            label="📄 Download Love Letter",
            data=love_letter_content,
            file_name="Love_Letter_For_Priti.txt",
            mime="text/plain",
            help="Click to download your personal love letter",
            use_container_width=True
        ):
            st.balloons()

# Timeline section - Always show
st.markdown('<h2 style="text-align: center; color: #2c3e50; font-family: \'Poppins\', sans-serif; font-size: 2.5rem; margin: 3rem 0 2rem 0; font-weight: 700;">💕 Our Journey Together</h2>', unsafe_allow_html=True)

with st.expander("**Year 1: Falling in Love 💕**", expanded=False):
    st.markdown("""
    <div style="background-color: white; padding: 20px; border-radius: 10px; box-shadow: 0 4px 8px rgba(0,0,0,0.1);">
    <h3 style="color: #e74c3c; font-size: 1.8rem; margin-bottom: 1rem; font-weight: bold;">Year 1: Falling in Love</h3>
    
    <p style="color: #000000; line-height: 1.8; margin-bottom: 1rem; font-size: 1.1rem; font-weight: 500;">
    Those first butterflies, learning about each other, discovering that <strong style="color: #e74c3c;">Forever</strong> was possible. 
    Every conversation felt like magic, every laugh was music to my ears, and every moment together 
    made me fall deeper in love with you. You taught me what it means to love someone completely, 
    and I knew from the very beginning that you were special.
    </p>
    </div>
    """, unsafe_allow_html=True)

with st.expander("**Year 2: Growing Together 🌱**", expanded=False):
    st.markdown("""
    <div style="background-color: white; padding: 20px; border-radius: 10px; box-shadow: 0 4px 8px rgba(0,0,0,0.1);">
    <h3 style="color: #e74c3c; font-size: 1.8rem; margin-bottom: 1rem; font-weight: bold;">Year 2: Growing Together</h3>
    
    <p style="color: #000000; line-height: 1.8; margin-bottom: 1rem; font-size: 1.1rem; font-weight: 500;">
    Supporting each other through challenges, building our foundation, becoming <strong style="color: #e74c3c;">Your Me</strong>. 
    This year we learned to be each other's strength, to celebrate victories together, and to 
    weather storms as a team. We grew not just as individuals, but as a couple, creating 
    memories that would last a lifetime and building the foundation for our forever.
    </p>
    </div>
    """, unsafe_allow_html=True)

with st.expander("**Year 3: Our Home 🏠**", expanded=False):
    st.markdown("""
    <div style="background-color: white; padding: 20px; border-radius: 10px; box-shadow: 0 4px 8px rgba(0,0,0,0.1);">
    <h3 style="color: #e74c3c; font-size: 1.8rem; margin-bottom: 1rem; font-weight: bold;">Year 3: Our Home</h3>
    
    <p style="color: #000000; line-height: 1.8; margin-bottom: 1rem; font-size: 1.1rem; font-weight: 500;">
    Where we've become each other's home, where "I love you" means "I choose you every single day". 
    <strong style="color: #e74c3c;">You are not alone</strong> in this journey, my love. We're walking this path together, 
    hand in hand, heart to heart. This year, we've become each other's everything - partners, 
    best friends, lovers, and the center of each other's universe.
    </p>
    </div>
    """, unsafe_allow_html=True)

# Secret unlock code
st.markdown('<h3 style="text-align: center; color: #2c3e50; font-family: \'Poppins\', sans-serif; margin: 2rem 0; font-weight: 600;">🔓 Secret Unlock</h3>', unsafe_allow_html=True)

unlock_code = st.text_input("**Enter the secret code:**", placeholder="Type 'Forever' or '1043' to unlock special surprise", key="unlock_input")

# Check if secret is unlocked
if unlock_code.lower() == "forever" and unlock_code.strip() != "":
    st.session_state.unlock_code_entered = True
    st.session_state.birth_time_unlocked = False  # Hide 1043 content
elif unlock_code == "1043" and unlock_code.strip() != "":
    st.session_state.birth_time_unlocked = True
    st.session_state.unlock_code_entered = False  # Hide forever content
    st.balloons()
    st.success("⏰ Special moment unlocked! The time that changed everything! ⏰")
    
    # Show animated clock with auto-hide
    st.markdown("""
    <div class="clock-container" id="animatedClock" style="animation: clockFadeOut 1s ease-in-out forwards 5s;">
        <div class="clock">
            <div class="clock-face">
                <div class="clock-numbers">
                    <div class="clock-number">12</div>
                    <div class="clock-number">3</div>
                    <div class="clock-number">6</div>
                    <div class="clock-number">9</div>
                </div>
                <div class="hour-hand"></div>
                <div class="minute-hand"></div>
                <div class="clock-center"></div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# Show secret content if unlocked
if st.session_state.unlock_code_entered:
    st.balloons()
    st.success("🎉 Secret unlocked! You found the magic word! 🎉")
    st.markdown("""
    <div style="text-align: center; margin: 2rem 0; padding: 2rem; background: rgba(255, 255, 255, 0.95); border-radius: 15px; box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);">
    <h3 style="color: #e74c3c; font-size: 2rem; margin-bottom: 1rem;">🌟 Special Surprise! 🌟</h3>
    <p style="color: #2c3e50; font-size: 1.2rem; line-height: 1.6;">
    You discovered the secret! This is a special message just for you, my love. 
    You are the most amazing person in my life, and I'm so grateful for every moment we share together.
    </p>
    <p style="color: #e74c3c; font-size: 1.5rem; font-weight: bold; margin-top: 1.5rem;">
    I love you more than words can express! 💕
    </p>
    <div style="margin-top: 2rem;">
        <button onclick="showEchoFeature()" style="background: linear-gradient(45deg, #e74c3c, #ff6b9d); color: white; border: none; padding: 15px 30px; border-radius: 25px; font-size: 1.2rem; font-weight: bold; cursor: pointer; box-shadow: 0 5px 15px rgba(231, 76, 60, 0.3); transition: all 0.3s ease;">
            🌟 Experience Our Echo of Words 🌟
        </button>
    </div>
    </div>
    """, unsafe_allow_html=True)

# Constellation will be unlocked after "I Love You" is shown

# Show birth time special content if unlocked
if st.session_state.birth_time_unlocked:
    st.markdown("""
    <div style="text-align: center; margin: 3rem 0; padding: 2rem; background: linear-gradient(135deg, rgba(231, 76, 60, 0.1), rgba(255, 107, 157, 0.1)); border-radius: 20px; box-shadow: 0 15px 40px rgba(231, 76, 60, 0.2);">
    <h2 style="color: #e74c3c; font-size: 2.5rem; margin-bottom: 1rem; font-family: 'Dancing Script', cursive;">At 10:43, My World Changed Forever...</h2>
    <p style="color: #2c3e50; font-size: 1.3rem; line-height: 1.6; margin-bottom: 2rem; font-style: italic;">
    On this day, at this exact time, the world was gifted its most incredible person. For me, that number also holds the secret to my heart...
    </p>
    </div>
    """, unsafe_allow_html=True)
    
    # The 1-4-3 Birthday Section
    st.markdown("""
    <div style="margin: 2rem 0; padding: 2rem; background: rgba(255, 255, 255, 0.95); border-radius: 15px; box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);">
    <h3 style="color: #e74c3c; text-align: center; font-size: 2rem; margin-bottom: 2rem;">💕 The 1-4-3 Birthday Message 💕</h3>
    
    <div style="margin: 2rem 0; padding: 1.5rem; background: linear-gradient(135deg, #f8f9fa, #e9ecef); border-radius: 10px; border-left: 5px solid #e74c3c;">
    <h4 style="color: #e74c3c; font-size: 1.5rem; margin-bottom: 1rem;">1: The 1 Person Who Means Everything to Me</h4>
    <p style="color: #2c3e50; font-size: 1.1rem; line-height: 1.6;">
    You. Happy Birthday to the one who completes my world. You are not just my girlfriend, you are my best friend, my confidant, my partner in crime, and the love of my life. Every day with you feels like a gift, and I can't imagine my world without you in it.
    </p>
    </div>
    
    <div style="margin: 2rem 0; padding: 1.5rem; background: linear-gradient(135deg, #f8f9fa, #e9ecef); border-radius: 10px; border-left: 5px solid #ff69b4;">
    <h4 style="color: #ff69b4; font-size: 1.5rem; margin-bottom: 1rem;">4: 4 Wishes I Have For You On Your Birthday</h4>
    <p style="color: #2c3e50; font-size: 1.1rem; line-height: 1.6;">
    <strong>1. A Year of Endless Laughter:</strong> May your days be filled with joy, smiles, and those beautiful giggles that make my heart skip a beat.<br><br>
    <strong>2. The Strength to Chase Your Dreams:</strong> May you have the courage to pursue everything you desire, knowing I'll always be your biggest cheerleader.<br><br>
    <strong>3. Unforgettable Adventures (With Me!):</strong> May we explore new places, try new things, and create amazing memories together that we'll treasure forever.<br><br>
    <strong>4. A Lifetime of Happiness & Health:</strong> My biggest wish is for you to be happy and healthy, always, because your happiness is my happiness.
    </p>
    </div>
    
    <div style="margin: 2rem 0; padding: 1.5rem; background: linear-gradient(135deg, #f8f9fa, #e9ecef); border-radius: 10px; border-left: 5px solid #ff1493;">
    <h4 style="color: #ff1493; font-size: 1.5rem; margin-bottom: 1rem;">3: 3 Reasons I'm So Grateful You Were Born</h4>
    <p style="color: #2c3e50; font-size: 1.1rem; line-height: 1.6;">
    <strong>1. Because you showed me the true meaning of love.</strong> Before you, I thought I knew what love was, but you taught me that love is patient, kind, and absolutely magical.<br><br>
    <strong>2. Because every day with you is better than the last.</strong> Even on the toughest days, just knowing you're in my life makes everything brighter and more beautiful.<br><br>
    <strong>3. Because I simply can't imagine my life without you in it.</strong> You've become such an integral part of who I am that the thought of a world without you is unimaginable.
    </p>
    </div>
    
    <div style="text-align: center; margin-top: 2rem; padding: 1.5rem; background: linear-gradient(135deg, #e74c3c, #ff69b4); border-radius: 10px;">
    <p style="color: white; font-size: 1.3rem; font-weight: bold; margin: 0;">
    Happy Birthday, my beautiful Priti! 🎂💕<br>
    The time 10:43 will always be special to me, not just because it's when you were born, but because it's the moment the world became a better place. 🌟
    </p>
    </div>
    
    <div style="text-align: center; margin-top: 1.5rem; padding: 1.5rem; background: linear-gradient(135deg, #f8f9fa, #e9ecef); border-radius: 10px; border: 2px solid #e74c3c;">
    <p style="color: #e74c3c; font-size: 2rem; font-weight: bold; margin: 0; font-family: 'Dancing Script', cursive;">
    I Love You 💕❤️💖
    </p>
    </div>
    
    <div style="text-align: center; margin-top: 2rem;">
    <p style="color: #e74c3c; font-size: 1.1rem; margin-bottom: 1rem; font-style: italic;">
    Ready for the grand finale? Scroll down to discover our constellation! ✨
    </p>
    </div>
    </div>
    """, unsafe_allow_html=True)

# Constellation Button
if st.session_state.birth_time_unlocked:
    st.markdown("""
    <div style="text-align: center; margin: 3rem 0;">
    <h3 style="color: #e74c3c; font-family: 'Dancing Script', cursive; font-size: 2rem; margin-bottom: 2rem;">
    ✨ Ready for the Grand Finale? ✨
    </h3>
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("🌟 Discover Our Constellation 🌟", key="constellation_btn", use_container_width=True):
        st.session_state.constellation_unlocked = True
        st.rerun()

# Constellation Experience - The Finale
if st.session_state.constellation_unlocked:
    # Use st.components.v1.html for the full constellation experience
    st.components.v1.html("""
    <div class="constellation-container" id="constellationExperience" style="opacity: 1; display: flex;">
        <div class="constellation-sky"></div>
        
        <div class="constellation-text">
            Priti, our story wasn't written all at once.<br>
            It was built moment by moment...<br>
            like stars appearing in the evening sky.
        </div>
        
        <div class="constellation-stars">
            <!-- Falling Stars Background -->
            <div class="falling-star" style="top: 50px; left: 100px; animation-delay: 1s;"></div>
            <div class="falling-star" style="top: 80px; left: 500px; animation-delay: 1.5s;"></div>
            <div class="falling-star" style="top: 120px; left: 50px; animation-delay: 2s;"></div>
            <div class="falling-star" style="top: 150px; left: 550px; animation-delay: 2.5s;"></div>
            <div class="falling-star" style="top: 180px; left: 80px; animation-delay: 3s;"></div>
            
            
            <!-- Memory Stars with Different Glow Effects - Centered Around Heart -->
            <!-- Star 1: A Promise for Our Future (Bottom) - Glowing -->
            <div class="star glowing-star" style="top: 320px; left: 300px; animation-delay: 2s;"></div>
            <div class="star-label" style="top: 340px; left: 320px; animation-delay: 2.5s;">A Promise for Our Future</div>
            
            <!-- Star 2: Our First Great Adventure (Left) - Normal -->
            <div class="star normal-star" style="top: 250px; left: 150px; animation-delay: 2.2s;"></div>
            <div class="star-label" style="top: 230px; left: 170px; animation-delay: 2.7s;">Our First Great Adventure</div>
            
            <!-- Star 3: The Moment I Knew (Top-left) - Glowing -->
            <div class="star glowing-star" style="top: 150px; left: 200px; animation-delay: 2.4s;"></div>
            <div class="star-label" style="top: 130px; left: 220px; animation-delay: 2.9s;">The Moment I Knew</div>
            
            <!-- Star 4: The Day We First Said "I Love You" (Top-right) - Normal -->
            <div class="star normal-star" style="top: 150px; left: 400px; animation-delay: 2.6s;"></div>
            <div class="star-label" style="top: 130px; left: 420px; animation-delay: 3.1s;">The Day We First Said 'I Love You'</div>
            
            <!-- Star 5: Our First Date (Right) - Glowing -->
            <div class="star glowing-star" style="top: 250px; left: 450px; animation-delay: 2.8s;"></div>
            <div class="star-label" style="top: 230px; left: 470px; animation-delay: 3.3s;">Our First Date</div>
            
        </div>
        
        <div class="constellation-title">Our Constellation</div>
        
        <div class="constellation-instruction">
            <p>Tap anywhere on the screen to continue...</p>
        </div>
        
    </div>
    
    <!-- Echo of Our Words Feature -->
    <div id="echo-container" class="echo-container" style="display: none;">
        <div class="echo-background"></div>
        <div class="echo-intro">
            <p>Beyond the big memories, our story is whispered in the small words we share every day... listen.</p>
        </div>
        
        <div class="floating-words">
            <div class="word-item" data-message="...har ek pal.">Miss you</div>
            <div class="word-item" data-message="...tumhare saath har din ek uphaar hai.">Good morning ❤️</div>
            <div class="word-item" data-message="...saari duniya se zyaada.">I love you</div>
            <div class="word-item" data-message="...bas tumhara hi khayal hai.">Thinking of you</div>
            <div class="word-item" data-message="...tumhare bina kuch nahi.">My Priti</div>
            <div class="word-item" data-message="...tumhare saath har pal khushiyan.">Sweet dreams</div>
            <div class="word-item" data-message="...tumhare liye har din special hai.">You're amazing</div>
            <div class="word-item" data-message="...tumhare saath har saans mein pyaar hai.">Forever yours</div>
        </div>
        
        <div class="echo-message" id="echo-message"></div>
        
        <div class="final-convergence" id="final-convergence" style="display: none;">
            <div class="convergence-text">Forever Yours,</div>
            <div class="convergence-signature">- Manish</div>
        </div>
        
        <div class="final-photo" id="final-photo" style="display: none;">
            <div class="photo-placeholder">
                <div class="final-birthday-message">Happy Birthday, Priti. ❤️🎂💕</div>
            </div>
        </div>
    </div>
    
    <style>
    /* Include all constellation styles here */
    .constellation-container {
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100vh;
        background: linear-gradient(135deg, #0a0a0a 0%, #1a1a2e 50%, #16213e 100%);
        z-index: 10000;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        opacity: 1;
    }
    
    .constellation-sky {
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background-image: 
            radial-gradient(2px 2px at 20px 30px, #eee, transparent),
            radial-gradient(2px 2px at 40px 70px, rgba(255,255,255,0.8), transparent),
            radial-gradient(1px 1px at 90px 40px, #fff, transparent),
            radial-gradient(1px 1px at 130px 80px, rgba(255,255,255,0.6), transparent),
            radial-gradient(2px 2px at 160px 30px, #fff, transparent);
        background-repeat: repeat;
        background-size: 200px 100px;
        animation: twinkle 4s ease-in-out infinite;
    }
    
    .constellation-text {
        color: #fff;
        font-family: 'Dancing Script', cursive;
        font-size: 2.5rem;
        text-align: center;
        margin-bottom: 3rem;
        opacity: 1;
        animation: textFadeIn 2s ease-in-out 1s forwards;
    }
    
    .constellation-stars {
        position: relative;
        width: 600px;
        height: 500px;
        margin: 2rem auto;
        background: transparent;
    }
    
    .star {
        position: absolute;
        width: 12px;
        height: 12px;
        background: #fff;
        border-radius: 50%;
        opacity: 0;
        animation: starAppear 1s ease-in-out forwards;
    }
    
    .glowing-star {
        box-shadow: 0 0 15px #fff, 0 0 30px #fff, 0 0 45px #fff;
        animation: starAppear 1s ease-in-out forwards, starGlow 2s ease-in-out infinite alternate 2s;
    }
    
    .normal-star {
        box-shadow: 0 0 5px #fff, 0 0 10px #fff;
    }
    
    .falling-star {
        position: absolute;
        width: 4px;
        height: 4px;
        background: #fff;
        border-radius: 50%;
        box-shadow: 0 0 15px #fff, 0 0 30px #fff;
        opacity: 0;
        animation: fallingStar 4s linear infinite;
        z-index: 2;
    }
    
    
    .star-label {
        position: absolute;
        color: #fff;
        font-family: 'Poppins', sans-serif;
        font-size: 1rem;
        font-weight: 300;
        opacity: 0;
        animation: labelFadeIn 1s ease-in-out 0.5s forwards;
        text-shadow: 0 0 10px rgba(255, 255, 255, 0.5);
    }
    
    .heart-line {
        position: absolute;
        height: 3px;
        background: linear-gradient(90deg, #fff, #fff);
        opacity: 0;
        animation: heartLineDraw 1.5s ease-in-out forwards;
        box-shadow: 0 0 10px #fff, 0 0 20px #fff;
        border-radius: 2px;
    }
    
    @keyframes starAppear {
        0% { 
            opacity: 0; 
            transform: scale(0);
        }
        100% { 
            opacity: 1; 
            transform: scale(1);
        }
    }
    
    @keyframes labelFadeIn {
        0% { 
            opacity: 0; 
            transform: translateY(20px);
        }
        100% { 
            opacity: 1; 
            transform: translateY(0);
        }
    }
    
    @keyframes heartLineDraw {
        0% { 
            opacity: 0; 
            transform: scaleX(0);
        }
        100% { 
            opacity: 1; 
            transform: scaleX(1);
        }
    }
    
    .heart-svg {
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        z-index: 1;
    }
    
    .heart-path {
        stroke-dasharray: 1000;
        stroke-dashoffset: 1000;
        animation: heartDraw 3s ease-in-out 3s forwards;
    }
    
    @keyframes heartDraw {
        0% {
            stroke-dashoffset: 1000;
            opacity: 0;
        }
        50% {
            opacity: 1;
        }
        100% {
            stroke-dashoffset: 0;
            opacity: 1;
        }
    }
    
    @keyframes fallingStar {
        0% {
            opacity: 0;
            transform: translateY(-50px) translateX(0px);
        }
        5% {
            opacity: 1;
        }
        95% {
            opacity: 1;
        }
        100% {
            opacity: 0;
            transform: translateY(600px) translateX(150px);
        }
    }
    
    @keyframes starGlow {
        0% {
            box-shadow: 0 0 15px #fff, 0 0 30px #fff, 0 0 45px #fff;
        }
        100% {
            box-shadow: 0 0 25px #fff, 0 0 50px #fff, 0 0 75px #fff;
        }
    }
    
    @keyframes lineDraw {
        0% {
            opacity: 0;
            transform: scaleX(0);
        }
        100% {
            opacity: 1;
            transform: scaleX(1);
        }
    }
    
    
    .constellation-title {
        color: #fff;
        font-family: 'Dancing Script', cursive;
        font-size: 3rem;
        text-align: center;
        margin-top: 2rem;
        opacity: 1;
        animation: titleFadeIn 2s ease-in-out 5s forwards;
    }
    
    .constellation-instruction {
        text-align: center;
        margin-top: 1rem;
        z-index: 10;
    }
    
    .constellation-instruction p {
        color: #fff;
        font-family: 'Poppins', sans-serif;
        font-size: 1rem;
        font-weight: 400;
        text-shadow: 0 0 10px rgba(255, 255, 255, 0.3);
        animation: pulse 2s ease-in-out infinite;
        margin: 0;
        padding: 10px 20px;
        background: rgba(255, 255, 255, 0.1);
        border-radius: 20px;
        backdrop-filter: blur(10px);
        display: inline-block;
    }
    
    @keyframes twinkle {
        0%, 100% { opacity: 0.3; }
        50% { opacity: 1; }
    }
    
    @keyframes textFadeIn {
        0% { opacity: 0; transform: translateY(20px); }
        100% { opacity: 1; transform: translateY(0); }
    }
    
    @keyframes starAppear {
        0% { opacity: 0; transform: scale(0); }
        100% { opacity: 1; transform: scale(1); }
    }
    
    @keyframes labelFadeIn {
        0% { opacity: 0; transform: translateY(10px); }
        100% { opacity: 1; transform: translateY(0); }
    }
    
    @keyframes heartLineDraw {
        0% { 
            width: 0; 
            opacity: 0; 
            transform: scaleX(0);
        }
        50% { 
            opacity: 1; 
        }
        100% { 
            width: 100%; 
            opacity: 1; 
            transform: scaleX(1);
        }
    }
    
    @keyframes titleFadeIn {
        0% { opacity: 0; transform: translateY(20px); }
        100% { opacity: 1; transform: translateY(0); }
    }
    
    @keyframes pulse {
        0%, 100% { opacity: 0.8; }
        50% { opacity: 1; }
    }
    
    /* Echo of Our Words Styles */
    .echo-container {
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100vh;
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
        z-index: 1000;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        overflow: hidden;
    }
    
    .echo-background {
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: radial-gradient(circle at 20% 50%, rgba(255, 182, 193, 0.1) 0%, transparent 50%),
                    radial-gradient(circle at 80% 20%, rgba(255, 192, 203, 0.1) 0%, transparent 50%),
                    radial-gradient(circle at 40% 80%, rgba(255, 218, 185, 0.1) 0%, transparent 50%);
        animation: dreamyFloat 8s ease-in-out infinite;
    }
    
    @keyframes dreamyFloat {
        0%, 100% { transform: translateY(0px) rotate(0deg); }
        50% { transform: translateY(-20px) rotate(2deg); }
    }
    
    .echo-intro {
        text-align: center;
        margin-bottom: 50px;
        z-index: 10;
    }
    
    .echo-intro p {
        color: #fff;
        font-family: 'Poppins', sans-serif;
        font-size: 1.5rem;
        font-weight: 300;
        line-height: 1.6;
        opacity: 0;
        animation: fadeInUp 2s ease-out 1s forwards;
        text-shadow: 0 0 20px rgba(255, 255, 255, 0.3);
    }
    
    @keyframes fadeInUp {
        0% { opacity: 0; transform: translateY(30px); }
        100% { opacity: 1; transform: translateY(0); }
    }
    
    .floating-words {
        position: relative;
        width: 100%;
        height: 60vh;
        z-index: 10;
    }
    
    .word-item {
        position: absolute;
        color: #fff;
        font-family: 'Poppins', sans-serif;
        font-size: 1.2rem;
        font-weight: 400;
        padding: 15px 25px;
        background: rgba(255, 255, 255, 0.1);
        border: 1px solid rgba(255, 255, 255, 0.2);
        border-radius: 25px;
        backdrop-filter: blur(10px);
        cursor: pointer;
        transition: all 0.3s ease;
        opacity: 0;
        animation: wordFloat 6s ease-in-out infinite;
        text-shadow: 0 0 10px rgba(255, 255, 255, 0.3);
    }
    
    .word-item:hover {
        background: rgba(255, 255, 255, 0.2);
        transform: scale(1.1);
        box-shadow: 0 0 30px rgba(255, 255, 255, 0.4);
        z-index: 20;
    }
    
    .word-item:active {
        transform: scale(1.05);
    }
    
    @keyframes wordFloat {
        0%, 100% { transform: translateY(0px) rotate(0deg); }
        50% { transform: translateY(-15px) rotate(1deg); }
    }
    
    /* Word positioning */
    .word-item:nth-child(1) { top: 10%; left: 10%; animation-delay: 0s; animation-duration: 8s; }
    .word-item:nth-child(2) { top: 20%; right: 15%; animation-delay: 1s; animation-duration: 7s; }
    .word-item:nth-child(3) { top: 40%; left: 20%; animation-delay: 2s; animation-duration: 9s; }
    .word-item:nth-child(4) { top: 60%; right: 25%; animation-delay: 3s; animation-duration: 6s; }
    .word-item:nth-child(5) { top: 30%; left: 50%; animation-delay: 4s; animation-duration: 8s; }
    .word-item:nth-child(6) { top: 70%; left: 10%; animation-delay: 5s; animation-duration: 7s; }
    .word-item:nth-child(7) { top: 15%; left: 70%; animation-delay: 6s; animation-duration: 9s; }
    .word-item:nth-child(8) { top: 80%; right: 10%; animation-delay: 7s; animation-duration: 8s; }
    
    .echo-message {
        position: absolute;
        top: 50%;
        left: 50%;
        transform: translate(-50%, -50%);
        color: #ff6b9d;
        font-family: 'Poppins', sans-serif;
        font-size: 1.4rem;
        font-weight: 500;
        text-align: center;
        opacity: 0;
        transition: all 0.5s ease;
        z-index: 15;
        text-shadow: 0 0 20px rgba(255, 107, 157, 0.5);
    }
    
    .echo-message.show {
        opacity: 1;
        transform: translate(-50%, -50%) scale(1.1);
    }
    
    .final-convergence {
        position: absolute;
        top: 50%;
        left: 50%;
        transform: translate(-50%, -50%);
        text-align: center;
        z-index: 20;
    }
    
    .convergence-text {
        color: #fff;
        font-family: 'Poppins', sans-serif;
        font-size: 3rem;
        font-weight: 600;
        margin-bottom: 10px;
        text-shadow: 0 0 30px rgba(255, 255, 255, 0.5);
        animation: convergenceGlow 2s ease-in-out infinite alternate;
    }
    
    .convergence-signature {
        color: #ff6b9d;
        font-family: 'Poppins', sans-serif;
        font-size: 1.5rem;
        font-weight: 400;
        text-shadow: 0 0 20px rgba(255, 107, 157, 0.5);
    }
    
    @keyframes convergenceGlow {
        0% { text-shadow: 0 0 30px rgba(255, 255, 255, 0.5); }
        100% { text-shadow: 0 0 50px rgba(255, 255, 255, 0.8); }
    }
    
    .final-photo {
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: #000;
        display: flex;
        justify-content: center;
        align-items: center;
        z-index: 25;
    }
    
    .photo-placeholder {
        text-align: center;
        color: #fff;
    }
    
    .photo-text {
        font-family: 'Poppins', sans-serif;
        font-size: 1.2rem;
        margin-bottom: 30px;
        opacity: 0.7;
    }
    
    .final-birthday-message {
        font-family: 'Poppins', sans-serif;
        font-size: 2.5rem;
        font-weight: 600;
        color: #ff6b9d;
        text-shadow: 0 0 30px rgba(255, 107, 157, 0.5);
    }
    
    /* Mobile responsiveness */
    @media (max-width: 768px) {
        .echo-intro p {
            font-size: 1.2rem;
            padding: 0 20px;
        }
        
        .floating-words {
            height: 70vh;
            padding: 20px;
        }
        
        .word-item {
            font-size: 1.1rem;
            padding: 18px 25px;
            min-width: 120px;
            min-height: 50px;
            display: flex;
            align-items: center;
            justify-content: center;
            text-align: center;
            border-radius: 30px;
            box-shadow: 0 4px 15px rgba(255, 255, 255, 0.2);
        }
        
        .word-item:hover {
            transform: scale(1.15);
            box-shadow: 0 6px 25px rgba(255, 255, 255, 0.4);
        }
        
        .word-item:active {
            transform: scale(1.1);
        }
        
        /* Better mobile positioning for 8 words */
        .word-item:nth-child(1) { top: 5%; left: 5%; }
        .word-item:nth-child(2) { top: 15%; right: 5%; }
        .word-item:nth-child(3) { top: 35%; left: 10%; }
        .word-item:nth-child(4) { top: 55%; right: 10%; }
        .word-item:nth-child(5) { top: 25%; left: 50%; transform: translateX(-50%); }
        .word-item:nth-child(6) { top: 75%; left: 5%; }
        .word-item:nth-child(7) { top: 10%; left: 65%; }
        .word-item:nth-child(8) { top: 85%; right: 5%; }
        
        .echo-message {
            font-size: 1.2rem;
            padding: 15px;
            background: rgba(255, 107, 157, 0.9);
            border-radius: 15px;
            max-width: 90%;
            word-wrap: break-word;
        }
        
        .convergence-text {
            font-size: 2.5rem;
        }
        
        .convergence-signature {
            font-size: 1.2rem;
        }
        
        .final-birthday-message {
            font-size: 2rem;
            padding: 0 20px;
        }
    }
    
    /* Extra small mobile devices */
    @media (max-width: 480px) {
        .word-item {
            font-size: 1rem;
            padding: 15px 20px;
            min-width: 100px;
            min-height: 45px;
        }
        
        .echo-intro p {
            font-size: 1rem;
            padding: 0 15px;
        }
        
        .convergence-text {
            font-size: 2rem;
        }
        
        .final-birthday-message {
            font-size: 1.8rem;
        }
    }
    
    /* General mobile improvements */
    @media (max-width: 768px) {
        /* Ensure no horizontal scrolling */
        body {
            overflow-x: hidden;
        }
        
        /* Make secret code input mobile-friendly */
        .stTextInput > div > div > input {
            font-size: 16px !important;
            padding: 12px !important;
            min-height: 48px !important;
        }
        
        /* Make buttons mobile-friendly */
        .stButton > button {
            min-height: 48px !important;
            font-size: 16px !important;
            padding: 12px 24px !important;
        }
        
        /* Ensure constellation is mobile-friendly */
        .constellation-container {
            padding: 10px;
        }
        
        .constellation-instruction p {
            font-size: 0.9rem;
            padding: 8px 16px;
        }
        
        /* Make floating hearts mobile-friendly */
        .floating-heart {
            font-size: 1.5rem !important;
        }
        
        /* Improve touch targets for navigation icons */
        .nav-icon {
            min-width: 60px !important;
            min-height: 60px !important;
            font-size: 2rem !important;
            margin: 10px !important;
        }
        
        /* Make expandable sections mobile-friendly */
        .streamlit-expanderHeader {
            font-size: 1.1rem !important;
            padding: 15px !important;
        }
        
        /* Ensure proper spacing for mobile */
        .main-content {
            padding: 10px !important;
        }
        
        /* Make download button more prominent on mobile */
        .stDownloadButton > button {
            width: 100% !important;
            margin: 10px 0 !important;
        }
    }
    </style>
    
    <script>
    document.addEventListener('DOMContentLoaded', function() {
        const constellation = document.getElementById('constellationExperience');
        
        if (constellation) {
            constellation.addEventListener('click', function(e) {
                // Close constellation when clicking anywhere
                constellation.style.opacity = '0';
                constellation.style.transition = 'opacity 1s ease-in-out, height 1s ease-in-out';
                constellation.style.height = '0px';
                constellation.style.overflow = 'hidden';
                    setTimeout(function() {
                        constellation.style.display = 'none';
                        // Show Echo feature after constellation closes
                        showEchoFeature();
                    }, 1000);
            });
        }
        
        // Echo of Our Words functionality
        function showEchoFeature() {
            const echoContainer = document.getElementById('echo-container');
            if (echoContainer) {
                echoContainer.style.display = 'flex';
                
                // Show floating words after intro
                setTimeout(() => {
                    const words = document.querySelectorAll('.word-item');
                    words.forEach((word, index) => {
                        setTimeout(() => {
                            word.style.opacity = '1';
                            word.style.animation = 'wordFloat 6s ease-in-out infinite';
                        }, index * 200);
                    });
                    
                    // Add interaction listeners
                    addWordInteractions();
                }, 3000);
            }
        }
        
        function addWordInteractions() {
            const words = document.querySelectorAll('.word-item');
            const messageDiv = document.getElementById('echo-message');
            
            words.forEach(word => {
                // Desktop hover
                word.addEventListener('mouseenter', function() {
                    const message = this.getAttribute('data-message');
                    messageDiv.textContent = message;
                    messageDiv.classList.add('show');
                    
                    // Check if "Forever yours" was hovered
                    if (this.textContent.trim() === 'Forever yours') {
                        // Start convergence after a short delay
                        setTimeout(() => {
                            startConvergence();
                        }, 2000);
                    } else {
                        // Dim other words
                        words.forEach(w => {
                            if (w !== this) {
                                w.style.opacity = '0.3';
                            }
                        });
                    }
                });
                
                // Desktop mouse leave
                word.addEventListener('mouseleave', function() {
                    messageDiv.classList.remove('show');
                    
                    // Restore other words
                    words.forEach(w => {
                        w.style.opacity = '1';
                    });
                });
                
                // Mobile touch
                word.addEventListener('click', function(e) {
                    e.preventDefault();
                    const message = this.getAttribute('data-message');
                    messageDiv.textContent = message;
                    messageDiv.classList.add('show');
                    
                    // Check if "Forever yours" was clicked
                    if (this.textContent.trim() === 'Forever yours') {
                        // Start convergence
                        setTimeout(() => {
                            startConvergence();
                        }, 2000);
                    } else {
                        // Dim other words
                        words.forEach(w => {
                            if (w !== this) {
                                w.style.opacity = '0.3';
                            }
                        });
                        
                        // Restore after 3 seconds
                        setTimeout(() => {
                            messageDiv.classList.remove('show');
                            words.forEach(w => {
                                w.style.opacity = '1';
                            });
                        }, 3000);
                    }
                });
            });
        }
        
        function startConvergence() {
            const words = document.querySelectorAll('.word-item');
            const convergence = document.getElementById('final-convergence');
            const messageDiv = document.getElementById('echo-message');
            
            // Hide message
            messageDiv.classList.remove('show');
            
            // Animate words to center
            words.forEach((word, index) => {
                setTimeout(() => {
                    word.style.position = 'absolute';
                    word.style.top = '50%';
                    word.style.left = '50%';
                    word.style.transform = 'translate(-50%, -50%)';
                    word.style.transition = 'all 1s ease-in-out';
                    word.style.zIndex = '15';
                }, index * 100);
            });
            
            // Show convergence text
            setTimeout(() => {
                convergence.style.display = 'block';
                convergence.style.opacity = '0';
                convergence.style.animation = 'fadeInUp 2s ease-out forwards';
                
                // Show "Manish" signature after 2 seconds
                setTimeout(() => {
                    const signature = document.querySelector('.convergence-signature');
                    if (signature) {
                        signature.style.opacity = '0';
                        signature.style.animation = 'fadeInUp 2s ease-out forwards';
                    }
                    
                    // Show final birthday message after Manish
                    setTimeout(() => {
                        showFinalPhoto();
                    }, 2000);
                }, 2000);
            }, 2000);
        }
        
        function showFinalPhoto() {
            const convergence = document.getElementById('final-convergence');
            const photo = document.getElementById('final-photo');
            
            convergence.style.opacity = '0';
            convergence.style.transition = 'opacity 2s ease-out';
            
            setTimeout(() => {
                photo.style.display = 'flex';
                photo.style.opacity = '0';
                photo.style.animation = 'fadeInUp 3s ease-out forwards';
            }, 1000);
        }
    });
    </script>
    """, height=800)


# Footer
st.markdown("""
<div style="text-align: center; margin-top: 4rem; padding: 2rem; color: #2c3e50; font-family: 'Poppins', sans-serif;">
    <p style="font-size: 1.5rem; margin-bottom: 1rem; font-family: 'Dancing Script', cursive; font-weight: 600;">
        "In all the world, there is no heart for me like yours.<br>
        In all the world, there is no love for you like mine."
    </p>
    <p style="margin-top: 2rem; font-size: 1.1rem; font-weight: 500;">
        Made with 💕 for the most amazing woman in the world
    </p>
</div>
""", unsafe_allow_html=True)

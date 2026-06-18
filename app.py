import streamlit as st

st.set_page_config(
    page_title="TeenShield",
    page_icon="🛡",
    layout="centered"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700&display=swap');

* { font-family: 'Poppins', sans-serif; }

.hero {
    background: linear-gradient(135deg, #667eea, #764ba2);
    color: white;
    padding: 40px;
    border-radius: 20px;
    text-align: center;
    margin-bottom: 25px;
}
.hero h1 { font-size: 48px; margin: 0; }
.hero p { font-size: 18px; opacity: 0.9; }

.card {
    background: white;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    margin: 10px 0;
    border-left: 5px solid #667eea;
    transition: transform 0.2s;
}
.card:hover { transform: translateX(5px); }
.card h3 { margin: 0 0 5px 0; color: #333; }
.card p { margin: 0; color: #666; font-size: 14px; }

.emergency {
    background: linear-gradient(135deg, #ff416c, #ff4b2b);
    color: white;
    padding: 20px;
    border-radius: 15px;
    text-align: center;
    font-size: 20px;
    font-weight: bold;
    margin: 20px 0;
}

.stat-box {
    background: #f8f9fa;
    padding: 20px;
    border-radius: 15px;
    text-align: center;
    border: 2px solid #667eea;
}
.stat-box h2 { color: #667eea; font-size: 36px; margin: 0; }
.stat-box p { color: #666; margin: 5px 0 0 0; }

.quote {
    background: linear-gradient(135deg, #f093fb, #f5576c);
    color: white;
    padding: 25px;
    border-radius: 15px;
    text-align: center;
    font-size: 18px;
    font-style: italic;
    margin: 20px 0;
}
</style>
""", unsafe_allow_html=True)

# Hero section
st.markdown("""
<div class="hero">
    <h1>🛡 TeenShield</h1>
    <p><b>Know It. Stop It. Stay Safe.</b></p>
    <p>Your safe space to learn, understand, and protect yourself.</p>
</div>
""", unsafe_allow_html=True)

# Language selector
lang = st.selectbox("🌐 Choose your language", ["English", "Tamil", "Hindi", "Telugu", "Malayalam"])
st.session_state['lang'] = lang

# Emergency banner
st.markdown("""
<div class="emergency">
    🚨 In danger right now? Call CHILDLINE: 1098 (Free • 24/7 • Confidential)
</div>
""", unsafe_allow_html=True)

st.divider()

# Stats to raise awareness
st.subheader("📊 Did You Know?")
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("""
    <div class="stat-box">
        <h2>53%</h2>
        <p>of children in India face some form of sexual abuse</p>
    </div>
    """, unsafe_allow_html=True)
with col2:
    st.markdown("""
    <div class="stat-box">
        <h2>70%</h2>
        <p>of cases go unreported because teens don't know what to do</p>
    </div>
    """, unsafe_allow_html=True)
with col3:
    st.markdown("""
    <div class="stat-box">
        <h2>1098</h2>
        <p>is the free helpline number available 24/7 for children</p>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# Quote
st.markdown("""
<div class="quote">
    "It is NEVER your fault. You have the right to be safe, respected, and heard."
</div>
""", unsafe_allow_html=True)

st.divider()

# Features
st.subheader("🛡 What TeenShield Offers You")

col1, col2 = st.columns(2)
with col1:
    st.markdown("""<div class="card"><h3>🎓 Learn & Understand</h3>
    <p>What is harassment? How to recognize it? Real situations explained simply.</p></div>""", unsafe_allow_html=True)

    st.markdown("""<div class="card"><h3>❓ Is This Wrong?</h3>
    <p>Not sure if what happened is okay? Answer simple questions and find out.</p></div>""", unsafe_allow_html=True)

    st.markdown("""<div class="card"><h3>📱 Online Safety</h3>
    <p>Cyberbullying, inappropriate messages, social media safety tips.</p></div>""", unsafe_allow_html=True)

    st.markdown("""<div class="card"><h3>💬 How to Say No</h3>
    <p>Scripts and tips to confidently say no in uncomfortable situations.</p></div>""", unsafe_allow_html=True)

    st.markdown("""<div class="card"><h3>⚖️ Your Legal Rights</h3>
    <p>POCSO Act explained in simple teen language. You ARE protected by law.</p></div>""", unsafe_allow_html=True)

with col2:
    st.markdown("""<div class="card"><h3>🤝 Who Can I Tell?</h3>
    <p>How to identify a trusted adult and what to say to them.</p></div>""", unsafe_allow_html=True)

    st.markdown("""<div class="card"><h3>🚨 Get Help Now</h3>
    <p>Emergency numbers, helplines, and what to do in a crisis.</p></div>""", unsafe_allow_html=True)

    st.markdown("""<div class="card"><h3>👥 Peer Pressure</h3>
    <p>How to handle pressure from friends and say no without fear.</p></div>""", unsafe_allow_html=True)

    st.markdown("""<div class="card"><h3>💪 Stay Strong</h3>
    <p>You are not alone. Mental health tips and survivor stories.</p></div>""", unsafe_allow_html=True)

    st.markdown("""<div class="card"><h3>🧠 Quiz</h3>
    <p>Test your knowledge and learn through fun interactive questions.</p></div>""", unsafe_allow_html=True)

st.divider()
st.markdown("""
<div style='text-align:center; color:#888; font-size:13px;'>
    🔒 TeenShield is 100% private. We don't store any personal information.<br>
    Built with ❤️ to protect every teenager in India | 👈 Use sidebar to explore
</div>
""", unsafe_allow_html=True)
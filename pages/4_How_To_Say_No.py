import streamlit as st
st.set_page_config(page_title="How To Say No", page_icon="💬")
st.title("💬 How To Say No")
st.write("Saying NO is your right. Here is how to do it confidently.")
st.divider()
st.subheader("3 Golden Rules")
col1,col2,col3 = st.columns(3)
with col1: st.info("🗣 Say it clearly - Do not whisper. Say NO loud and clear.")
with col2: st.info("👀 Look them in the eye - Eye contact shows you are serious.")
with col3: st.info("🚶 Walk away - You do not owe anyone an explanation.")
st.divider()
st.subheader("What To Say - Real Scripts")
with st.expander("Someone touches you without permission"):
    st.write("Say: Stop! Do not touch me. If you touch me again I will report you.")
with st.expander("Someone sends inappropriate messages"):
    st.write("Say: I do not want messages like this. Stop immediately. Then block and report.")
with st.expander("A friend pressures you"):
    st.write("Say: No. I am not comfortable with this. Real friends do not pressure each other.")
with st.expander("An adult asks you to keep a secret"):
    st.write("Say: I do not keep secrets from my parents. Then tell immediately.")
st.divider()
st.subheader("Practice Quiz")
s1 = st.radio("A classmate keeps touching your hair after you asked them to stop. What do you do?", ["Ignore it","Say loudly: Stop touching me. I do not like it.","Feel embarrassed and do nothing"])
s2 = st.radio("Someone online asks for your photo. What do you do?", ["Send it because they seem nice","Ignore and do not reply","Block, do not send, and tell a trusted adult"])
if st.button("Check My Answers", use_container_width=True):
    score = 0
    if s1 == "Say loudly: Stop touching me. I do not like it.": score += 1
    if s2 == "Block, do not send, and tell a trusted adult": score += 1
    if score == 2: st.success("Perfect! You know exactly what to do!")
    else: st.warning("Review the scripts above. Your safety always comes first.")

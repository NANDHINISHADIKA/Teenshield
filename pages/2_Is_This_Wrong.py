import streamlit as st
st.set_page_config(page_title="Is This Wrong?", page_icon="❓")
st.title("❓ Is This Wrong?")
st.info("This is completely private. Your answers are not saved.")
st.divider()
q1 = st.radio("1. Did someone touch you in a way that made you uncomfortable?", ["No", "Yes"], index=0)
q2 = st.radio("2. Did someone say something sexual or dirty to you?", ["No", "Yes"], index=0)
q3 = st.radio("3. Did someone send you inappropriate photos or messages?", ["No", "Yes"], index=0)
q4 = st.radio("4. Did someone pressure you to do something you did not want?", ["No", "Yes"], index=0)
q5 = st.radio("5. Did someone ask you to keep a scary secret?", ["No", "Yes"], index=0)
q6 = st.radio("6. Did someone threaten or blackmail you?", ["No", "Yes"], index=0)
q7 = st.radio("7. Did what happened make you feel scared or ashamed?", ["No", "Yes"], index=0)
st.divider()
if st.button("Check My Situation", use_container_width=True):
    yes_count = [q1,q2,q3,q4,q5,q6,q7].count("Yes")
    if yes_count == 0:
        st.success("You seem to be in a safe situation. But always trust your feelings.")
    elif yes_count <= 2:
        st.warning("Something concerning may have happened. This is NOT your fault. Talk to a trusted adult or call 1098.")
    else:
        st.error("What happened to you is NOT okay. This is 100% NOT your fault.")
        st.error("Call Childline 1098 or Police 100 immediately.")

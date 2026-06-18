import streamlit as st
st.set_page_config(page_title="Quiz", page_icon="🧠")
st.title("🧠 Safety Quiz")
st.info("This quiz is private. Your answers are not saved anywhere.")
st.divider()
questions = [
{"q":"1. Someone online asks for your photo and offers a gift. What do you do?","options":["Send the photo","Ignore and block them","Ask what gift first"],"answer":"Ignore and block them","exp":"No gift is worth sharing your photo. This is grooming. Block and tell a trusted adult."},
{"q":"2. A classmate touches you without permission. What do you say?","options":["Say nothing","Say loudly: Stop! Do not touch me.","Walk away quietly"],"answer":"Say loudly: Stop! Do not touch me.","exp":"Speak up clearly. You have the right to your body."},
{"q":"3. If something bad happens to you, whose fault is it?","options":["Your fault","The person who did it - never yours","Depends on situation"],"answer":"The person who did it - never yours","exp":"It is NEVER your fault. The abuser is always responsible."},
{"q":"4. What is the Childline number in India?","options":["100","181","1098"],"answer":"1098","exp":"1098 is free, 24/7, and confidential."},
{"q":"5. Which law protects children from sexual abuse in India?","options":["IPC 420","POCSO Act 2012","IT Act 2000"],"answer":"POCSO Act 2012","exp":"POCSO protects anyone under 18 in India."},
{"q":"6. Someone threatens to share your photo. What do you do?","options":["Do what they say","Screenshot and tell a trusted adult","Delete social media"],"answer":"Screenshot and tell a trusted adult","exp":"This is blackmail and a crime. Screenshot, tell an adult, call 1098."},
{"q":"7. If the first person you tell does not believe you, what do you do?","options":["Give up","Tell another adult or call Childline 1098","Assume you were wrong"],"answer":"Tell another adult or call Childline 1098","exp":"One person reaction does not decide the truth. Keep telling until someone helps."},
]
answers = []
for i,q in enumerate(questions):
    st.markdown("**" + q["q"] + "**")
    choice = st.radio("", q["options"], key="q"+str(i), index=None, label_visibility="collapsed")
    answers.append((choice, q["answer"], q["exp"]))
    st.write("")
st.divider()
if st.button("Submit Quiz", use_container_width=True):
    if any(a[0] is None for a in answers):
        st.warning("Please answer all questions before submitting.")
    else:
        score = sum(1 for c,a,_ in answers if c==a)
        for i,(c,a,exp) in enumerate(answers):
            if c==a: st.success("Q" + str(i+1) + " Correct! " + exp)
            else: st.error("Q" + str(i+1) + " Wrong. Correct: " + a + ". " + exp)
        st.divider()
        if score==7: st.success("Perfect 7/7! You are fully prepared!")
        elif score>=5: st.success("Great job " + str(score) + "/7! Keep learning.")
        else: st.warning("Score " + str(score) + "/7. Read through the app again!")

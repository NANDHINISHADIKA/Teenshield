import os

os.makedirs('pages', exist_ok=True)

# Page 1
with open('pages/1_Learn.py', 'w', encoding='utf-8') as f:
    f.write("""import streamlit as st
st.set_page_config(page_title="Learn", page_icon="🎓")
st.title("🎓 Learn and Understand")
st.divider()
st.subheader("What is Sexual Harassment?")
st.write("Sexual harassment is any unwanted behaviour that makes you feel uncomfortable, scared, or unsafe. It is NEVER your fault.")
st.divider()
st.subheader("Types of Harassment")
st.warning("Physical: Unwanted touching or contact you did not agree to")
st.warning("Verbal: Sexual comments or dirty jokes about your body")
st.warning("Online: Inappropriate photos or messages sent to you")
st.warning("Emotional: Pressuring or blackmailing you")
st.divider()
st.subheader("Real Situations")
with st.expander("A classmate keeps messaging you after you said stop"):
    st.write("YES - This is harassment. You said no and they did not respect it.")
with st.expander("A stranger asks for your photo online"):
    st.write("YES - Block and report immediately.")
with st.expander("Someone gives you gifts and asks to meet secretly"):
    st.write("YES - This is dangerous. Tell a trusted adult immediately.")
st.divider()
st.subheader("Myths vs Facts")
st.error("Myth: Only girls get harassed")
st.success("Fact: Boys and all genders can be victims too")
st.error("Myth: It is your fault")
st.success("Fact: It is NEVER your fault")
st.error("Myth: Telling someone makes it worse")
st.success("Fact: Telling someone is the bravest thing you can do")
st.divider()
st.success("Go to Is This Wrong in the sidebar to check your situation!")
""")

# Page 2
with open('pages/2_Is_This_Wrong.py', 'w', encoding='utf-8') as f:
    f.write("""import streamlit as st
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
""")

# Page 3
with open('pages/3_Online_Safety.py', 'w', encoding='utf-8') as f:
    f.write("""import streamlit as st
st.set_page_config(page_title="Online Safety", page_icon="📱")
st.title("📱 Online Safety")
st.divider()
st.subheader("Warning Signs Online")
st.error("🚩 Stranger sends friend request and chats too friendly")
st.error("🚩 Someone asks for your photos or videos")
st.error("🚩 Online friend offers gifts or money")
st.error("🚩 Someone asks you to keep chat secret from parents")
st.error("🚩 Older person says they love you and wants to meet")
st.error("🚩 Someone threatens to share your photos")
st.divider()
st.subheader("Platform Safety Tips")
with st.expander("Instagram"):
    st.write("Keep account private. Do not accept requests from strangers. Never share your location. Block anyone who sends inappropriate messages.")
with st.expander("WhatsApp"):
    st.write("Do not join unknown groups. Do not open links from unknown numbers. Never send personal photos to anyone.")
with st.expander("Online Games"):
    st.write("Never share your real name or address in games. Do not voice chat with strangers. Report players who use bad language.")
st.divider()
st.subheader("Your Online Safety Rules")
st.success("Never share your address, school name or phone number online")
st.success("Your photos are yours - never send them to anyone")
st.success("If something online makes you uncomfortable, tell an adult")
st.success("Block and report anyone who bothers you")
st.success("Real friends do not pressure you online")
st.error("Being harassed online? Call CHILDLINE 1098")
""")

# Page 4
with open('pages/4_How_To_Say_No.py', 'w', encoding='utf-8') as f:
    f.write("""import streamlit as st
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
""")

# Page 5
with open('pages/5_Your_Rights.py', 'w', encoding='utf-8') as f:
    f.write("""import streamlit as st
st.set_page_config(page_title="Your Rights", page_icon="⚖️")
st.title("⚖️ Your Legal Rights")
st.write("The law is on your side. Here is what it says in simple words.")
st.divider()
st.subheader("What is POCSO?")
st.info("POCSO stands for Protection of Children from Sexual Offences Act 2012. It is a special Indian law made only to protect children and teenagers under 18 from sexual abuse and harassment. Any sexual act against a person under 18 is a crime - no matter who did it.")
st.divider()
st.subheader("Your Rights")
st.success("Right to Say No: You can refuse any touch, comment or act that makes you uncomfortable.")
st.success("Right to Be Believed: When you report, the law requires adults to take you seriously.")
st.success("Right to Privacy: Your name must be kept confidential during a POCSO case.")
st.success("Right to Free Legal Help: You do not need money to get justice.")
st.success("Right to Protection: The law protects you from being threatened by the accused.")
st.divider()
st.subheader("Myths vs Facts About Reporting")
st.error("Myth: Reporting will get me in trouble too")
st.success("Fact: If you are the victim, you will never be punished for reporting.")
st.error("Myth: Police will tell everyone")
st.success("Fact: Your identity is legally protected under POCSO.")
st.error("Myth: I need proof or it will not matter")
st.success("Fact: Your statement matters. You are not required to have proof.")
st.error("CHILDLINE 1098 | POLICE 100 | CYBER CRIME cybercrime.gov.in")
""")

# Page 6
with open('pages/6_Who_To_Tell.py', 'w', encoding='utf-8') as f:
    f.write("""import streamlit as st
st.set_page_config(page_title="Who To Tell", page_icon="🤝")
st.title("🤝 Who Can I Tell?")
st.write("Telling someone is the bravest step. Here is how to find the right person.")
st.divider()
st.subheader("What Makes Someone a Trusted Adult?")
st.info("A trusted adult listens without judging, has never made you feel scared, keeps their promises, takes you seriously, and makes you feel calm and safe. It does NOT have to be a parent.")
st.divider()
st.subheader("Who Could It Be?")
st.warning("Parent or Guardian: Often the first choice but not always possible - and that is okay.")
st.warning("A Relative: An aunt, uncle, grandparent or older cousin you feel safe with.")
st.warning("Teacher or Counselor: Teachers are trained to help and many schools have a counselor.")
st.warning("School Nurse or Doctor: Medical staff are trained to listen calmly.")
st.warning("Childline Counselor: If no adult feels safe to tell, trained people at 1098 are always ready.")
st.divider()
st.subheader("How To Start the Conversation")
st.info("Something happened and I need to tell you.")
st.info("Can we talk somewhere private? It is important.")
st.info("I am scared to say this but I need your help.")
st.info("Something is bothering me and I think it is serious.")
st.divider()
st.subheader("What If They Do Not Believe Me?")
st.warning("Do not stop. Tell another trusted adult. Call Childline 1098 - they are trained to listen and believe you.")
st.error("No one feels safe to tell? Call CHILDLINE 1098 - Free, 24/7, Confidential")
""")

# Page 7
with open('pages/7_Get_Help.py', 'w', encoding='utf-8') as f:
    f.write("""import streamlit as st
st.set_page_config(page_title="Get Help Now", page_icon="🚨")
st.title("🚨 Get Help Now")
st.error("IN IMMEDIATE DANGER? CALL POLICE 100")
st.divider()
st.subheader("Emergency Helplines")
st.error("📞 1098 - Childline - Free, 24/7, Confidential help for anyone under 18")
st.error("📞 100 - Police - For immediate danger or emergencies")
st.error("📞 181 - Women Helpline - 24/7 support for women and girls")
st.error("📞 112 - National Emergency Number")
st.error("📞 1930 - Cyber Crime Helpline - Report online harassment or blackmail")
st.error("📞 9152987821 - iCall Mental Health Helpline - Free support")
st.divider()
st.subheader("What To Do Right Now")
st.warning("Get to a safe place away from the person hurting you")
st.warning("Tell a trusted adult immediately")
st.warning("Do not delete any messages or chats - they can help later")
st.warning("If in immediate danger call 100 or 112 right away")
st.warning("You do not need everything figured out - just take the first step")
st.divider()
st.subheader("What Happens When You Call Childline 1098?")
st.info("A trained counselor answers - not police, not your school. They listen calmly and will not judge you. The call is confidential. You are in control of what you share.")
st.success("Asking for help is not weakness - it is courage. You are not alone.")
""")

# Page 8
with open('pages/8_Peer_Pressure.py', 'w', encoding='utf-8') as f:
    f.write("""import streamlit as st
st.set_page_config(page_title="Peer Pressure", page_icon="👥")
st.title("👥 Peer Pressure")
st.write("Real friends do not make you choose between them and your comfort.")
st.divider()
st.subheader("What Is Peer Pressure?")
st.info("Peer pressure happens when friends push you to do something you do not want to do. Real friendship never depends on you saying yes to something that makes you uncomfortable.")
st.divider()
st.subheader("Common Pressure Situations")
with st.expander("Send a photo, everyone does it"):
    st.write("No, not everyone does. Your photos are yours. You never owe them to anyone.")
with st.expander("Do not tell anyone, it is our secret"):
    st.write("Secrets that make you scared or guilty are not okay to keep.")
with st.expander("You are no fun if you do not join us"):
    st.write("Being fun is never worth your safety. A real friend respects your no.")
with st.expander("If you trusted me you would do it"):
    st.write("Trust is never proven by doing something that makes you uncomfortable.")
st.divider()
st.subheader("How To Handle Peer Pressure")
st.success("No, I am not comfortable with that.")
st.success("That is not something I want to do.")
st.success("If you are really my friend you will understand my no.")
st.success("I do not want to talk about it. Let us change the topic.")
st.divider()
st.subheader("When Peer Pressure Becomes Harassment")
st.error("If a friend repeatedly pressures you about anything sexual, threatens you, or blackmails you - that is harassment. Tell a trusted adult and get help.")
st.error("Being pressured or blackmailed? Call CHILDLINE 1098")
""")

# Page 9
with open('pages/9_Stay_Strong.py', 'w', encoding='utf-8') as f:
    f.write("""import streamlit as st
import random
st.set_page_config(page_title="Stay Strong", page_icon="💪")
st.title("💪 Stay Strong")
st.write("You are not alone. You are brave. You deserve to heal.")
st.divider()
st.subheader("You Are Not Alone")
st.info("If something bad has happened to you, your feelings - fear, shame, anger, confusion - are all completely normal. You do not have to be okay right away. What happened to you does not define who you are.")
st.divider()
st.subheader("Stories of Strength")
st.warning("🌟 Priya, 15 - Chennai: A boy in my class kept sending me messages that made me uncomfortable. Finally I told my school counselor. She believed me immediately. Telling someone was the best decision I ever made.")
st.warning("🌟 Arjun, 14 - Hyderabad: An older man kept giving me gifts and asking me to come to his house. Something felt wrong. I told my uncle and he took it seriously. I am glad I spoke up.")
st.warning("🌟 Meera, 16 - Mumbai: Someone shared an inappropriate photo of me in a WhatsApp group. My friend convinced me to call 1098. The counselor was so calm and kind. Help is real and it works.")
st.divider()
st.subheader("Taking Care of Your Mind")
st.success("Talk about it: You do not have to carry this alone. Talking to someone helps.")
st.success("Write it out: If speaking feels hard, try writing in a journal.")
st.success("Breathe slowly: Breathe in for 4 counts, hold for 4, breathe out for 4. Repeat 5 times.")
st.success("Let yourself feel: Anger, sadness and fear are okay. Healing is not linear.")
st.divider()
st.subheader("Say This To Yourself")
affirmations = ["I am not what happened to me.","I deserve to be safe, respected, and heard.","My feelings are valid.","I am brave for still being here.","This is not my fault.","I will heal at my own pace."]
if st.button("Give Me a Strength Reminder", use_container_width=True):
    st.success("✨ " + random.choice(affirmations))
st.error("In crisis? Call iCall 9152987821 or Childline 1098")
""")

# Page 10
with open('pages/10_Quiz.py', 'w', encoding='utf-8') as f:
    f.write("""import streamlit as st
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
""")

print("All 10 pages created successfully!")

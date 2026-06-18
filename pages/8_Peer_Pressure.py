import streamlit as st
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

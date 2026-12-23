
import streamlit as st

st.title('STUDENT SURVEY')
st.header('ai usage in students school life')
st.write("sans smir ok!")

question2 = None
question3 = None
question4 = None
question5 = None
question6 = None

question1 = st.radio(
    "**Do you use AI for school?**",
    ["Yes", "No"]
)

if question1 == "Yes":
    st.write("Great!")

    question2 = st.radio(
        "**How much do you use AI in school?**",
        ["A lot", "Not very often", "Almost never", "Never"]
    )

    st.write('noted')

    question3 = st.radio(
        '**do you understand the concepts or simply copying the answers**',
        ['understand the concepts', 'simply copying the answers']
    )

    st.write('got it')

    question4 = st.radio("**do you trust ai**", ["Yes", "No"])

    if question4 == 'Yes':
        st.write('GOT IT!')
    else:
        st.write('got it')

elif question1 == "No":
    st.write("That's fine!")

question5 = st.radio(
    "**do you study alot outside of school(be honest)**",
    ["Yes", "No"]
)

if question5 == 'No':
    st.write('that is fine')
else:
    st.write('fantastic!')

question6 = st.number_input(
    '**How many hours do you study?**',
    min_value=0,
    step=1
)

if question6 == 0:
    st.write("No study hours recorded.")
else:
    st.write("Noted!")

if st.button('submit my answers'):

    report = f"""
====================================
          STUDENT SURVEY REPORT
====================================

1. AI usage: {question1}

2. Frequency of AI usage: {question2}

3. Main purpose: {question3}

4. Trust in AI: {question4}

5. Study habits: {question5}

6. Daily study hours: {question6}

====================================
          END OF REPORT
====================================
"""

    st.write(report)
    st.success('thank you for participating')

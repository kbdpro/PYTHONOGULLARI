import os
import random
import streamlit as st

folder = os.path.dirname(os.path.abspath(__file__))
die = os.path.join(folder, 'gaster-vanish.mp3')
blackhole = os.path.join(folder, 'bell.mp3')
jackpot = os.path.join(folder, 'jackpot.mp3')

st.title("MegaCalc")
st.markdown("<style>.stAudio { display: none; }</style>", unsafe_allow_html=True)

opr = st.selectbox("Select The Operation", [
"Addition (+)",
"Subtraction (-)",
"Multiplication (*)",
"Division (/)"
])
number1 = st.number_input("Enter First Number", value=0)
number2 = st.number_input("Enter Second Number", value=0)

if st.button("calculate"):
    if opr == "Addition (+)":
        result = number1 + number2
    elif opr == "Subtraction (-)":
        result = number1 - number2
    elif opr == "Multiplication (*)":
        result = number1 * number2
    else:
        if number2 == 0:
            st.error("ZERO DIVISION CANON EVENT. the universe just collapsed")
            st.stop()
        result = number1 / number2

    if random.random() < 0.20:
        erased = random.randint(1, 50)
        result -= erased
        st.warning(f"CHAOS EVENT {erased} of your result was erased from the universe")

    if random.random() < 0.35:
        died = random.randint(1, 10)
        result -= died
        st.warning(f"{died} of your result died🕊️🕊️")
        st.audio(die, autoplay=True)

    if random.random() < 0.15:
        tax = result * 0.20
        result -= tax
        st.warning("TAX COLLECTOR. The math government took 20%" + "of your result")

    if random.random() < 0.05:
        result = 0
        st.snow()
        st.warning("everything was sucked into the void")
        st.audio(blackhole, autoplay=True)

    if random.random() < 0.10:
        result *= 999
        st.balloons()
        st.warning("JACKPOOOOT!!! YOUR RESULT JUST GOT 999x BIGGER!")
        st.audio(jackpot, autoplay=True)
    st.success(f"Result: {result}")
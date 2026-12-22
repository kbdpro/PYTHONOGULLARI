import os
from playsound import playsound
import random
import streamlit as st

folder = os.path.dirname(os.path.abspath(__file__))
sound_path = os.path.join(folder, 'gaster-vanish.mp3')

st.title("MegaCalc")

opr = st.selectbox("Select The Operation", [
"Addition (+)",
"Subraction (-)",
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
            st.stop
        result = number1 / number2

    if random.randint(1, 5) == 1:
        erased = random.randint(1, 50)
        result -= erased
        st.warning(f"CHAOS EVENT {erased} of your result was erased from the universe")

    if random.randint (1, 5) == 1:
        died = random.randint(1, 10)
        result -= died
        st.warning(f"{died} of your result died🕊️🕊️")
        playsound(sound_path)  

    st.success(f"Result: {result}")
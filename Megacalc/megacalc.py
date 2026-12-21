import random
import streamlit as st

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

    st.success(f"Result: {result}")
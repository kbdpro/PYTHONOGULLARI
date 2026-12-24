import math
import os
import random
import streamlit as st

st.set_page_config(page_title="MegaCalc", layout="centered")

folder = os.path.dirname(os.path.abspath(__file__))
die = os.path.join(folder, 'gaster-vanish.mp3')
blackhole = os.path.join(folder, 'bell.mp3')
jackpot = os.path.join(folder, 'jackpot.mp3')
secret = os.path.join(folder, 'zelda-secret.mp3')

st.title("MegaCalc")
st.markdown("<style>.stAudio { display: none; }</style>", unsafe_allow_html=True)

sound_on = st.sidebar.toggle("Sound Effects", value=True)

def play_sfx(file):
    if sound_on:
        st.audio(file, autoplay=True)

if "achievements" not in st.session_state:
    st.session_state.achievements = set()
if "calc_count" not in st.session_state:
    st.session_state.calc_count = 0

def unlock(name):
    if name not in st.session_state.achievements:
        st.session_state.achievements.add(name)
        st.toast(f"🏆 Achievement Unlocked: {name}!")

chaos = st.slider("Chaos Intensity (%)", 0, 100, 50)
tab1, tab2 = st.tabs(["Basic Chaos", "Chaos Graph"])
mult = chaos / 50

if chaos == 0:
    st.info("Boring. No chaos events")
elif chaos == 100:
    st.error("Double chaos chance!")

opr = st.selectbox("Select The Operation", [
"Addition (+)",
"Subtraction (-)",
"Multiplication (*)",
"Division (/)"
])
number1 = st.number_input("Enter First Number", value=0)
number2 = st.number_input("Enter Second Number", value=0)

if st.button("Calculate"):
    st.session_state.calc_count += 1
    if st.session_state.calc_count >= 10:
        unlock("Chaos Addict")
    if chaos == 100:
        unlock("No Mercy Legend")
    
    if opr == "Addition (+)":
        result = number1 + number2
    elif opr == "Subtraction (-)":
        result = number1 - number2
    elif opr == "Multiplication (*)":
        result = number1 * number2
    else:
        if number2 == 0:
            unlock("Universe Destroyer")
            st.error("ZERO DIVISION CANON EVENT. The universe just collapsed")
            st.stop()
        result = number1 / number2

    @st.cache_data
    def load_sound(path):
        with open(path, "rb") as f:
            return f.read()

    if random.random() < 0.20 * mult:
        erased = random.randint(1, 50)
        result -= erased
        st.warning(f"CHAOS EVENT {erased} of your result was erased from the universe")

    if random.random() < 0.35 * mult:
        unlock("Grim Reaper")
        died = random.randint(1, 10)
        result -= died
        st.warning(f"{died} of your result died🕊️🕊️")
        play_sfx(die, autoplay=True)

    if random.random() < 0.15 * mult:
        unlock("Tax Victim")
        tax = result * 0.20
        result -= tax
        st.warning("TAX COLLECTOR. The math government took 20%" + "of your result")

    if random.random() < 0.05 * mult:
        unlock("Void Survivor")
        result = 0
        st.snow()
        st.warning("everything was sucked into the void")
        play_sfx(blackhole, autoplay=True)

    if random.random() < 0.10 * mult:
        unlock("JAACKPOOOOOOT!!!!!")
        result *= 999
        st.balloons()
        st.warning("JACKPOOOOT!!! YOUR RESULT JUST GOT 999x BIGGER!")
        play_sfx(jackpot, autoplay=True)
    st.success(f"Result: {result}")

    if random.random() < 0.10 * mult:
        unlock("Cloned")
        result = int(str(abs(int(result))) * 2)
        st.warning("Your Number Just cloned itself.")

    if random.random() < 0.08 * mult:
        unlock("Rejected By Math")
        st.error("I'm too tired to calculate this. Do it yourself")
        st.stop()

    if random.random() < 0.10 * mult:
        unlock("Broke")
        result = round(result / 100, 4)
        st.warning("📉Market Crash. Your result lost 99%" + "of its value!")

    if random.random() < 0.12 * mult:
        unlock("Uno Reverse")
        result = -result
        st.warning("Your result flipped to the opposide side")

    if random.random() < 0.08 * mult:
        unlock("Abducted")
        result = 404
        st.warning("Your Result is missing (Error 404)")

    if random.random() < 0.001 * mult:
        unlock("SECRET: Error 000")
        result = 000
        st.warning("0023235w823awwdd9a4xw2384xwxwwaawx")

    if random.random() < 0.01 * mult:
        unlock("What?")
        result = 1
        st.warning("I Think There Is A Problem?")

    if random.random() < 0.00000000001 * mult:
        unlock("")
        result = ("November 26")
        st.warning("YOOO!!! WHAT A BIG SURPRISE, YOU CELEBRATED MY BIRTHDAY!!!")
        
with st.sidebar:
    st.header("🏆 Achievements")
    st.write(f"Unlocked: **{len(st.session_state.achievements)} / 7**")
    for ach in sorted(st.session_state.achievements):
        st.success(f"🏅 {ach}")

with tab2:
    st.subheader("Chaos Graph Plotter")
    func = st.selectbox("Choose a function", ["y = x²", "y = x³", "y = sin(x)", "y = 2x + 1"])
    points = st.slider("Number of points", 10, 100, 40)

    if st.button("Draw Graph"):
        xs = range(-points // 2, points // 2)
        ys = []

        earthqueke = random.random() < 0.35 * mult
        if earthqueke:
            unlock("Earthqueke Survivor")
            st.error("EARTHQUEKE EVENT! The graph is shaking")

        for x in xs:
            if func == "y = x²":
                y = x ** 2
            elif func == "y = x³":
                y = x ** 3
            elif func == "y = sin(x)":
                y = math.sin(x / 3) * 10
            else:
                y = 2 * x + 1

            if earthqueke:
                y += random.uniform(-25, 25)
            ys.append(y)

        st.line_chart(ys)
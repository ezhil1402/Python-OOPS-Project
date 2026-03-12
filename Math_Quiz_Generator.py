import streamlit as st
import random
import math
from abc import ABC, abstractmethod


# -------------------------
# Abstract Class
# -------------------------
class Question(ABC):

    def __init__(self, difficulty):
        self.difficulty = difficulty
        self._answer = None

    @abstractmethod
    def generate(self):
        pass

    def check_answer(self, user_answer):
        try:
            return abs(float(user_answer) - self._answer) < 0.01
        except:
            return False


# -------------------------
# Math Question Class
# -------------------------
class MathQuestion(Question):

    def __init__(self, difficulty, qtype):
        super().__init__(difficulty)
        self.qtype = qtype
        self.question_text = ""

    def get_range(self):

        if self.difficulty == "Easy":
            return 1, 10
        elif self.difficulty == "Moderate":
            return 10, 50
        else:
            return 50, 100

    def generate(self):

        low, high = self.get_range()

        if self.qtype == "Addition":
            a = random.randint(low, high)
            b = random.randint(low, high)
            self._answer = a + b
            self.question_text = f"{a} + {b}"

        elif self.qtype == "Subtraction":
            a = random.randint(low, high)
            b = random.randint(low, high)
            self._answer = a - b
            self.question_text = f"{a} - {b}"

        elif self.qtype == "Multiplication":
            a = random.randint(low, high)
            b = random.randint(low, high)
            self._answer = a * b
            self.question_text = f"{a} × {b}"

        elif self.qtype == "Division":
            a = random.randint(low, high)
            b = random.randint(1, 10)
            self._answer = round(a / b, 2)
            self.question_text = f"{a} ÷ {b}"

        elif self.qtype == "Square":
            a = random.randint(low, high)
            self._answer = a ** 2
            self.question_text = f"{a}²"

        elif self.qtype == "Square Root":
            a = random.randint(low, high)
            self._answer = round(math.sqrt(a), 2)
            self.question_text = f"√{a}"

        elif self.qtype == "Logarithm":
            a = random.choice([10, 100, 1000])
            self._answer = math.log10(a)
            self.question_text = f"log10({a})"

        elif self.qtype == "Exponential":
            a = random.randint(2, 5)
            b = random.randint(2, 4)
            self._answer = a ** b
            self.question_text = f"{a}^{b}"

        return self.question_text


# -------------------------
# Player Class
# -------------------------
class Player:

    def __init__(self, name):
        self.name = name
        self.__score = 0

    def add_score(self):
        self.__score += 1

    def get_score(self):
        return self.__score


# -------------------------
# UI
# -------------------------

st.title("🧠 Math Quiz Generator")

name = st.text_input("Enter your Name")

difficulty = st.selectbox(
    "Select Difficulty Level",
    ["Easy", "Moderate", "Hard"]
)

qtype = st.selectbox(
    "Select Question Type",
    ["Addition","Subtraction","Multiplication","Division",
     "Square","Square Root","Logarithm","Exponential"]
)

num_questions = st.slider("Number of Questions",1,20,5)

start = st.button("Start Quiz")


# -------------------------
# SESSION STATE
# -------------------------

if "questions" not in st.session_state:
    st.session_state.questions = []

if "answers" not in st.session_state:
    st.session_state.answers = []

if start:

    st.session_state.questions = []
    st.session_state.answers = []

    for _ in range(num_questions):

        q = MathQuestion(difficulty, qtype)
        q.generate()
        st.session_state.questions.append(q)


# -------------------------
# QUIZ DISPLAY
# -------------------------

if st.session_state.questions:

    st.subheader("Quiz")

    for i, q in enumerate(st.session_state.questions):

        ans = st.text_input(
            f"Q{i+1}: {q.question_text} = ?",
            key=f"q{i}"
        )

        if len(st.session_state.answers) < len(st.session_state.questions):
            st.session_state.answers.append(None)

        st.session_state.answers[i] = ans


    if st.button("Submit Quiz"):

        player = Player(name)

        for i, q in enumerate(st.session_state.questions):

            if q.check_answer(st.session_state.answers[i]):
                player.add_score()

        st.success("Quiz Finished!")

        st.write(f"Player: **{player.name}**")
        st.write(f"Score: **{player.get_score()} / {len(st.session_state.questions)}**")

import os
import json
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types


# ==========================================
# 1. CONFIGURATION
# ==========================================

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

st.set_page_config(
    page_title="99 Group | AI Quiz Generator",
    page_icon="🏠",
    layout="centered"
)



# ==========================================
# 2. CUSTOM CSS
# ==========================================

st.markdown("""
<style>

/* GENERAL BACKGROUND */
.stApp {
    background-color: #F8FAFC;
}

/* HEADINGS */
h1, h2, h3, h4 {
    color: #172554 !important;
    font-weight: 700 !important;
}

/* GENERAL TEXT */
p, label, li {
    color: #334155;
}

/* CAPTIONS */
.stCaption, small {
    color: #64748B !important;
}

/* SECTION LABEL */
.section-label {
    color: #2563EB !important;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1.5px;
    margin-bottom: 5px;
}

/* INPUT FIELDS */
.stTextInput input {
    color: #172554 !important;
    background-color: #FFFFFF !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 8px !important;
}

/* RADIO OPTIONS */
.stRadio label,
.stRadio label p,
.stRadio label span {
    color: #334155 !important;
}

/* ALL BUTTONS */
.stButton button,
.stFormSubmitButton button,
button[kind="primary"],
button[kind="secondary"] {
    background-color: #2563EB !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
}

/* BUTTON TEXT */
.stButton button *,
.stFormSubmitButton button *,
button[kind="primary"] *,
button[kind="secondary"] * {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

/* BUTTON HOVER */
.stButton button:hover,
.stFormSubmitButton button:hover {
    background-color: #1D4ED8 !important;
    border: none !important;
}

/* QUESTION CARD */
.question-card {
    background-color: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
    padding: 18px;
    margin-top: 12px;
    margin-bottom: 12px;
}

/* QUESTION NUMBER */
.question-number {
    color: #2563EB;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1px;
    margin-bottom: 8px;
}

/* QUESTION TEXT */
.question-text {
    color: #172554;
    font-size: 17px;
    font-weight: 600;
}

/* RESULT CARD */
.result-card {
    background-color: #FFFFFF;
    border: 1px solid #DBEAFE;
    border-radius: 14px;
    padding: 25px;
    text-align: center;
    margin-top: 15px;
    margin-bottom: 15px;
}

/* SCORE LABEL */
.score-label {
    color: #64748B;
    font-size: 13px;
    font-weight: 600;
}

/* SCORE NUMBER */
.score-number {
    color: #2563EB;
    font-size: 48px;
    font-weight: 800;
    margin: 8px 0;
}

/* DIVIDER */
hr {
    border-color: #E2E8F0 !important;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. APPLICATION HEADER
# ==========================================

st.markdown(
    '<p class="section-label">99 GROUP • LEARNING PLATFORM</p>',
    unsafe_allow_html=True
)

st.title("🏠 AI Quiz Generator")

st.write(
    "Test your knowledge and learn more about "
    "the property industry through AI-powered quizzes."
)


# ==========================================
# 4. API VALIDATION
# ==========================================

if not API_KEY:
    st.error(
        "Gemini API Key is missing. "
        "Please check your .env file."
    )
    st.stop()

client = genai.Client(api_key=API_KEY)


# ==========================================
# 5. GENERATE QUIZ FUNCTION
# ==========================================

def generate_quiz(topic, difficulty, num_questions):

    with open(
        "prompts/system_prompt.txt",
        "r",
        encoding="utf-8"
    ) as file:
        system_prompt = file.read()

    with open(
        "prompts/user_prompt.txt",
        "r",
        encoding="utf-8"
    ) as file:
        user_prompt = file.read()

    user_prompt = user_prompt.format(
        topic=topic,
        difficulty=difficulty,
        num_questions=num_questions
    )

    quiz_schema = {
        "type": "OBJECT",
        "properties": {
            "questions": {
                "type": "ARRAY",
                "items": {
                    "type": "OBJECT",
                    "properties": {
                        "question": {
                            "type": "STRING"
                        },
                        "options": {
                            "type": "OBJECT",
                            "properties": {
                                "A": {"type": "STRING"},
                                "B": {"type": "STRING"},
                                "C": {"type": "STRING"},
                                "D": {"type": "STRING"}
                            },
                            "required": ["A", "B", "C", "D"]
                        },
                        "correct_answer": {
                            "type": "STRING",
                            "enum": ["A", "B", "C", "D"]
                        },
                        "explanation": {
                            "type": "STRING"
                        }
                    },
                    "required": [
                        "question",
                        "options",
                        "correct_answer",
                        "explanation"
                    ]
                }
            }
        },
        "required": ["questions"]
    }

    response = client.models.generate_content(
        model=MODEL,
        contents=user_prompt,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            response_mime_type="application/json",
            response_json_schema=quiz_schema
        )
    )

    if not response.text:
        raise ValueError("The AI returned an empty response.")

    quiz_data = json.loads(response.text)
    questions = quiz_data.get("questions", [])

    if len(questions) != num_questions:
        raise ValueError(
            f"Expected {num_questions} questions, "
            f"but received {len(questions)}."
        )

    return questions


# ==========================================
# 6. QUIZ GENERATOR FORM
# ==========================================

st.divider()

st.markdown(
    '<p class="section-label">CREATE YOUR QUIZ</p>',
    unsafe_allow_html=True
)

st.subheader("What would you like to learn?")

st.write(
    "Choose a topic and customize your quiz "
    "based on your learning needs."
)

with st.container(border=True):

    with st.form("quiz_form"):

        topic = st.text_input(
            "Property Industry Topic",
            placeholder="e.g. Property Investment"
        )

        col1, col2 = st.columns(2)

        with col1:
            difficulty = st.selectbox(
                "Difficulty Level",
                ["Easy", "Medium", "Hard"]
            )

        with col2:
            num_questions = st.selectbox(
                "Number of Questions",
                [3, 5, 7, 10],
                index=1
            )

        generate_button = st.form_submit_button(
            "✨ Generate My Quiz",
            use_container_width=True
        )


# ==========================================
# 7. GENERATE QUIZ PROCESS
# ==========================================

if generate_button:

    if not topic.strip():

        st.warning("Please enter a quiz topic.")

    else:

        try:

            with st.spinner(
                "AI is preparing your questions..."
            ):

                questions = generate_quiz(
                    topic.strip(),
                    difficulty,
                    num_questions
                )

                st.session_state.questions = questions
                st.session_state.topic = topic.strip()
                st.session_state.difficulty = difficulty
                st.session_state.quiz_submitted = False
                st.session_state.score = None

                # Clear previous answers
                for i in range(10):

                    key = f"answer_{i}"

                    if key in st.session_state:
                        del st.session_state[key]

            st.success("Your quiz has been generated successfully!")

        except Exception as e:

            st.error(f"An error occurred: {e}")


# ==========================================
# 8. DISPLAY QUIZ QUESTIONS
# ==========================================

if "questions" in st.session_state:

    st.divider()

    st.markdown(
        '<p class="section-label">YOUR LEARNING SESSION</p>',
        unsafe_allow_html=True
    )

    st.subheader("Test Your Knowledge")

    col1, col2 = st.columns(2)

    with col1:
        st.caption(
            f"📚 Topic: {st.session_state.topic}"
        )

    with col2:
        st.caption(
            f"🎯 Level: {st.session_state.difficulty}"
        )

    questions = st.session_state.questions

    if not st.session_state.get("quiz_submitted", False):

        with st.form("answer_form"):

            for i, question in enumerate(questions):

                st.markdown(
                    f"""
                    <div class="question-card">
                        <div class="question-number">
                            QUESTION {i + 1}
                        </div>
                        <div class="question-text">
                            {question["question"]}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                st.radio(
                    "Choose your answer:",
                    options=["A", "B", "C", "D"],
                    format_func=lambda option, q=question:
                        f"{option}. {q['options'][option]}",
                    key=f"answer_{i}",
                    index=None
                )

            submit_answers = st.form_submit_button(
                "Submit My Answers",
                use_container_width=True
            )

        # CHECK ANSWERS
        if submit_answers:

            unanswered = [
                i + 1
                for i in range(len(questions))
                if st.session_state.get(f"answer_{i}") is None
            ]

            if unanswered:

                st.warning(
                    f"Please answer all questions first. "
                    f"Unanswered: {unanswered}"
                )

            else:

                score = 0

                for i, question in enumerate(questions):

                    user_answer = st.session_state.get(
                        f"answer_{i}"
                    )

                    if user_answer == question["correct_answer"]:
                        score += 1

                st.session_state.score = score
                st.session_state.quiz_submitted = True

                st.rerun()


# ==========================================
# 9. QUIZ RESULTS
# ==========================================

if (
    "questions" in st.session_state
    and st.session_state.get("quiz_submitted", False)
):

    questions = st.session_state.questions
    score = st.session_state.score
    total = len(questions)

    st.divider()

    st.markdown(
        '<p class="section-label">QUIZ COMPLETED</p>',
        unsafe_allow_html=True
    )

    st.subheader("Your Quiz Results")

    percentage = round((score / total) * 100)

    # SCORE DISPLAY
    st.markdown(
        f"""
        <div class="result-card">
            <div class="score-label">YOUR FINAL SCORE</div>
            <div class="score-number">{score}/{total}</div>
            <div class="score-label">
                {percentage}% Correct Answers
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.progress(score / total)

    # PERFORMANCE FEEDBACK
    if percentage == 100:

        st.success(
            "Excellent! You answered all questions correctly."
        )

    elif percentage >= 60:

        st.info(
            "Good job! Keep improving your knowledge."
        )

    else:

        st.warning(
            "Keep learning! Review the explanations below."
        )

    st.divider()

    # ANSWER REVIEW
    st.subheader("Answer Review")

    for i, question in enumerate(questions):

        user_answer = st.session_state.get(f"answer_{i}")
        correct_answer = question["correct_answer"]

        st.markdown(f"**Question {i + 1}**")

        st.write(question["question"])

        if user_answer is None:

            st.warning(
                "You did not answer this question."
            )

        else:

            st.write(
                f"Your answer: {user_answer}. "
                f"{question['options'][user_answer]}"
            )

            if user_answer == correct_answer:

                st.success("Correct answer!")

            else:

                st.error("Incorrect answer.")

        st.write(
            f"Correct answer: {correct_answer}. "
            f"{question['options'][correct_answer]}"
        )

        st.info(
            f"**Explanation:** {question['explanation']}"
        )

        st.divider()

    # CREATE NEW QUIZ
    if st.button(
        "🔄 Create a New Quiz",
        use_container_width=True
    ):

        for key in list(st.session_state.keys()):
            del st.session_state[key]

        st.rerun()


# ==========================================
# 10. FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    <div style="
        text-align: center;
        color: #64748B;
        font-size: 12px;
        padding: 15px;
    ">
        <strong>99 Group AI Quiz Generator</strong><br>
        Powered by Gemini AI
    </div>
    """,
    unsafe_allow_html=True
)


# 99 Group AI Quiz Generator

An AI-powered quiz generation application designed to help 99 Group employees improve their knowledge of the property industry through interactive quizzes.

## 1. Project Overview

The 99 Group AI Quiz Generator allows employees to create customized property industry quizzes by entering a topic, selecting a difficulty level, and choosing the number of questions.

The application uses Google's Gemini AI to generate multiple-choice questions, answer options, correct answers, and explanations.

Users can complete the quiz, submit their answers, view their scores, and review explanations to support their learning.

## 🚀 Live Demo

Try the live application here:

[99 Group AI Quiz Generator – Live Demo](https://99-group-ai-quiz-generator-8eicixuw3k7wqfixe3btep.streamlit.app/)

The application is publicly accessible and allows users to generate property industry quizzes, answer questions, view their scores, and review explanations.

## 2. Features

- **Custom Topic Input:** Generate quizzes based on a user-provided property industry topic.
- **Difficulty Selection:** Choose between Easy, Medium, and Hard.
- **Flexible Question Count:** Generate 3, 5, 7, or 10 questions.
- **AI-Powered Generation:** Generate questions using Google's Gemini AI.
- **Multiple-Choice Questions:** Each question includes four answer options (A, B, C, and D).
- **Automatic Scoring:** Calculate quiz scores based on submitted answers.
- **Answer Review:** Display correct answers and explanations.
- **Quiz Reset:** Allow users to create a new quiz.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Web application interface |
| Google Gemini API | AI-powered quiz generation |
| google-genai | Gemini API integration |
| python-dotenv | Environment variable management |
| JSON | Structured AI-generated quiz data |

## 4. Application Workflow

1. The user enters a property industry topic.
2. The user selects a difficulty level.
3. The user chooses the number of questions.
4. The application sends the input and prompt instructions to Gemini AI.
5. Gemini generates structured quiz data in JSON format.
6. The application displays the generated questions and answer options.
7. The user answers all questions and submits the quiz.
8. The application calculates the score and displays answer explanations.

## 5. AI Model and Prompt

**AI Model:** Gemini 3.5 Flash-Lite

**Why this model?**

Gemini 3.5 Flash-Lite was selected because it is suitable for lightweight, fast AI-powered tasks and supports structured JSON output, which helps the application process generated quiz questions consistently.

**System Prompt:**

The system prompt defines the AI's role as a property industry quiz generator for 99 Group employees.

It includes instructions to:
- Generate relevant property industry questions.
- Follow the selected difficulty level.
- Generate the requested number of questions.
- Provide four answer options.
- Include one correct answer and an explanation.
- Avoid ambiguous questions and unsupported statistics.

**User Prompt:**

The user prompt provides the quiz topic, difficulty level, and requested number of questions.

The actual prompts are available in:
- `prompts/system_prompt.txt`
- `prompts/user_prompt.txt`


## 6. Testing Results

Testing was conducted to verify the application's main features and expected behavior.

| Test Case | Expected Result | Actual Result | Status |
|---|---|---|---|
| Generate quiz with a valid topic | Quiz questions are generated based on the entered topic. | Successfully generated 3 questions about Property Investment. | Pass |
| Submit an empty topic | A warning message appears asking the user to enter a topic. | A warning message appeared when the topic field was left empty. | Pass |
| Select difficulty level | Generated questions follow the selected difficulty level (Easy, Medium, or Hard). | All three difficulty levels were successfully selected and used to generate quizzes. | Pass |
| Select question count | The application generates the exact requested number of questions (3, 5, 7, or 10). | All selected question counts were successfully generated as requested. | Pass |
| Submit all correct answers | The application displays a score of 100%. | Successfully displayed a score of 100% when all answers were correct. | Pass |
| Submit all incorrect answers | The application displays a score of 0%. | Successfully displayed a score of 0% when all answers were incorrect. | Pass |
| Submit incomplete answers | A warning message appears when one or more questions are unanswered. | A warning message appeared when some questions were left unanswered. | Pass |
| Create a new quiz | The previous quiz and answers are reset. | Successfully reset the previous quiz and allowed a new quiz to be generated. | Pass |

### Testing Summary

| Metric | Result |
|---|---|
| Total Test Cases | 8 |
| Passed | 8 |
| Failed | 0 |
| Pending | 0 |

All 8 test cases passed successfully. The application performed as expected during the testing process.


## 7. Project Structure

```text
99-group-ai-quiz-generator/
│
├── .streamlit/
│   └── config.toml
│
├── prompts/
│   ├── system_prompt.txt
│   └── user_prompt.txt
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 8. How to Run the Application

### Prerequisites

- Python installed
- A Google Gemini API key

### Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/Vivie-Herlina/99-group-ai-quiz-generator.git
   ```

2. Navigate to the project directory:

   ```bash
   cd 99-group-ai-quiz-generator
   ```

3. Install the required dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Create a `.env` file in the project root directory:

   ```env
   GEMINI_API_KEY=your_actual_api_key
   GEMINI_MODEL=gemini-3.5-flash-lite
   ```

5. Run the application:

   ```bash
   python -m streamlit run app.py
   ```

6. Open the local URL displayed in the terminal.

## 9. Limitations and Future Improvements

**Current Limitations:**
- Quiz questions depend on AI-generated content and may require manual verification.
- The application currently focuses on property industry knowledge.
- The application does not currently include employee accounts or saved quiz history.

**Future Improvements:**
- Add employee authentication.
- Save quiz history and learning progress.
- Add more property industry topics and categories.
- Improve question validation and content accuracy.
- Provide performance tracking for employees.

## 10. Security

The Gemini API key is stored in an environment variable and should not be committed to the public repository.

The `.env` file is excluded using `.gitignore`.

---

**Developed as part of the 99 Group AI Engineer Assessment.**

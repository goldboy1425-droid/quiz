import streamlit as st

# Sahifa sarlavhasi
st.set_page_config(page_title="Quiz O'yini", page_icon="🎮")

# Savollar bazasi
questions = [
    {
        "question": "Python qanday turdagi dasturlash tili?",
        "options": ["Past darajali", "Yuqori darajali", "Mashina tili", "Assambler"],
        "answer": "Yuqori darajali"
    },
    {
        "question": "Streamlit nima uchun ishlatiladi?",
        "options": ["Ma'lumotlar bazasi", "Veb-interfeys yaratish", "Video tahrirlash", "O'yin dvigateli"],
        "answer": "Veb-interfeys yaratish"
    },
    {
        "question": "O'zbekiston poytaxti qaysi shahar?",
        "options": ["Samarqand", "Buxoro", "Toshkent", "Andijon"],
        "answer": "Toshkent"
    }
]

# Session state orqali holatni saqlash
if 'score' not in st.session_state:
    st.session_state.score = 0
if 'current_question' not in st.session_state:
    st.session_state.current_question = 0
if 'quiz_finished' not in st.session_state:
    st.session_state.quiz_finished = False

def check_answer(user_choice, correct_answer):
    if user_choice == correct_answer:
        st.session_state.score += 1
    
    if st.session_state.current_question < len(questions) - 1:
        st.session_state.current_question += 1
    else:
        st.session_state.quiz_finished = True

# Interfeys
st.title("🚀 Interaktiv Quiz O'yini")

if not st.session_state.quiz_finished:
    item = questions[st.session_state.current_question]
    
    st.subheader(f"Savol {st.session_state.current_question + 1}:")
    st.write(item["question"])
    
    # Tugmalar orqali javob tanlash
    choice = st.radio("Javobingizni tanlang:", item["options"], key="radio_options")
    
    if st.button("Keyingisi ➡️"):
        check_answer(choice, item["answer"])
        st.rerun()
else:
    st.balloons()
    st.success("O'yin yakunlandi!")
    st.metric(label="Sizning natijangiz", value=f"{st.session_state.score}/{len(questions)}")
    
    if st.button("Qayta boshlash 🔄"):
        st.session_state.score = 0
        st.session_state.current_question = 0
        st.session_state.quiz_finished = False
        st.rerun()

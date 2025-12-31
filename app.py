import streamlit as st

# Данные предсказаний
predictions = {
    'A': {
        1: "Тебя ждёт знакомство, которое затянется дольше планов.",
        2: "Тебя ждёт выбор, о котором не пожалеешь.",
        3: "Тебя ждёт человек лучше, чем он себя подаёт.",
        4: "Тебя ждёт флирт, который не закончится неловко.",
        5: "Тебя ждёт уверенность в том, кого ты выбираешь.",
        6: "Тебя ждёт вечер с правильным продолжением.",
        7: "Тебя ждёт ощущение взаимного интереса.",
        8: "Тебя ждёт контакт, к которому захочется вернуться.",
        9: "Тебя ждёт химия без лишней драмы.",
        10: "Тебя ждёт опыт, который приятно вспоминать.",
        11: "Тебя ждёт меньше компромиссов не в твою пользу.",
        12: "Тебя ждёт желание, совпавшее с возможностью."
    },
    'B': {
        1: "Тебя ждёт ощущение, что всё на своих местах.",
        2: "Тебя ждёт год без лишних объяснений.",
        3: "Тебя ждёт удачный спонтанный план.",
        4: "Тебя ждёт ощущение контроля над своей жизнью.",
        5: "Тебя ждёт больше хороших вечеров.",
        6: "Тебя ждёт разговор, который многое упростит.",
        7: "Тебя ждёт выбор в пользу комфорта.",
        8: "Тебя ждёт меньше сомнений и больше ясности.",
        9: "Тебя ждёт год лучше, чем ожидалось.",
        10: "Тебя ждёт правильная компания.",
        11: "Тебя ждёт удовольствие без чувства вины.",
        12: "Тебя ждёт повод собой гордиться."
    }
}

# Настройка страницы
st.set_page_config(
    page_title="🎄 Новогодние Предсказания",
    page_icon="🎄",
    layout="centered"
)

# Кастомный CSS для красно-зеленого дизайна
st.markdown("""
    <style>
    /* Основной фон */
    .stApp {
        background: linear-gradient(135deg, #c41e3a 0%, #8b0000 100%);
    }
    
    /* Заголовки */
    h1 {
        color: #ffffff !important;
        text-align: center;
        font-size: 3em !important;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
        margin-bottom: 30px !important;
    }
    
    h2 {
        color: #ffd700 !important;
        text-align: center;
    }
    
    h3 {
        color: #ffd700 !important;
        text-align: center;
    }
    
    /* Блоки */
    .stSelectbox, .stNumberInput {
        background-color: rgba(255, 255, 255, 0.1);
        border-radius: 10px;
        padding: 10px;
    }
    
    /* Кнопка */
    .stButton > button {
        background: linear-gradient(90deg, #165b33 0%, #0f8b5d 100%);
        color: white;
        font-size: 1.5em;
        font-weight: bold;
        border: none;
        border-radius: 25px;
        padding: 15px 40px;
        width: 100%;
        box-shadow: 0 4px 15px rgba(0,0,0,0.3);
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        background: linear-gradient(90deg, #0f8b5d 0%, #165b33 100%);
        transform: scale(1.05);
        box-shadow: 0 6px 20px rgba(0,0,0,0.4);
    }
    
    /* Результат */
    .prediction-box {
        background: linear-gradient(135deg, #0f8b5d 0%, #165b33 100%);
        padding: 30px;
        border-radius: 20px;
        text-align: center;
        font-size: 1.5em;
        color: white;
        font-weight: bold;
        margin-top: 30px;
        box-shadow: 0 8px 25px rgba(0,0,0,0.4);
        animation: fadeIn 0.5s ease-in;
        border: 3px solid #ffd700;
    }
    
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(-20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    /* Категории */
    .category-badge {
        display: inline-block;
        padding: 10px 20px;
        border-radius: 20px;
        margin: 10px;
        font-weight: bold;
        font-size: 1.1em;
    }
    
    .category-a {
        background: linear-gradient(90deg, #0f8b5d, #165b33);
        color: white;
        border: 2px solid #ffd700;
    }
    
    .category-b {
        background: linear-gradient(90deg, #0f8b5d, #165b33);
        color: white;
        border: 2px solid #ffd700;
    }
    
    /* Текст */
    p, label {
        color: #ffffff !important;
    }
    
    /* Разделители */
    hr {
        border-color: #ffcc00;
        margin: 30px 0;
    }
    </style>
""", unsafe_allow_html=True)

# Заголовок
st.markdown("# 🎄 Новогодние Предсказания 2026 🎁")
st.markdown("---")

# Описание категорий
col1, col2 = st.columns(2)
with col1:
    st.markdown('<div class="category-badge category-a">🏳️‍🌈 A: Отношения, дейтинг, секс</div>', unsafe_allow_html=True)
with col2:
    st.markdown('<div class="category-badge category-b">😎 B: Жизнь, работа, бизнес   </div>', unsafe_allow_html=True)

st.markdown("---")

# Инпуты
col1, col2 = st.columns(2)

with col1:
    letter = st.selectbox(
        "Выбери категорию:",
        options=['A', 'B'],
        format_func=lambda x: f"{'🏳️‍🌈 A - Отношения' if x == 'A' else '😎 B - Жизнь'}"
    )

with col2:
    number = st.number_input(
        "Выбери число (1-12):",
        min_value=1,
        max_value=12,
        value=1,
        step=1
    )

st.markdown("<br>", unsafe_allow_html=True)

# Кнопка
if st.button("✨ Узнать предсказание ✨"):
    prediction = predictions[letter][number]
    
    # Отображение предсказания
    st.markdown(f"""
        <div class="prediction-box">
            🎊 {prediction} 🎊
        </div>
    """, unsafe_allow_html=True)
    
    # Добавляем конфетти эффект
    st.balloons()

# Футер
st.markdown("---")
st.markdown("""
    <div style='text-align: center; color: #ffcc00; font-size: 0.9em; padding: 20px;'>
        ⭐ С Новым 2026 Годом! ⭐<br>
        Пусть все предсказания сбудутся! 🎉
    </div>
""", unsafe_allow_html=True)

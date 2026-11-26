import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/predict"

st.title("Распознавание лиц (Адил, Рамазан, Рафаэль)")
st.write("Загрузите фотографию для отправки в модель через API:")

uploaded_file = st.file_uploader("Выберите фото...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    st.image(uploaded_file, caption="Загруженное изображение", width=300)
    
    if st.button("Распознать"):
        files = {"file": (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)}
        
        try:
            response = requests.post(API_URL, files=files)
            
            if response.status_code == 200:
                result = response.json()
                st.success(f"**Результат:** {result['class']}")
                st.info(f"**Уверенность:** {result['confidence']}%")
            else:
                st.error("Ошибка при ответе API.")
        except Exception as e:
            st.error(f"Не удалось подключиться к API: {e}")
import streamlit as st
import joblib
import pandas as pd

@st.cache_resource
def load_model(model_path:str):
    return joblib.load(model_path)

def predict(model,age,gaming_hours,study_hours,sleep_hours,device_usage,gender,gaming_genre):
    user_enty = pd.DataFrame({
        "age" : [age],
        "gaming_hours" : [gaming_hours],
        "study_hours" : [study_hours],
        "sleep_hours" : [sleep_hours],
        "device_usage" : [device_usage],
        "gender_Male" : [1 if gender == 'Masculino' else 0],
        "gender_Other" : [1 if gender == 'Outro' else 0],
        "gaming_genre_FPS" : [1 if gaming_genre == 'FPS' else 0],
        "gaming_genre_RPG" : [1 if gaming_genre == 'RPG' else 0],
    })

    user_enty = user_enty[model.get_booster().feature_names]
    try:
        nota = model.predict(user_enty)[0]
        st.metric("Rendimento acadêmico estimado", f"{nota:.2f}%")

        if nota >= 70:
            st.success("Desempenho esperado: Bom")
        elif nota >= 50:
            st.warning("Desempenho esperado: Regular")
        else:
            st.error("Desempenho esperado: Crítico")

    except Exception as e:
        return st.error(f"Ocorreu um erro na previsão {str(e)}")
    



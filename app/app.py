import streamlit as st
from src.data_cleaning import load_data, clean_data
from src.graphs import corr,dispersion,boxplot,bar,aggBars
from src.new_columns import features_analysis
from src.database import save_bd
from src.model_utils import load_model,predict

st.set_page_config(
    page_title="Gaming & Academic Performance",
    layout="wide"
)

path = "data/raw/Gaming_Academic_Performance.csv"
df = load_data(path)
df_clear = clean_data(df)
df_nc = features_analysis(df_clear)
save_bd(df_nc, "data/database/clean_df.db", "clean_df")
st.title("Análise de Desempenho Acadêmico vs. Gaming")
st.markdown("Exploração das correlações entre hábitos de jogo e performance estudantil")

aba1,aba2,aba3 = st.tabs(['Dataset','Graphs','Model'])

with aba1:
    st.subheader("Dataset")
    with st.sidebar:
        st.header(" Filtros do Dataset")

        all_columns = list(df_nc.columns)
        selected_columns = st.multiselect(
            "Colunas visíveis",
            options=all_columns,
            default=all_columns
        )

        st.divider()

        if "gender" in df_nc.columns:
            genders = st.multiselect(
                "Gênero",
                options=df_nc["gender"].unique(),
                default=df_nc["gender"].unique()
            )

        if "gaming_hours" in df_nc.columns:
            min_h, max_h = float(df_nc["gaming_hours"].min()), float(df_nc["gaming_hours"].max())
            hours_range = st.slider(
                "Horas de jogo por dia",
                min_value=min_h,
                max_value=max_h,
                value=(min_h, max_h)
            )

        if "grades" in df_nc.columns:
            min_g, max_g = float(df_nc["grades"].min()), float(df_nc["grades"].max())
            grades_range = st.slider(
                "Notas",
                min_value=min_g,
                max_value=max_g,
                value=(min_g, max_g)
            )

    filtered_df = df_nc.copy()

    if "gender" in df_nc.columns:
        filtered_df = filtered_df[filtered_df["gender"].isin(genders)]

    if "gaming_hours" in df_nc.columns:
        filtered_df = filtered_df[
            filtered_df["gaming_hours"].between(hours_range[0], hours_range[1])
        ]

    if "grades" in df_nc.columns:
        filtered_df = filtered_df[
            filtered_df["grades"].between(grades_range[0], grades_range[1])
        ]

    valid_columns = selected_columns if selected_columns else all_columns
    filtered_df = filtered_df[valid_columns]

    
    m1, m2, m3 = st.columns(3)
    m1.metric("Linhas exibidas", len(filtered_df))
    m2.metric("Colunas exibidas", len(filtered_df.columns))
    m3.metric("Total original", len(df_nc))

  
    st.dataframe(
        filtered_df,
        width='stretch',
        hide_index=True,
        height=500,
    )

   
    name_arq = st.text_input("Nome do arquivo")

    if st.button("Salvar no banco de dados"):

        save_bd(
            filtered_df,
            f"data/database/{name_arq}.db",
            f"{name_arq}.db"
        )

        st.success("Banco salvo com sucesso!")


with aba2:
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total de Alunos", len(df_nc))
    col2.metric("Variáveis Analisadas", df_nc.select_dtypes("number").shape[1])
    col3.metric("Média de Notas", f"{df_nc['grades'].mean():.2f}")        
    col4.metric("Horas de Jogo/dia", f"{df_nc['gaming_hours'].mean():.1f}h")
    
    st.divider()

    col_left, col_right = st.columns(2)

    with col_left:
        st.subheader("Mapa de Correlação")
        fig_corr = corr(df_nc)
        st.plotly_chart(fig_corr, width="stretch") 

        st.subheader("Rendimento acadêmico por gênero de jogo")
        fig_boxplot = boxplot(df_nc,"gaming_genre","grades")
        st.plotly_chart(fig_boxplot, width='stretch')

        st.subheader("Nível de estresse por horas de estudo")
        bar_gas = aggBars(df_nc,"stress_level","study_hours")
        st.plotly_chart(bar_gas, width='stretch')

    with col_right:
        st.subheader("Distribuição de notas por gênero")
        bar_gg = bar(df_nc,"grades","gender")
        st.plotly_chart(bar_gg, width='stretch')

        st.subheader("Distribuição de notas por quantidade de horas jogadas")
        fig_scatter = dispersion(df_nc,"gaming_hours","grades")
        st.plotly_chart(fig_scatter, width='stretch')

        st.subheader("Nível de estresse por horas jogadas")
        bar_gas = aggBars(df_nc,"stress_level","gaming_hours")
        st.plotly_chart(bar_gas, width='stretch')

    st.divider()
    st.subheader("Rendimento acadêmico por horas de sono")
    bar_gas = aggBars(df_nc,"sleep_hours","grades")
    st.plotly_chart(bar_gas, width='stretch')

    st.divider()
    st.subheader("Rendimento acadêmico por horas jogadas")
    bar_gas = aggBars(df_nc,"gaming_hours","grades")
    st.plotly_chart(bar_gas, width='stretch')

 
with aba3:
    st.subheader("Modelo preditivo de desempenho acadêmico baseado na quantidade de horas jogadas")
    age = st.number_input("Digite sua idade:")
    gaming_hours = st.number_input("Digite a quantidade de horas jogadas:")
    study_hours  = st.number_input("Digite a quantidade de horas de estudo:")
    sleep_hours  = st.number_input("Digite a quantidade de horas de sono por noite:")
    device_usage = st.number_input("Digite a quantidade de tempo de tela:")
    gender = st.selectbox('Gênero',['Masculino','Feminino','Outro'])
    gaming_genre = st.selectbox('Tipo de jogo mais jogado',['FPS','RPG','Casual'])

    model = load_model("model/model.pkl")
    if st.button('Predict'):
        predict(model, age, gaming_hours, study_hours, sleep_hours, device_usage, gender, gaming_genre)

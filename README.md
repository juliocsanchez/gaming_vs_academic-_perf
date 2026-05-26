# Gaming vs Academic Performance

Projeto de análise de dados, visualização interativa e predição de desempenho acadêmico com base em hábitos de jogos digitais.

## Visão geral

Este projeto investiga a relação entre hábitos de gameplay e rendimento acadêmico, utilizando um dataset obtido no Kaggle. A proposta é explorar possíveis correlações entre variáveis como tempo de jogo, horas de estudo, horas de sono, uso de dispositivo, gênero e estilo de jogo, além de construir um modelo preditivo capaz de estimar a nota acadêmica de um estudante com base nessas características.

O sistema foi desenvolvido com foco em:

- tratamento e exploração dos dados com **Pandas**;
- criação de gráficos analíticos com **Plotly**;
- interface interativa com **Streamlit**;
- armazenamento e leitura de dados em banco de dados **SQLite** via **SQLAlchemy**;
- construção de um modelo de aprendizado de máquina para predição de desempenho acadêmico.

## Dataset

O conjunto de dados utilizado neste projeto foi obtido no Kaggle:

[Gaming vs Academic Performance](https://www.kaggle.com/datasets/aiexplorer77/gaming-vs-academic-performance)

Esse dataset contém informações sobre hábitos de estudantes/jogadores e variáveis relacionadas ao desempenho acadêmico, permitindo realizar análises estatísticas, visualizações e criação de um modelo supervisionado para predição de notas.

## Objetivos do projeto

- analisar se existe correlação entre tempo dedicado aos jogos e desempenho acadêmico;
- estudar o impacto de variáveis comportamentais, como sono e estudo, sobre as notas;
- visualizar relações entre features por meio de gráficos interativos;
- oferecer uma interface para exploração dos dados em tempo real;
- criar um modelo capaz de prever a nota acadêmica com base nas características do jogador.

## Principais resultados

O modelo desenvolvido atingiu:

- **R²: 0.9120**
- **Erro médio: 5.27 pontos**

Esses resultados indicam um bom poder explicativo do modelo e uma capacidade satisfatória de estimar o desempenho acadêmico a partir das variáveis disponíveis.

## Tecnologias utilizadas

- **Python**
- **Pandas**
- **Streamlit**
- **Plotly**
- **SQLAlchemy**
- **SQLite**
- **Joblib**
- **Scikit-learn** / biblioteca de machine learning utilizada no treinamento do modelo

## Funcionalidades

### 1. Tratamento de dados
O projeto realiza limpeza e preparação dos dados, ajustando tipos, removendo inconsistências e criando novas variáveis úteis para a análise.

### 2. Análise exploratória
Foram construídos diversos gráficos para investigar relações entre as variáveis do dataset, como:

- matriz de correlação;
- dispersão entre horas de jogo e notas;
- boxplots por gênero e por tipo de jogo;
- médias agregadas por faixa de horas jogadas, sono e estudo.

### 3. Interface interativa com Streamlit
A aplicação web permite:

- visualizar o dataset filtrado;
- escolher colunas específicas para exibição;
- aplicar filtros por gênero, horas de jogo e notas;
- visualizar métricas resumo;
- explorar gráficos analíticos de forma interativa;
- salvar tabelas filtradas em banco de dados.

### 4. Banco de dados
O projeto utiliza um banco **SQLite** para armazenar diferentes tabelas geradas a partir dos dados tratados, permitindo persistência e organização das informações.

### 5. Modelo preditivo
Foi desenvolvido um modelo capaz de estimar a nota acadêmica com base em atributos como:

- idade;
- horas jogadas;
- horas de estudo;
- horas de sono;
- tempo de uso de dispositivo;
- gênero;
- gênero de jogo mais jogado.

A interface permite inserir esses valores e obter uma predição automática do rendimento acadêmico.

## Estrutura do projeto

```bash
.
├── data/
│   ├── raw/
│   │   └── Gaming_Academic_Performance.csv
│   └── database/
│       └── clean_df.db
├── model/
│   └── model.pkl
├── src/
│   ├── data_cleaning.py
│   ├── graphs.py
│   ├── new_columns.py
│   ├── database.py
│   └── model_utils.py
├── app.py
├── requirements.txt
└── README.md
```

## Como executar o projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/seu-usuario/seu-repositorio.git
cd seu-repositorio
```

### 2. Criar um ambiente virtual

No Linux/macOS:

```bash
python -m venv venv
source venv/bin/activate
```

No Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 4. Executar a aplicação

```bash
streamlit run app.py
```

## Exemplo de uso

Ao abrir a aplicação, o usuário poderá:

1. visualizar e filtrar o dataset;
2. explorar gráficos e métricas descritivas;
3. salvar tabelas filtradas em arquivos `.db`;
4. testar o modelo preditivo preenchendo os campos solicitados;
5. obter uma estimativa de rendimento acadêmico em tempo real.

## Banco de dados

O projeto conta com funções para salvar e ler tabelas no SQLite.

### Salvar tabela

```python
def save_bd(df: pd.DataFrame, db_path: str, table_name: str):
    db_path = Path(db_path)
    db_path.parent.mkdir(parents=True, exist_ok=True)

    engine = create_engine(f"sqlite:///{db_path}")
    df.to_sql(table_name, con=engine, if_exists='replace', index=False)
    return engine
```

### Ler tabela

```python
def read_from_bd(db_path: str, table_name: str) -> pd.DataFrame:
    engine = create_engine(f"sqlite:///{db_path}")
    return pd.read_sql(f"SELECT * FROM {table_name}", con=engine)
```

## Predição do modelo

A interface de predição utiliza entradas do usuário para montar uma linha de dados compatível com as features usadas no treinamento.

Exemplo de variáveis consideradas:

- `age`
- `gaming_hours`
- `study_hours`
- `sleep_hours`
- `device_usage`
- `gender`
- `gaming_genre`

A saída do modelo é apresentada como uma estimativa de rendimento acadêmico, com indicação qualitativa:

- **Bom** para notas acima de 70;
- **Regular** para notas entre 50 e 70;
- **Crítico** para notas abaixo de 50.

## Exemplo de pipeline do projeto

1. carregar o dataset bruto;
2. limpar e tratar os dados;
3. criar novas colunas e features auxiliares;
4. gerar tabelas e salvar no banco;
5. construir análises visuais com Plotly;
6. treinar e carregar o modelo preditivo;
7. disponibilizar tudo em uma aplicação Streamlit.

## Conclusão

Este projeto mostra como dados podem ser usados para investigar relações entre comportamento, rotina e desempenho acadêmico. Além da análise exploratória, a solução também entrega uma aplicação interativa e um modelo preditivo funcional, transformando o estudo em uma ferramenta prática de consulta e experimentação.

## Autor

Desenvolvido por **Julio Cesar**.

## Licença

Este projeto pode ser utilizado para fins acadêmicos, de estudo e portfólio.
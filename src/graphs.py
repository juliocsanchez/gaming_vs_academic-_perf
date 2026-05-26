import plotly.express as px
import pandas as pd 

def corr(df: pd.DataFrame):
    
    corr = df.corr(numeric_only=True)

    fig = px.imshow(
        corr,
        text_auto=".2f",
        color_continuous_scale="RdBu_r",
        aspect="auto"
    )

    fig.update_layout(
        title="Correlation Map",
        template="plotly_dark"
    )

    return fig

def dispersion(df: pd.DataFrame, x: str, y: str):
    fig = px.scatter(
        df, 
        x=x, 
        y=y,
        color=x,
        color_continuous_scale="RdYlGn",
        trendline="ols",
        template="plotly_dark",
    )
    return fig

def boxplot(df: pd.DataFrame, x: str, y: str):
    fig = px.box(
        df, 
        x=x, 
        y=y,
        color=x,
        template="plotly_dark",
    )
    return fig

def bar(df:pd.DataFrame,x:str,y:str):
    fig = px.histogram(
        df,
        x=x,         
        color=y,       
        barmode="overlay",
        opacity=0.75,
        nbins=40,
        template="plotly_dark",
        labels={x: x.capitalize(), y: y.capitalize()},
        color_discrete_sequence=px.colors.qualitative.Pastel,
    )
    fig.update_layout(
        bargap=0.05,
        legend_title_text=y.capitalize(),
    )
    return fig

def aggBars(df: pd.DataFrame, x: str, y: str):
    order = ["Low", "Medium", "High"]

    df_agg = (
        df.groupby(x)[y]
        .agg(media="mean")
        .reset_index()
    )

    fig = px.bar(
        df_agg,
        x=x, 
        y="media",
        color=x,
        text="media",
        category_orders={x: order},
        template="plotly_dark",
        labels={"media": f"Média de {y.replace("_"," ").capitalize()}", x: f"{x.replace("_"," ").capitalize()}"},
        color_discrete_sequence=px.colors.qualitative.Pastel,
       
    )
    fig.update_traces(texttemplate="%{text:.1f}", textposition="outside")

    return fig
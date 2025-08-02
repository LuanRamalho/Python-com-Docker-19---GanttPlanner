from dash import Dash, html, dcc, Input, Output, State
import dash_bootstrap_components as dbc
import pandas as pd
import plotly.express as px
import os

app = Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])
server = app.server

# Tarefas de exemplo
data = pd.DataFrame([
    {"Tarefa": "Análise", "Início": "2025-08-01", "Fim": "2025-08-05", "Status": "pendente", "Dependência": ""},
    {"Tarefa": "Desenvolvimento", "Início": "2025-08-06", "Fim": "2025-08-15", "Status": "em andamento", "Dependência": "Análise"},
    {"Tarefa": "Testes", "Início": "2025-08-16", "Fim": "2025-08-20", "Status": "concluído", "Dependência": "Desenvolvimento"},
])

# Converter e formatar as datas como objetos datetime + string para exibição
data["Início"] = pd.to_datetime(data["Início"]).dt.strftime("%d/%m/%Y")
data["Fim"] = pd.to_datetime(data["Fim"]).dt.strftime("%d/%m/%Y")

# Reconvertendo para datetime para Plotly entender corretamente
data["Início"] = pd.to_datetime(data["Início"], format="%d/%m/%Y")
data["Fim"] = pd.to_datetime(data["Fim"], format="%d/%m/%Y")

status_colors = {
    "pendente": "red",
    "em andamento": "orange",
    "concluído": "green"
}

def generate_gantt(df):
    fig = px.timeline(
        df,
        x_start="Início",
        x_end="Fim",
        y="Tarefa",
        color="Status",
        color_discrete_map=status_colors
    )
    fig.update_yaxes(autorange="reversed")
    fig.update_layout(
        margin=dict(l=40, r=40, t=40, b=40),
        xaxis_tickformat="%d/%m/%Y"
    )
    return fig

app.layout = dbc.Container([
    html.H2("Planejador de Projetos com Gantt Interativo", className="text-center my-4 text-primary"),
    dcc.Graph(id="gantt-chart", figure=generate_gantt(data)),
    dbc.Button("Exportar para Excel", id="btn-export", color="success", className="my-3"),
    dcc.Download(id="download-dataframe-xlsx"),
])

@app.callback(
    Output("download-dataframe-xlsx", "data"),
    Input("btn-export", "n_clicks"),
    prevent_initial_call=True,
)
def export_to_excel(n):
    folder = "exports"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "export_gantt.xlsx")
    data.to_excel(path, index=False)
    return dcc.send_file(path)

if __name__ == "__main__":
    app.run(debug=False, host="0.0.0.0", port=8050)

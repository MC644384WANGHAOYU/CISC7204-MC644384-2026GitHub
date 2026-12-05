"""CISC7204 Assignment 2, Module 05 Final Lab 02.

Individual student: WANG HAOYU (MC644384)
AI disclosure: OpenAI Codex assisted with code completion, troubleshooting,
and documentation. The application was run locally and reviewed.
"""
import os
from pathlib import Path
import pandas as pd
import plotly.express as px
from dash import Dash, Input, Output, dcc, html

DATA_URL = Path(__file__).resolve().parent / "automobile-sales.csv"
data = pd.read_csv(DATA_URL)
year_list = sorted(data["Year"].dropna().astype(int).unique().tolist())

app = Dash(__name__)
app.title = "Automobile Sales Statistics Dashboard"
app.layout = html.Div([
    html.H1("Automobile Sales Statistics Dashboard", style={"textAlign": "center", "color": "#503D36", "fontSize": 24, "margin": "10px 0"}),
    html.P("Individual submission — WANG HAOYU (MC644384)", style={"textAlign": "center", "fontWeight": "bold", "color": "#1f4e79", "margin": "6px 0"}),
    html.P("Source: instructor-provided synthetic teaching dataset. The official course overview states that no real data were used.", style={"fontSize": 13}),
    html.Div([
        html.Label("Select Statistics", style={"fontWeight": "bold"}),
        dcc.Dropdown(id="dropdown-statistics", options=[
            {"label": "Yearly Statistics", "value": "Yearly Statistics"},
            {"label": "Recession Period Statistics", "value": "Recession Period Statistics"},
        ], placeholder="Select a report type", value="Select Statistics", clearable=False),
    ], style={"width": "48%", "display": "inline-block", "padding": "0.5%"}),
    html.Div([
        html.Label("Select Year", style={"fontWeight": "bold"}),
        dcc.Dropdown(id="select-year", options=[{"label": i, "value": i} for i in year_list], value="Select-year", placeholder="Select-year", clearable=False, disabled=True),
    ], style={"width": "48%", "display": "inline-block", "padding": "0.5%"}),
    html.Div(id="output-container", className="chart-grid", style={"display":"flex", "flexDirection":"column"}),
], style={"maxWidth": "1500px", "margin": "0 auto", "fontFamily": "Arial"})

@app.callback(Output("select-year", "disabled"), Input("dropdown-statistics", "value"))
def update_input_container(selected_statistics):
    return selected_statistics != "Yearly Statistics"

@app.callback(Output("output-container", "children"), [Input("dropdown-statistics", "value"), Input("select-year", "value")])
def update_output_container(selected_statistics, input_year):
    if selected_statistics == "Recession Period Statistics":
        recession_data = data[data["Recession"] == 1]
        yearly_rec = recession_data.groupby("Year", as_index=False)["Automobile_Sales"].mean()
        average_sales = recession_data.groupby("Vehicle_Type", as_index=False)["Automobile_Sales"].mean()
        exp_rec = recession_data.groupby("Vehicle_Type", as_index=False)["Advertising_Expenditure"].sum()
        unemp_data = recession_data.groupby(["unemployment_rate", "Vehicle_Type"], as_index=False)["Automobile_Sales"].mean()
        figures = [
            px.line(yearly_rec, x="Year", y="Automobile_Sales", markers=True, title="Average Sales during Recession Years"),
            px.bar(average_sales, x="Vehicle_Type", y="Automobile_Sales", title="Average Sales by Vehicle Type – Recessions"),
            px.pie(exp_rec, values="Advertising_Expenditure", names="Vehicle_Type", title="Advertising Share by Vehicle Type – Recessions"),
            px.bar(unemp_data, x="unemployment_rate", y="Automobile_Sales", color="Vehicle_Type",
                   labels={"unemployment_rate": "Unemployment Rate", "Automobile_Sales": "Average Automobile Sales"},
                   title="Unemployment Rate vs Sales by Vehicle Type"),
        ]
    elif selected_statistics == "Yearly Statistics" and input_year in year_list:
        year = int(input_year)
        yearly_data = data[data["Year"] == year]
        yas = data.groupby("Year", as_index=False)["Automobile_Sales"].mean()
        mas = yearly_data.groupby("Month", as_index=False)["Automobile_Sales"].sum()
        month_order = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
        mas["Month"] = pd.Categorical(mas["Month"], categories=month_order, ordered=True)
        mas = mas.sort_values("Month")
        avr_vdata = yearly_data.groupby("Vehicle_Type", as_index=False)["Automobile_Sales"].mean()
        exp_data = yearly_data.groupby("Vehicle_Type", as_index=False)["Advertising_Expenditure"].sum()
        figures = [
            px.line(yas, x="Year", y="Automobile_Sales", markers=True, title="Yearly Average Automobile Sales"),
            px.line(mas, x="Month", y="Automobile_Sales", markers=True, title=f"Monthly Automobile Sales – {year}"),
            px.bar(avr_vdata, x="Vehicle_Type", y="Automobile_Sales", title=f"Average Sales by Vehicle Type – {year}"),
            px.pie(exp_data, values="Advertising_Expenditure", names="Vehicle_Type", title=f"Advertising Spend by Vehicle Type – {year}"),
        ]
    else:
        return html.P("Select a report type and, for yearly statistics, select a valid year.")
    for fig in figures:
        fig.update_layout(height=270, title_font_size=13, margin={"l": 50, "r": 25, "t": 45, "b": 50})
    charts = [dcc.Graph(figure=fig, style={"width": "50%", "height": "270px"}) for fig in figures]
    return [html.Div(charts[:2], style={"display": "flex"}), html.Div(charts[2:], style={"display": "flex"})]

if __name__ == "__main__":
    app.run(debug=False, host="127.0.0.1", port=int(os.getenv("PORT", "8050")))

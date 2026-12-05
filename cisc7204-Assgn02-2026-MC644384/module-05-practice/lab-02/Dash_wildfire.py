"""CISC7204 Assignment 2, Module 05 Practice Lab 02.

Individual student: WANG HAOYU (MC644384)
AI disclosure: OpenAI Codex assisted with code completion, troubleshooting,
and documentation. The application was run locally and reviewed.
"""
import os
from pathlib import Path
import pandas as pd
import plotly.express as px
from dash import Dash, Input, Output, dcc, html

DATA_URL = Path(__file__).resolve().parent / "Historical_Wildfires.csv"
data = pd.read_csv(DATA_URL)
data["Year"] = pd.to_datetime(data["Date"]).dt.year
data["Month"] = pd.to_datetime(data["Date"]).dt.month

regions = {"NSW": "New South Wales", "NT": "Northern Territory", "QL": "Queensland", "SA": "South Australia", "TA": "Tasmania", "VI": "Victoria", "WA": "Western Australia"}
app = Dash(__name__)
app.title = "Australia Wildfire Dashboard"
app.layout = html.Div([
    html.H1("Australia Wildfire Dashboard", style={"textAlign": "center", "color": "#503D36", "fontSize": 26, "margin": "10px 0"}),
    html.P("Individual submission — WANG HAOYU (MC644384)", style={"textAlign": "center", "fontWeight": "bold", "color": "#1f4e79"}),
    html.P("Select a region and year to analyse monthly wildfire activity."),
    html.H2("Select Region", style={"fontSize":20,"margin":"10px 0"}),
    dcc.RadioItems(id="region", options=[{"label": name, "value": code} for code, name in regions.items()], value="NSW", inline=True),
    html.H2("Select Year", style={"fontSize":20,"margin":"10px 0"}),
    dcc.Dropdown(id="year", options=[{"label": y, "value": y} for y in range(2005, 2021)], value=2005, clearable=False),
    html.Div([html.Div(id="plot1", style={"width":"50%"}), html.Div(id="plot2", style={"width":"50%"})], style={"display":"flex"}),
], style={"maxWidth": "1400px", "margin": "0 auto", "fontFamily": "Arial"})

@app.callback([Output("plot1", "children"), Output("plot2", "children")], [Input("region", "value"), Input("year", "value")])
def update_dashboard(region, year):
    selected = data[(data["Region"] == region) & (data["Year"] == int(year))]
    monthly_area = selected.groupby("Month", as_index=False)["Estimated_fire_area"].mean()
    monthly_count = selected.groupby("Month", as_index=False)["Count"].mean()
    pie = px.pie(monthly_area, values="Estimated_fire_area", names="Month",
                 title=f"Avg Fire Area by Month – {region} ({year})")
    bar = px.bar(monthly_count, x="Month", y="Count",
                 title=f"Avg Pixel Count by Month – {region} ({year})")
    pie.update_layout(title_font_size=15)
    bar.update_layout(title_font_size=15)
    return [dcc.Graph(figure=pie), dcc.Graph(figure=bar)]

if __name__ == "__main__":
    app.run(debug=False, host="127.0.0.1", port=int(os.getenv("PORT", "8050")))

import dash
from dash import html, dcc
import plotly.express as px
import pandas as pd

# sample data
sales_data = pd.DataFrame(
    {
        "Product": ["Apples", "Oranges", "Bananas", "Grapes"],
        "Sales": [120, 150, 90, 110],
        "Region": ["North", "South", "East", "West"],
    }
)

fig = px.bar(
    sales_data,
    x="Product",
    y="Sales",
    color="Region",
    title="Product Sales by Region",
)

app = dash.Dash(__name__)
app.layout = html.Div(
    [
        html.H1("Sample Dashboard"),
        html.P("A simple dashboard example using Dash and Plotly."),
        dcc.Graph(id="sales-chart", figure=fig),
        html.Div(
            [
                html.Div(html.Strong("Total Sales: "), style={"marginRight": "8px"}),
                html.Span(f"{sales_data['Sales'].sum()} units"),
            ],
            style={"padding": "20px", "backgroundColor": "#f9f9f9", "borderRadius": "8px"},
        ),
    ],
    style={"width": "80%", "margin": "auto", "fontFamily": "Arial, sans-serif"},
)

if __name__ == "__main__":
    app.run_server(debug=True)

from dash import html, dcc, Dash, Input, Output
import pandas as pd
import plotly.express as px

# Read the data
literacy_rates = pd.read_csv("data/literacy_rates.csv")
marital_status = pd.read_csv("data/Marital_status.csv")
employment_status = pd.read_csv("data/employment_status.csv")
employment_status_p = pd.read_csv("data/Province_wise_employment_status.csv")
# Create the Dash app
app = Dash(__name__)
app.title = "Data Visualization"

# Define the layout
app.layout = dcc.Tabs([
    dcc.Tab(label="Literacy rates", children=[
        html.Div([
            html.H1("Literacy Rates According to Districts"),
            html.Label("Select Province"),
            dcc.Dropdown(
                id="province",
                options=[
                    {'label': 'Koshi', 'value': 'Koshi'},
                    {'label': 'Madesh', 'value': 'Madesh'},
                    {'label': 'Bagmati', 'value': 'Bagmati'},
                    {'label': 'Gandaki', 'value': 'Gandaki'},
                    {'label': 'Lumbini', 'value': 'Lumbini'},
                    {'label': 'Karnali', 'value': 'Karnali'},
                    {'label': 'Sudurpaschim', 'value': 'Sudurpaschim'}
                ],
                value="Koshi"
            ),
            dcc.Graph(id="lit_rate")
        ])
    ]),
    dcc.Tab(label="Marital Status", children=[
        html.Div([
            html.H1("Marital Status of Nepal"),
            dcc.Dropdown(
                id="m_option",
                options=[
                    {"label": "Overall", "value": "Overall"},
                    {"label": "Male", "value": "Male"},
                    {"label": "Female", "value": "Female"}
                ],
                value="Overall"
            ),
            dcc.Graph(id="marital_status")
        ])
    ]),
    dcc.Tab(label="Employment Status", children=[
        html.Div([
            html.H1("Employment Status of Nepal"),
            dcc.Dropdown(
                id="e_option",
                options=[
                    {"label": "Overall", "value": "Overall"},
                    {"label": "Male", "value": "Male"},
                    {"label": "Female", "value": "Female"}
                ],
                value="Overall"
            ),
            dcc.Graph(id="employment_status"),
            html.Hr(),
            html.H1("Province wise Employment Status"),
            dcc.Dropdown(
                id="e_province",
                options=[
                    {'label': 'Koshi', 'value': 'Koshi'},
                    {'label': 'Madesh', 'value': 'Madesh'},
                    {'label': 'Bagmati', 'value': 'Bagmati'},
                    {'label': 'Gandaki', 'value': 'Gandaki'},
                    {'label': 'Lumbini', 'value': 'Lumbini'},
                    {'label': 'Karnali', 'value': 'Karnali'},
                    {'label': 'Sudurpaschim', 'value': 'Sudurpaschim'}
                ],
                value="Koshi"
            ),
            dcc.Dropdown(
                id="ep_option",
                options=[
                    {"label": "Overall", "value": "Overall"},
                    {"label": "Male", "value": "Male"},
                    {"label": "Female", "value": "Female"}
                ],
                value="Overall"
            ),
            dcc.Graph(id="province_employment_status")
        ])
    ])
])

# Callbacks
# Literacy Status Server
@app.callback(
    Output("lit_rate", "figure"),
    Input("province", "value")
)
def update_graph_lit_rate(province):
    df = literacy_rates[literacy_rates["Province"] == province]
    fig = px.bar(df, x="District", y="Total")
    return fig

# Marital Status Server
@app.callback(
    Output("marital_status", "figure"),
    Input("m_option", "value")
)
def update_graph_marital_status(gender):
    if gender == "Male":
        column = "Male"
    elif gender == "Female":
        column = "Female"
    else:
        column = "Total"
    fig = px.pie(marital_status, values=column, names='category', title=f"Marital status ({column})")
    return fig

# Employment Status Server
@app.callback(
    Output("employment_status", "figure"),
    Input("e_option", "value")
)
def update_graph_employment_status(gender):
    if gender == "Male":
        column = "Male"
    elif gender == "Female":
        column = "Female"
    else:
        column = "Total"
    fig = px.pie(employment_status, values=column, names='EmploymentStatus', title=f"Employment status ({column})")
    return fig

# Province wise employment status Server
@app.callback(
    Output("province_employment_status", "figure"),
    [Input("ep_option", "value"),Input("province","value")]
)
def update_graph_employment_status_province(gender, province):
    employment_status1 = employment_status_p[employment_status_p["Province"] == province]
    if gender == "Male":
        column = "Male"
    elif gender == "Female":
        column = "Female"
    else:
        column = "Total"
    fig = px.pie(employment_status1, values=column, names='EmploymentStatus', title=f"Employment status ({column}) of {province} province")
    return fig

if __name__ == "__main__":
    app.run_server(debug=True)

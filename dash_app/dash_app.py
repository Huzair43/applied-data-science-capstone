# =============================================================================
# SpaceX Falcon 9 — First Stage Landing Prediction
# Notebook 7 · Interactive Dashboard with Plotly Dash
# =============================================================================
#
# Overview
# --------
# This application builds an interactive dashboard to explore SpaceX launch
# data in real-time. Users can filter by launch site and payload mass range
# to visually identify patterns in landing success rates.
#
# Tasks completed
# ---------------
# TASK 1 : Launch Site dropdown input component
# TASK 2 : Pie chart callback — success counts by site
# TASK 3 : Payload range slider input component
# TASK 4 : Scatter chart callback — payload vs outcome by booster version
#
# Run
# ---
#   python3 spacex_dash_app.py
#   Then open http://127.0.0.1:8050 in your browser
# =============================================================================

import pandas as pd
import dash
from dash import dcc, html
from dash.dependencies import Input, Output
import plotly.express as px

# -----------------------------------------------------------------------------
# 1. Load dataset
# -----------------------------------------------------------------------------
spacex_df = pd.read_csv('../Datasets/spacex_launch_dash.csv')

min_payload = spacex_df['Payload Mass (kg)'].min()
max_payload = spacex_df['Payload Mass (kg)'].max()

# -----------------------------------------------------------------------------
# 2. Initialise the Dash app
# -----------------------------------------------------------------------------
app = dash.Dash(__name__)

# -----------------------------------------------------------------------------
# 3. App layout
# -----------------------------------------------------------------------------
app.layout = html.Div(children=[

    # Page title
    html.H1(
        'SpaceX Launch Records Dashboard',
        style={'textAlign': 'center', 'color': '#503D36', 'font-size': 40}
    ),

    # ------------------------------------------------------------------
    # TASK 1: Launch Site dropdown
    # Allows the user to select ALL sites or one specific site.
    # The default value is ALL so the pie chart shows global success counts.
    # ------------------------------------------------------------------
    dcc.Dropdown(
        id='site-dropdown',
        options=[
            {'label': 'All Sites', 'value': 'ALL'},
        ] + [
            {'label': site, 'value': site}
            for site in spacex_df['Launch Site'].unique()
        ],
        value='ALL',
        placeholder='Select a Launch Site here',
        searchable=True
    ),

    html.Br(),

    # Pie chart — rendered by TASK 2 callback
    html.Div(dcc.Graph(id='success-pie-chart')),

    html.Br(),

    html.P("Payload range (Kg):"),

    # ------------------------------------------------------------------
    # TASK 3: Payload range slider
    # Lets the user filter launches by payload mass (0 – 10 000 kg).
    # Both handles are passed as a list [low, high] to the scatter callback.
    # ------------------------------------------------------------------
    dcc.RangeSlider(
        id='payload-slider',
        min=0,
        max=10000,
        step=1000,
        marks={i: f'{i}' for i in range(0, 11000, 1000)},
        value=[min_payload, max_payload]
    ),

    html.Br(),

    # Scatter chart — rendered by TASK 4 callback
    html.Div(dcc.Graph(id='success-payload-scatter-chart')),
])

# -----------------------------------------------------------------------------
# TASK 2: Callback — Pie chart
# -----------------------------------------------------------------------------
# Input  : selected value from the site dropdown
# Output : figure for the success-pie-chart
#
# Logic:
#   ALL sites selected → pie shows total success launches per site
#   One site selected  → pie shows class=1 vs class=0 for that site only
# -----------------------------------------------------------------------------
@app.callback(
    Output(component_id='success-pie-chart', component_property='figure'),
    Input(component_id='site-dropdown', component_property='value')
)
def get_pie_chart(entered_site):
    if entered_site == 'ALL':
        # Count successful launches (class=1) per site
        fig = px.pie(
            spacex_df[spacex_df['class'] == 1],
            names='Launch Site',
            title='Total Successful Launches by Site'
        )
    else:
        # Filter to the selected site, then count success vs failure
        filtered_df = spacex_df[spacex_df['Launch Site'] == entered_site]
        outcome_counts = filtered_df['class'].value_counts().reset_index()
        outcome_counts.columns = ['class', 'count']
        outcome_counts['Outcome'] = outcome_counts['class'].map({1: 'Success', 0: 'Failure'})

        fig = px.pie(
            outcome_counts,
            values='count',
            names='Outcome',
            title=f'Success vs Failure — {entered_site}',
            color='Outcome',
            color_discrete_map={'Success': 'green', 'Failure': 'red'}
        )
    return fig


# -----------------------------------------------------------------------------
# TASK 4: Callback — Scatter chart
# -----------------------------------------------------------------------------
# Inputs : site dropdown value + payload slider [low, high]
# Output : figure for the success-payload-scatter-chart
#
# Logic:
#   ALL sites selected → scatter all launches within payload range
#   One site selected  → scatter only that site's launches in range
#   Color encodes the Booster Version Category so we can compare versions
# -----------------------------------------------------------------------------
@app.callback(
    Output(component_id='success-payload-scatter-chart', component_property='figure'),
    [
        Input(component_id='site-dropdown', component_property='value'),
        Input(component_id='payload-slider', component_property='value')
    ]
)
def get_scatter_chart(entered_site, payload_range):
    low, high = payload_range

    # Filter by payload range first
    mask = (
        (spacex_df['Payload Mass (kg)'] >= low) &
        (spacex_df['Payload Mass (kg)'] <= high)
    )
    filtered_df = spacex_df[mask]

    # Further filter by site if needed
    if entered_site != 'ALL':
        filtered_df = filtered_df[filtered_df['Launch Site'] == entered_site]
        title = f'Payload vs Outcome — {entered_site}'
    else:
        title = 'Payload vs Outcome — All Sites'

    fig = px.scatter(
        filtered_df,
        x='Payload Mass (kg)',
        y='class',
        color='Booster Version Category',
        title=title,
        labels={'class': 'Launch Outcome (1=Success, 0=Failure)'},
        hover_data=['Launch Site']
    )
    return fig


# -----------------------------------------------------------------------------
# 4. Run the server
# -----------------------------------------------------------------------------
if __name__ == '__main__':
    app.run(debug=True)

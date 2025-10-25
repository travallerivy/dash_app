from plotly.data import gapminder
from dash import dcc, html, Dash, callback, Input, Output
import plotly.express as px
import plotly.graph_objects as go

# Initialize app with suppress_callback_exceptions
css = ["https://cdn.jsdelivr.net/npm/bootstrap@5.3.1/dist/css/bootstrap.min.css"]
app = Dash(
    name="Gapminder Dashboard",
    external_stylesheets=css,
    suppress_callback_exceptions=True
)

# DATASET
gapminder_df = gapminder(datetimes=True, centroids=True, pretty_names=True)
gapminder_df["Year"] = gapminder_df.Year.dt.year


# CHARTS
def create_table():
    fig = go.Figure(data=[go.Table(
        header=dict(
            values=list(gapminder_df.columns),
            align='left',
            fill_color='#4CAF50',
            font=dict(size=11, color='white')
        ),
        cells=dict(
            values=gapminder_df.values.T,
            align='left',
            fill_color='#f0f0f0',
            font=dict(size=10)
        )
    )])
    fig.update_layout(
        paper_bgcolor="#ffffff",
        margin={"t": 10, "l": 5, "r": 5, "b": 5},
        height=450
    )
    return fig


def create_population_chart(continent="Asia", year=1952):
    try:
        filtered_df = gapminder_df[
            (gapminder_df["Continent"] == continent) &
            (gapminder_df["Year"] == year)
            ]
        filtered_df = filtered_df.sort_values(by="Population", ascending=False).head(12)

        fig = px.bar(
            filtered_df,
            x="Country",
            y="Population",
            color="Country",
            title=f"Top 12 Countries by Population<br>{continent} - {year}",
            text_auto='.2s'
        )
        fig.update_layout(
            paper_bgcolor="#ffffff",
            plot_bgcolor="#f8f9fa",
            height=450,
            showlegend=False,
            xaxis_tickangle=-45
        )
        return fig
    except Exception as e:
        print(f"Error: {e}")
        return go.Figure()


def create_population_pie(year=1952):
    try:
        filtered_df = gapminder_df[gapminder_df["Year"] == year]
        continent_pop = filtered_df.groupby("Continent")["Population"].sum().reset_index()

        fig = px.pie(
            continent_pop,
            values="Population",
            names="Continent",
            title=f"Continental Population Share - {year}",
            hole=0.4,
            color_discrete_sequence=px.colors.qualitative.Set3
        )
        fig.update_traces(
            textposition='inside',
            textinfo='percent+label',
            textfont_size=12
        )
        fig.update_layout(
            paper_bgcolor="#ffffff",
            height=450
        )
        return fig
    except Exception as e:
        print(f"Error: {e}")
        return go.Figure()


def create_gdp_chart(continent="Asia", year=1952):
    try:
        filtered_df = gapminder_df[
            (gapminder_df["Continent"] == continent) &
            (gapminder_df["Year"] == year)
            ]
        filtered_df = filtered_df.sort_values(by="GDP per Capita", ascending=False).head(12)

        fig = px.bar(
            filtered_df,
            x="Country",
            y="GDP per Capita",
            color="Country",
            title=f"Top 12 Countries by GDP per Capita<br>{continent} - {year}",
            text_auto='.2s'
        )
        fig.update_layout(
            paper_bgcolor="#ffffff",
            plot_bgcolor="#f8f9fa",
            height=450,
            showlegend=False,
            xaxis_tickangle=-45
        )
        return fig
    except Exception as e:
        print(f"Error: {e}")
        return go.Figure()


def create_life_exp_chart(continent="Asia", year=1952):
    try:
        filtered_df = gapminder_df[
            (gapminder_df["Continent"] == continent) &
            (gapminder_df["Year"] == year)
            ]
        filtered_df = filtered_df.sort_values(by="Life Expectancy", ascending=False).head(12)

        fig = px.bar(
            filtered_df,
            x="Country",
            y="Life Expectancy",
            color="Country",
            title=f"Top 12 Countries by Life Expectancy<br>{continent} - {year}",
            text_auto='.1f'
        )
        fig.update_layout(
            paper_bgcolor="#ffffff",
            plot_bgcolor="#f8f9fa",
            height=450,
            showlegend=False,
            xaxis_tickangle=-45
        )
        return fig
    except Exception as e:
        print(f"Error: {e}")
        return go.Figure()


def create_choropleth_map(variable, year):
    try:
        filtered_df = gapminder_df[gapminder_df["Year"] == year]

        fig = px.choropleth(
            filtered_df,
            color=variable,
            locations="ISO Alpha Country Code",
            locationmode="ISO-3",
            color_continuous_scale="Viridis",
            hover_data=["Country", variable],
            title=f"{variable} - Global Distribution [{year}]"
        )
        fig.update_layout(
            dragmode=False,
            paper_bgcolor="#ffffff",
            height=450,
            margin={"l": 0, "r": 0, "t": 40, "b": 0}
        )
        return fig
    except Exception as e:
        print(f"Error: {e}")
        return go.Figure()


# WIDGETS
continents = sorted(gapminder_df["Continent"].unique())
years = sorted(gapminder_df["Year"].unique())

# Dropdown styling
dropdown_style = {
    'width': '100%',
    'margin-bottom': '10px'
}

# APP LAYOUT
app.layout = html.Div([
    # Header
    html.Div([
        html.H1(
            "🌍 Gapminder Dataset Analysis Dashboard",
            style={
                'textAlign': 'center',
                'color': '#2c3e50',
                'fontWeight': 'bold',
                'padding': '20px',
                'backgroundColor': '#ecf0f1',
                'borderRadius': '10px',
                'marginBottom': '20px'
            }
        )
    ]),

    # Row 1: Dataset and Population Bar Chart
    html.Div([
        html.Div([
            html.Div([
                html.H4("📋 Dataset Overview", style={'textAlign': 'center', 'color': '#34495e'}),
                html.Div(style={'height': '10px'}),
                dcc.Graph(id="dataset", figure=create_table(), config={'displayModeBar': False})
            ], style={'backgroundColor': 'white', 'padding': '15px', 'borderRadius': '8px',
                      'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'})
        ], className="col-md-6", style={'padding': '10px'}),

        html.Div([
            html.Div([
                html.H4("👥 Population by Country", style={'textAlign': 'center', 'color': '#34495e'}),
                html.Label("Select Continent:", style={'fontWeight': 'bold', 'marginTop': '10px'}),
                dcc.Dropdown(
                    id="cont_pop",
                    options=[{"label": c, "value": c} for c in continents],
                    value="Asia",
                    clearable=False,
                    style=dropdown_style
                ),
                html.Label("Select Year:", style={'fontWeight': 'bold', 'marginTop': '10px'}),
                dcc.Dropdown(
                    id="year_pop",
                    options=[{"label": str(y), "value": y} for y in years],
                    value=1952,
                    clearable=False,
                    style=dropdown_style
                ),
                dcc.Graph(id="population", config={'displayModeBar': False})
            ], style={'backgroundColor': 'white', 'padding': '15px', 'borderRadius': '8px',
                      'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'})
        ], className="col-md-6", style={'padding': '10px'}),
    ], className="row", style={'marginBottom': '20px'}),

    # Row 2: Population Pie and GDP
    html.Div([
        html.Div([
            html.Div([
                html.H4("🥧 Continental Population Distribution", style={'textAlign': 'center', 'color': '#34495e'}),
                html.Label("Select Year:", style={'fontWeight': 'bold', 'marginTop': '10px'}),
                dcc.Dropdown(
                    id="year_pie",
                    options=[{"label": str(y), "value": y} for y in years],
                    value=1952,
                    clearable=False,
                    style=dropdown_style
                ),
                dcc.Graph(id="population_pie", config={'displayModeBar': False})
            ], style={'backgroundColor': 'white', 'padding': '15px', 'borderRadius': '8px',
                      'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'})
        ], className="col-md-6", style={'padding': '10px'}),

        html.Div([
            html.Div([
                html.H4("💰 GDP per Capita", style={'textAlign': 'center', 'color': '#34495e'}),
                html.Label("Select Continent:", style={'fontWeight': 'bold', 'marginTop': '10px'}),
                dcc.Dropdown(
                    id="cont_gdp",
                    options=[{"label": c, "value": c} for c in continents],
                    value="Asia",
                    clearable=False,
                    style=dropdown_style
                ),
                html.Label("Select Year:", style={'fontWeight': 'bold', 'marginTop': '10px'}),
                dcc.Dropdown(
                    id="year_gdp",
                    options=[{"label": str(y), "value": y} for y in years],
                    value=1952,
                    clearable=False,
                    style=dropdown_style
                ),
                dcc.Graph(id="gdp", config={'displayModeBar': False})
            ], style={'backgroundColor': 'white', 'padding': '15px', 'borderRadius': '8px',
                      'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'})
        ], className="col-md-6", style={'padding': '10px'}),
    ], className="row", style={'marginBottom': '20px'}),

    # Row 3: Life Expectancy and Map
    html.Div([
        html.Div([
            html.Div([
                html.H4("❤️ Life Expectancy", style={'textAlign': 'center', 'color': '#34495e'}),
                html.Label("Select Continent:", style={'fontWeight': 'bold', 'marginTop': '10px'}),
                dcc.Dropdown(
                    id="cont_life_exp",
                    options=[{"label": c, "value": c} for c in continents],
                    value="Asia",
                    clearable=False,
                    style=dropdown_style
                ),
                html.Label("Select Year:", style={'fontWeight': 'bold', 'marginTop': '10px'}),
                dcc.Dropdown(
                    id="year_life_exp",
                    options=[{"label": str(y), "value": y} for y in years],
                    value=1952,
                    clearable=False,
                    style=dropdown_style
                ),
                dcc.Graph(id="life_expectancy", config={'displayModeBar': False})
            ], style={'backgroundColor': 'white', 'padding': '15px', 'borderRadius': '8px',
                      'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'})
        ], className="col-md-6", style={'padding': '10px'}),

        html.Div([
            html.Div([
                html.H4("🗺️ Global Geographic Distribution", style={'textAlign': 'center', 'color': '#34495e'}),
                html.Label("Select Variable:", style={'fontWeight': 'bold', 'marginTop': '10px'}),
                dcc.Dropdown(
                    id="var_map",
                    options=[
                        {"label": v, "value": v}
                        for v in ["Population", "GDP per Capita", "Life Expectancy"]
                    ],
                    value="Life Expectancy",
                    clearable=False,
                    style=dropdown_style
                ),
                html.Label("Select Year:", style={'fontWeight': 'bold', 'marginTop': '10px'}),
                dcc.Dropdown(
                    id="year_map",
                    options=[{"label": str(y), "value": y} for y in years],
                    value=1952,
                    clearable=False,
                    style=dropdown_style
                ),
                dcc.Graph(id="choropleth_map", config={'displayModeBar': False})
            ], style={'backgroundColor': 'white', 'padding': '15px', 'borderRadius': '8px',
                      'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'})
        ], className="col-md-6", style={'padding': '10px'}),
    ], className="row", style={'marginBottom': '20px'}),

], className="container-fluid", style={
    'backgroundColor': '#e8f4f8',
    'minHeight': '100vh',
    'padding': '20px'
})


# CALLBACKS
@callback(
    Output("population", "figure"),
    [Input("cont_pop", "value"), Input("year_pop", "value")]
)
def update_population_chart(continent, year):
    return create_population_chart(continent, year)


@callback(
    Output("population_pie", "figure"),
    [Input("year_pie", "value")]
)
def update_population_pie(year):
    return create_population_pie(year)


@callback(
    Output("gdp", "figure"),
    [Input("cont_gdp", "value"), Input("year_gdp", "value")]
)
def update_gdp_chart(continent, year):
    return create_gdp_chart(continent, year)


@callback(
    Output("life_expectancy", "figure"),
    [Input("cont_life_exp", "value"), Input("year_life_exp", "value")]
)
def update_life_exp_chart(continent, year):
    return create_life_exp_chart(continent, year)


@callback(
    Output("choropleth_map", "figure"),
    [Input("var_map", "value"), Input("year_map", "value")]
)
def update_map(var_map, year):
    return create_choropleth_map(var_map, year)


if __name__ == "__main__":
    print("🚀 Starting Gapminder Dashboard...")
    print("📊 Open your browser to: http://127.0.0.1:8050/")
    app.run(debug=True, port=8050, use_reloader=True)


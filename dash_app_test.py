import dash
from dash import dcc, html
from dash.dependencies import Input, Output, State
import plotly.express as px
from fetch_data import fetch_data  # Assuming fetch_data.py is implemented for fetching data
import os
import pandas as pd
from key_value import insert_into_sensitive_pattern
import datetime
import dash_bootstrap_components as dbc
from fetch_data_files import get_file_pattern_type

# Initialize the Dash app
external_stylesheets = ['https://stackpath.bootstrapcdn.com/bootstrap/4.5.2/css/bootstrap.min.css', '/static/dashboard.css']
app = dash.Dash(__name__, external_stylesheets=external_stylesheets)

# Fetch data from the database
query = "SELECT * FROM Logged_messages where user_id!='None' and message_text!='None' and message_text is not null and message_text!=''"

user_query = "SELECT * FROM Logged_messages FULL JOIN slackusers ON slackusers.slack_user_id = Logged_messages.user_id WHERE Logged_messages.user_id IS NOT NULL AND Logged_messages.user_id != '' AND Logged_messages.message_text IS NOT NULL AND Logged_messages.message_text != '';"
df_users = fetch_data(user_query)
print(df_users)

users = df_users['user_name'].unique().tolist()
users = list(users)
print(users)

insert_into_sensitive_pattern()  # to insert username sensitive pattern into sensitive pattern table
pattern_query = "Select * from Sensitive_pattern"
df_patterns = fetch_data(pattern_query)
df_patterns = df_patterns[df_patterns['sensitive_pattern'] != 'NaN']

df_files = get_file_pattern_type()
print(df_files)

df = fetch_data(query)
df_transformed = df_users.groupby(['user_name', 'is_sensitive']).size().reset_index(name='count')
df_type = df.groupby(['type', 'is_sensitive']).size().reset_index(name='datatype')
df_time_true = df[df['is_sensitive'] == True].groupby('timestamp').size().reset_index(name='time_count')
df_sensitive = df.groupby(['is_sensitive']).size().reset_index(name='sens_count')
df_analytics = df[df['message_text'].notnull()]
df_pattern_count = df_patterns.groupby(['user_name','sensitive_pattern']).size().reset_index(name='count')

# Define the layout of the app
app.layout = html.Div(children=[
    html.H1('SLACK DASHBOARD', style={
        'textAlign': 'center',
        'color': 'rgb(197 22 22)',  # Dark gray text color
        'fontFamily': 'Arial, sans-serif',  # Modern sans-serif font
        'fontSize': '46px',  # Larger font size for emphasis
        'fontWeight': 'bold',  # Bold text for emphasis
        'margin': '0px '  # Margin for spacing
    }),

    html.Div([
        html.Button(
            html.Img(
                src="/static/night-mode.png",
                style={'display': 'block', 'margin': 'auto', 'width': '30px', 'height': '30px'}  # Square and reduced size
            ),
            id='theme-button',
            n_clicks=0,
            style={
                'position': 'absolute',
                'top': '10px',
                'right': '10px',
                'margin': '10px',
                'border': 'none',
                'borderRadius': '50px'
            }
        )
    ]),

    html.Hr(style={'backgroundColor': '#CCCCCC'}),
    html.Div([
        html.Div([
    dbc.Card(
        [
            dbc.CardBody([
                dcc.Graph(
                    id='stacked-graph',
                    style={'padding': '10px'},
                ),
            ], id='stacked-cardbody', style={'flex': '1 1 auto', 'min-height': '1px', 'overflow': 'hidden', 'width': 'inherit'}),
        ],
        style={'width': '25rem', 'border': 'none', 'background': '#424242', 'border-radius': '15px'},
    ),
], style={'display': 'inline-block', 'width': 'inherit', 'border-radius': '15px'}),


        html.Div([
            dbc.Card(
                [
                    dbc.CardBody([
                        dcc.Graph(
                            id='type-graph',
                            style={'padding': '15px'},
                        ),
                    ], id='type-cardbody', style={'flex': '1 1 auto', 'min-height': '1px', 'overflow': 'hidden', 'width': 'inherit'}),
                ],
                style={'width': '20rem','border':'none', 'background': '#424242'},
            ),
        ], style={'display': 'inline-block', 'padding': '20px', 'width': 'inherit', 'border-radius': 'inherit'}),

        html.Div([
            dbc.Card(
                [
                    dbc.CardBody([
                        dcc.Graph(
                            id='user-pie',
                            style={'padding': '15px'},
                        ),
                    ], id='user-cardbody', style={'flex': '1 1 auto', 'min-height': '1px', 'overflow': 'hidden', 'width': 'inherit'}),
                ],
                style={'width': '28rem','border':'none', 'background': '#424242'},
            ),
        ], style={'display': 'inline-block', 'padding': '20px', 'width': 'inherit', 'border-radius': 'inherit'}),

        html.Div([
            dbc.Card(
                [
                    dbc.CardBody([
                        dcc.Graph(
                            id='whole_pattern',
                            style={'padding': '15px'},
                        ),
                    ], id='pattern-cardbody', style={'flex': '1 1 auto', 'min-height': '1px', 'overflow': 'hidden', 'width': 'inherit'}),
                ],
                style={'width': '28rem','border':'none', 'background': '#424242'},
            ),
        ], style={'display': 'inline-block', 'padding': '20px', 'width': 'inherit', 'border-radius': 'inherit'}),

        html.Div([
            dbc.Card(
                [
                    dbc.CardBody([
                        dcc.Graph(
                            id='files-pie',
                            style={'padding': '15px'},
                        ),
                    ], id='user-cardbody', style={'flex': '1 1 auto', 'min-height': '1px', 'overflow': 'hidden', 'width': 'inherit'}),
                ],
                style={'width': '28rem','border':'none', 'background': '#424242'},
            ),
        ], style={'display': 'inline-block', 'padding': '20px', 'width': 'inherit', 'border-radius': 'inherit'}),

    ], 
    ),

    html.Hr(style={'backgroundColor': '#CCCCCC'}),

    html.Div([
        html.H2('Messages by User', style={'textAlign': 'center', 'fontFamily': 'Arial, sans-serif',
                                           'fontSize': '36px',
                                           'fontWeight': 'bold', 'color': 'rgb(197 22 22)'}),
        html.Div([
            dcc.Dropdown(
                id='user-dropdown',
                options=[{'label': user, 'value': user} for user in users],
                value=users[0],  # Default to the first user
                clearable=False,
                style={'width': '50%', 'margin': 'auto', 'color': 'grey'}
            ),
        ], style={'textAlign': 'center', 'padding': '20px'}),
        html.Div([
            html.Div([
                dbc.Card(
                    [
                        dbc.CardBody([
                            dcc.Graph(
                                id='user-pie_select',
                                style={'padding': '10px'},
                            ),
                        ], id='user-pie-cardbody', style={'flex': '1 1 auto', 'min-height': '1px', 'overflow': 'hidden', 'width': 'inherit'}),
                    ],
                    style={'width': '28rem','border':'none', 'background': '#424242'},
                ),
            ], style={'display': 'inline-block', 'padding': '20px', 'width': 'inherit', 'border-radius': 'inherit'}),

            html.Div([
                dbc.Card(
                    [
                        dbc.CardBody([
                            dcc.Graph(
                                id='sensitive_bar_select',
                                style={'padding': '10px'},
                            ),
                        ], id='sensitive-bar-cardbody', style={'flex': '1 1 auto', 'min-height': '1px', 'overflow': 'hidden', 'width': 'inherit'}),
                    ],
                    style={'width': '28rem','border':'none', 'background': '#424242'},
                ),
            ], style={'display': 'inline-block', 'padding': '20px', 'width': 'inherit', 'border-radius': 'inherit'}),
        ], style={'padding': '20px', 'display': 'flex', 'justify-content': 'space-evenly'}),
    ]),

    html.Hr(style={'backgroundColor': '#CCCCCC'}),

    html.Div([
        html.H2('Message Labels over a Time Range', style={'textAlign': 'center', 'fontFamily': 'Arial, sans-serif',
                                                           'fontSize': '36px',
                                                           'fontWeight': 'bold', 'color': 'rgb(197 22 22)'}),
        dcc.DatePickerRange(
            id='date-picker-range-time-sensitive',
            start_date=df_analytics['timestamp'].min(),
            end_date=df_analytics['timestamp'].max(),
            display_format='YYYY-MM-DD HH:mm',  # Format for displaying dates and times
            end_date_placeholder_text='Select end date',
            start_date_placeholder_text='Select start date',
            style={'margin': 'auto', 'justifycontent': 'center'}
        ),
        dcc.RangeSlider(
            id='time-slider',
            min=df_analytics['timestamp'].min(),
            max=df_analytics['timestamp'].max(),
            value=[df_analytics['timestamp'].min(), df_analytics['timestamp'].max()],
            step=None  # Allows for continuous slider movement
        ),
        html.Div([
                dbc.Card(
                    [
                        dbc.CardBody([
                            dcc.Graph(
                                id='time_sensitive',
                                style={'padding': '20px'}
                            ),
                        ], id='time-sens-cardbody', style={'flex': '1 1 auto', 'min-height': '1px', 'overflow': 'hidden', 'width': 'inherit'}),
                    ],
                    style={'width': '90rem','border':'none', 'background': '#424242'},
                ),
            ], style={'display': 'inline-block', 'padding': '20px', 'width': 'inherit', 'border-radius': 'inherit'}),
  
    ], style={'padding': '20px'}),

    html.Hr(style={'backgroundColor': '#CCCCCC'}),

    html.Div([
        html.H2('Sensitivity by message', style={'textAlign': 'center', 'fontFamily': 'Arial, sans-serif',
                                                 'fontSize': '36px',
                                                 'fontWeight': 'bold', 'color': 'rgb(197 22 22)'}),
         html.Div([
                dbc.Card(
                    [
                        dbc.CardBody([
                            dcc.Graph(
                                        id='message_sensitive',
                                        style={'padding': '20px'}
                                    ),
                        ], id='msg-sens-cardbody', style={'flex': '1 1 auto', 'min-height': '1px', 'overflow': 'hidden', 'width': 'inherit'}),
                    ],
                    style={'width': '90rem','border':'none','justify-content': 'space-evenly', 'background': '#424242'},
                ),
            ], style={'display': 'inline-block','justify-content': 'space-evenly', 'padding': '20px', 'width': 'inherit', 'border-radius': 'inherit'}),
                                         
        
    ], style={'padding': '20px'}),

    html.Hr(style={'backgroundColor': '#CCCCCC'}),
], id='main-div')


@app.callback(
    [Output('stacked-graph', 'figure'),
     Output('type-graph', 'figure'),
     Output('user-pie', 'figure'),
     Output('whole_pattern', 'figure'),
     Output('files-pie', 'figure'),
     Output('user-pie_select', 'figure'),
     Output('sensitive_bar_select', 'figure'),
     Output('time_sensitive', 'figure'),
     Output('message_sensitive', 'figure'),
     Output('main-div', 'style'),
     Output('stacked-cardbody', 'style'),
     Output('type-cardbody', 'style'),
     Output('user-cardbody', 'style'),
     Output('pattern-cardbody', 'style'),
     Output('user-pie-cardbody', 'style'),
     Output('sensitive-bar-cardbody', 'style'),
     Output('time-sens-cardbody', 'style'),
     Output('msg-sens-cardbody', 'style')],
    [Input('theme-button', 'n_clicks'),
     Input('user-dropdown', 'value'),
     Input('date-picker-range-time-sensitive', 'start_date'),
     Input('date-picker-range-time-sensitive', 'end_date'),
     Input('time-slider', 'value')]
)
def update_graphs(n_clicks, selected_user, start_date, end_date, slider_value):
    theme = 'plotly_dark' if n_clicks % 2 == 0 else 'plotly'
    background_color = '#1e1e1e' if n_clicks % 2 == 0 else '#d8d8d8'
    cardbody_color = '#2e2e2e' if n_clicks % 2 == 0 else '#BAC6D1'
    text_color = '#ffffff' if n_clicks % 2 == 0 else '#000000'

    # Update stacked-graph
    fig_stacked = px.bar(df_transformed, x='user_name', y='count', color='is_sensitive',
                         labels={'count': 'Message Label', 'is_sensitive': 'Sensitive'},
                         barmode='stack',
                         title='Analysis of User Message Types',
                         template=theme)

    # Update type-graph
    fig_type = px.bar(df_type, x='type', y='datatype', color='is_sensitive',
                      labels={'datatype': 'Message Label', 'is_sensitive': 'Sensitive'},
                      barmode='stack',
                      title='Text Message Classification',
                      template=theme)

    # Update user-pie
    fig_user_pie = px.pie(df, names='is_sensitive', title='Distribution of Sensitive and Insensitive Messages in Chat',
                          template=theme)

    # Update whole_pattern
    fig_whole_pattern = px.bar(df_pattern_count,
                               x='sensitive_pattern',
                               y='count',
                               labels={'sensitive_pattern': 'Types ', 'count': 'count'},
                               barmode='group',
                               title='Sensitive Message Classification',
                               template=theme)
    #files PII
    fig_files_pii = px.pie(df_files, names='sensitive_pattern',
                                title="Sensitive data distribution in files",
                                template=theme)

    # Update user-pie_select
    filtered_data = df_users[df_users['user_name'] == selected_user]
    fig_user_pie_select = px.pie(filtered_data, names='is_sensitive',
                                 title=f'Message Sensitivity Distribution for {selected_user}',
                                 template=theme)

    # Update sensitive-bar-select
    filtered_data = df_pattern_count[df_pattern_count['user_name'] == selected_user]
    fig_type_pattern = px.bar(filtered_data,
                              x='sensitive_pattern',
                              y='count',
                              labels={'sensitive_pattern': 'Types ', 'count': 'count'},
                              barmode='group',
                              title='Sensitive Message Classification',
                              template=theme)

    # Update time_sensitive
    filtered_data_time = df_analytics[(df_analytics['timestamp'] >= start_date) & (df_analytics['timestamp'] <= end_date) &
                                      (df_analytics['timestamp'] >= slider_value[0]) & (df_analytics['timestamp'] <= slider_value[1])]
    fig_time_sensitive = px.scatter(filtered_data_time, x='timestamp', y='is_sensitive', color='is_sensitive',
                                    labels={'is_sensitive': 'Message Label', 'timestamp': 'Timestamp'},
                                    hover_data=['timestamp', 'message_text'],
                                    template=theme)

    # Update message_sensitive
    fig_message_sensitive = px.scatter(df_analytics, x='message_text', y='is_sensitive', template=theme)

    return (fig_stacked, fig_type, fig_user_pie, fig_whole_pattern, fig_files_pii, fig_user_pie_select, fig_type_pattern,
            fig_time_sensitive, fig_message_sensitive,
            {'backgroundColor': background_color, 'color': text_color},
            {'backgroundColor': cardbody_color},
            {'backgroundColor': cardbody_color},
            {'backgroundColor': cardbody_color},
            {'backgroundColor': cardbody_color},
            {'backgroundColor': cardbody_color},
            {'backgroundColor': cardbody_color},
            {'backgroundColor': cardbody_color},
            {'backgroundColor': cardbody_color})


# Run the app
if __name__ == '__main__':
    app.run_server(debug=True)

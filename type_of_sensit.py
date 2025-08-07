import dash
from dash import dcc, html
from dash.dependencies import Input, Output
import plotly.express as px
from fetch_data import fetch_data  # Assuming fetch_data.py is implemented for fetching data
from key_value import insert_into_sensitive_pattern
import pandas as pd
import datetime
import dash_bootstrap_components as dbc
from fetch_data_files import get_file_pattern_type

# Initialize the Dash app
external_stylesheets = ['https://stackpath.bootstrapcdn.com/bootstrap/4.5.2/css/bootstrap.min.css', '/static/new.css']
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

    html.Div([
        html.Button(
            'Toggle Theme',
            id='theme-button',
            n_clicks=0,
            style={'position': 'absolute', 'top': '10px', 'right': '10px', 'borderRadius': '50px'}
        )
    ]),
     html.H1('SLACK DASHBOARD', style={'textAlign': 'center','margin-top':'20px','color':'white'}),
    html.Div([
   

    # html.Div([
    #     html.Button(
    #         html.Img(
    #             src="/static/night-mode.png",
    #             style={'width': '30px', 'height': '30px'}
    #         ),
    #         id='theme-button',
    #         n_clicks=0,
    #         style={'position': 'absolute', 'top': '10px', 'right': '10px', 'borderRadius': '50px'}
    #     )
    # ]),

    html.Hr(),
   
                        html.Div([
                            html.Div([
                            html.Div([
                            dcc.Graph(
                                id='stacked-graph',style={'padding-bottom': '25px','width':'inherit','height':'inherit'}
                            ), 
                            ],className="graph1"),
                              ],id="innersmall0"),

                            html.Div([  
                            html.Div([
                            dcc.Graph(
                                id='type-graph',style={'width':'inherit','height':'inherit'}
                            ), 
                            ],className="graph1"),
                            ],id="innersmall1"),
                                                   

                            html.Div([
                            html.Div([
                            dcc.Graph(
                            id='user-pie',style={'width':'inherit','height':'inherit'}
                            ), 
                            ],className="graph1"),
                             ],id="innersmall2"),
                              ],className="divis"),
                           
                        html.Div([   
                            html.Div([ 
                            html.Div([
                            dcc.Graph(
                                id='whole_pattern',style={'width':'inherit','height':'inherit'}
                            ), 
                            ],className="graph1"),
                            ],id="innersmall3"),

                        html.Div([
                            html.Div([
                            dcc.Graph(
                            id='file-pattern',style={'width':'inherit','height':'inherit'}
                            ), 
                            ],className="graph1"),
                             ],id="innersmall4"),


                             ],className="divi2"),
                    
              

               

                html.Div([

                    html.H2('Messages by User', style={'textAlign': 'center','margin-top':'10px','color':'white'}),
                    dcc.Dropdown(
                        id='user-dropdown',
                        options=[{'label': user, 'value': user} for user in users],
                        value=users[0],
                        clearable=False,
                        style={'width': '50%', 'margin': 'auto','border-radius':'10px'}
                    ),
                    
                     ] ,className="div2"),

                     
                        html.Div([
                    
                     html.Div([
                    html.Div([
                        html.Div([
                            dcc.Graph(
                            id='user-pie_select'
                            ,style={'width':'inherit','height':'inherit'}
                            ), 
                            ],className="graph2"),
                           ], className="div2inner"),
                             ] ,className="div3"),

                        html.Div([                             
                          html.Div([
                            html.Div([
                            dcc.Graph(
                            id='sensitive_bar_select'
                            ,style={'width':'inherit','height':'inherit'}
                            ), 
                            ],className="graph2"),
                            
                             ], className="div2inner"),
                               ] ,className="div3"),

                                 ],className="divis2"),
            
               
          


    html.Div([
        html.H2('Message Labels over a Time Range', style={'textAlign': 'center','margin-top':'20px','color':'white'}),
        
        dcc.DatePickerRange(
            id='date-picker-range-time-sensitive',
            start_date=df_analytics['timestamp'].min(),
            end_date=df_analytics['timestamp'].max(),
            display_format='YYYY-MM-DD HH:mm',
            end_date_placeholder_text='Select end date',
            start_date_placeholder_text='Select start date',
            style={'margin': 'auto','border-radius':'30px'}
        ),
        dcc.RangeSlider(
            id='time-slider',
            min=df_analytics['timestamp'].min(),
            max=df_analytics['timestamp'].max(),
            value=[df_analytics['timestamp'].min(), df_analytics['timestamp'].max()],
            step=None
        ),
       
           
                dcc.Graph(
                    id='time_sensitive'
                )
           
        
         ],className='maindiv', style={'padding': '20px'}),
    



    html.Div([
        html.H2('Sensitivity By Message', style={'textAlign': 'center','margin-top':'20px','color':'white'}),
      
           
                dcc.Graph(
                    id='message_sensitive'
                ),
        
       
    ],className='maindiv', style={'padding': '20px'}),
    

 
], id='main-div'),

],id='body')
@app.callback(
    [Output('stacked-graph', 'figure'),
     Output('type-graph', 'figure'),
     Output('user-pie', 'figure'),
     Output('whole_pattern', 'figure'),
     Output('file-pattern','figure'),
     Output('user-pie_select', 'figure'),
     Output('sensitive_bar_select', 'figure'),
     Output('time_sensitive', 'figure'),
     Output('message_sensitive', 'figure')],
    [Input('theme-button', 'n_clicks'),
     Input('user-dropdown', 'value'),
     Input('date-picker-range-time-sensitive', 'start_date'),
     Input('date-picker-range-time-sensitive', 'end_date'),
     Input('time-slider', 'value')]
)
def update_graphs(n_clicks,selected_user, start_date, end_date, slider_value):
    theme = 'plotly_dark' if n_clicks % 2 == 0 else 'plotly'
   


    fig_stacked = px.bar(df_transformed, 
                        x='user_name', 
                        y='count', 
                        color='is_sensitive',
                        labels={'count': 'Message Label', 'is_sensitive': 'Sensitive'},
                        barmode='stack',
                        title='Analysis of User Message Types',
                        template=theme,                      
                        )


    fig_stacked.update_layout(
        plot_bgcolor='rgba(0,0,0,0)' ,font=dict(size=10),
         paper_bgcolor='rgba(0,0,0,0)'  # Change background color to transparent
    )
 

    # Update type-graph
    fig_type = px.bar(df_type, x='type', y='datatype', color='is_sensitive',
                      labels={'datatype': 'Message Label', 'is_sensitive': 'Sensitive'},
                      barmode='stack',
                      title='Text Message Classification',
                      template=theme).update_layout(
        plot_bgcolor='rgba(0,0,0,0)' ,font=dict(size=10),
         paper_bgcolor='rgba(0,0,0,0)'  # Change background color to transparent
    )

    # Update user-pie
    fig_user_pie = px.pie(df, names='is_sensitive', title='Distribution of Sensitive a Messages ',
                          template=theme).update_layout(
        plot_bgcolor='rgba(0,0,0,0)' ,font=dict(size=10),
         paper_bgcolor='rgba(0,0,0,0)'  # Change background color to transparent
    )

    # Update whole_pattern
    fig_whole_pattern = px.bar(df_pattern_count,
                               x='sensitive_pattern',
                               y='count',
                               labels={'sensitive_pattern': 'Types ', 'count': 'Count'},
                               barmode='group',
                               title='Sensitive Message Classification',
                               template=theme).update_layout(
        plot_bgcolor='rgba(0,0,0,0)' ,
        font=dict(size=14,family='Times New Roman'),
         paper_bgcolor='rgba(0,0,0,0)'  # Change background color to transparent
    )

    fig_files_patern= px.pie(df_files, names='sensitive_pattern', title='Distribution of Sensitive and Insensitive Messages in Files',
                            template=theme).update_layout(
            plot_bgcolor='rgba(0,0,0,0)' ,font=dict(size=10),
            paper_bgcolor='rgba(0,0,0,0)'  # Change background color to transparent
        )

    # Update user-pie_select
    filtered_data = df_users[df_users['user_name'] == selected_user]
    fig_user_pie_select = px.pie(filtered_data, names='is_sensitive',
                                 title=f'Message Sensitivity Distribution for {selected_user}',
                                 template=theme).update_layout(
        plot_bgcolor='rgba(0,0,0,0)' ,font=dict(size=10),
         paper_bgcolor='rgba(0,0,0,0)'  # Change background color to transparent
    )

    # Update sensitive-bar-select
    filtered_data = df_pattern_count[df_pattern_count['user_name'] == selected_user]
    fig_type_pattern = px.bar(filtered_data,
                              x='sensitive_pattern',
                              y='count',
                              labels={'sensitive_pattern': 'Types ', 'count': 'count'},
                              barmode='group',
                              title='Sensitive Message Classification',
                              template=theme).update_layout(
        plot_bgcolor='rgba(0,0,0,0)' ,font=dict(size=10),
         paper_bgcolor='rgba(0,0,0,0)'  # Change background color to transparent
    )
   

   
    # Update time_sensitive
    filtered_data_time = df_analytics[(df_analytics['timestamp'] >= start_date) & (df_analytics['timestamp'] <= end_date) &
                                      (df_analytics['timestamp'] >= slider_value[0]) & (df_analytics['timestamp'] <= slider_value[1])]
    fig_time_sensitive = px.scatter(filtered_data_time, x='timestamp', y='is_sensitive', color='is_sensitive',
                                    labels={'is_sensitive': 'Message Label', 'timestamp': 'Timestamp'},
                                    hover_data=['timestamp', 'message_text'],
                                    template=theme).update_layout(
        plot_bgcolor='rgba(0,0,0,0)' ,font=dict(size=10),
         paper_bgcolor='rgba(0,0,0,0)'  # Change background color to transparent
    )


    # Update message_sensitive
    fig_message_sensitive = px.scatter(df_analytics, x='message_text', y='is_sensitive', template=theme).update_layout(
        plot_bgcolor='rgba(0,0,0,0)' ,font=dict(size=10),
         paper_bgcolor='rgba(0,0,0,0)'  # Change background color to transparent
    )

    

    return fig_stacked, fig_type, fig_user_pie, fig_whole_pattern,fig_files_patern, fig_user_pie_select, fig_type_pattern, fig_time_sensitive, fig_message_sensitive


@app.callback(
    Output('body', 'style'),
    Input('theme-button', 'n_clicks')
)
def update_background(n_clicks):
    if n_clicks % 2 == 0:
        return {'backgroundColor': '#191d2', 'color': 'white'}
    else:
        return {'backgroundColor': '#ffffff', 'color': 'black'}
    



    
    
@app.callback(
    [Output('innersmall0', 'style'),
     Output('innersmall1', 'style'),
     Output('innersmall2', 'style'),
     Output('innersmall3', 'style'),
     Output('innersmall4', 'style')],
    [Input('theme-button', 'n_clicks')]
)
def update_inner_background(n_clicks):
    if n_clicks % 2 == 0:
        return (
            {'backgroundColor': '#191d2', 'color': 'white'},
            {'backgroundColor': '#191d2', 'color': 'white'},
            {'backgroundColor': '#191d2', 'color': 'white'},
            {'backgroundColor': '#191d2', 'color': 'white'},
            {'backgroundColor': '#191d2', 'color': 'white'}
        )
    else:
        return (
            {'backgroundColor': '#ffffff', 'color': 'black'},
            {'backgroundColor': '#ffffff', 'color': 'black'},
            {'backgroundColor': '#ffffff', 'color': 'black'},
            {'backgroundColor': '#ffffff', 'color': 'black'},
            {'backgroundColor': '#ffffff', 'color': 'black'}
        )


    

@app.callback(
    Output('main-div', 'style'),
    Input('theme-button', 'n_clicks')
)
def update_background(n_clicks):
    if n_clicks % 2 == 0:
        return {'backgroundColor': '#191d2', 'color': 'white'}
    else:
        return {'backgroundColor': '#c8c8c8cf', 'color': 'black'}    
    

#Run the app
if __name__ == '__main__':
    app.run_server(debug=True)

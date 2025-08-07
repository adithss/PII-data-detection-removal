import dash
from dash import dcc, html
from dash.dependencies import Input, Output
import plotly.express as px
from fetch_data import fetch_data  # Assuming fetch_data.py is implemented for fetching data
import os

# Initialize the Dash app
external_stylesheets = ['https://stackpath.bootstrapcdn.com/bootstrap/4.5.2/css/bootstrap.min.css', '/static/dashboard.css']
app = dash.Dash(__name__, external_stylesheets=external_stylesheets)
 
# Fetch data from the database
query = "SELECT * FROM Logged_messages where user_id!='None' and message_text!='None' and message_text is not null and message_text!=''"

user_query= "SELECT * FROM Logged_messages FULL JOIN slackusers ON slackusers.slack_user_id = Logged_messages.user_id WHERE Logged_messages.user_id IS NOT NULL AND Logged_messages.user_id != '' AND Logged_messages.message_text IS NOT NULL AND Logged_messages.message_text != '';"
df_users=fetch_data(user_query)
print(df_users)

users = df_users['user_name'].unique().tolist()
users=list(users)
print(users)

df = fetch_data(query)
df_transformed = df_users.groupby(['user_name', 'is_sensitive']).size().reset_index(name='count')
df_type = df.groupby(['type', 'is_sensitive']).size().reset_index(name='datatype')
df_time_true = df[df['is_sensitive'] == True].groupby('timestamp').size().reset_index(name='time_count')
df_sensitive = df.groupby(['is_sensitive']).size().reset_index(name='sens_count')
df_analytics = df[df['message_text'].notnull()]


# Define the layout of the app
app.layout = html.Div(children=[
    html.H1('SLACK DASHBOARD', style={'textAlign': 'center', 'color': '#red', 'fontFamily':'Candara'}),
    
    html.Hr(style={'backgroundColor': '#CCCCCC'}),
    
    html.Div([
        dcc.Graph(
            id='stacked-graph',
            figure=px.bar(df_transformed, x='user_name', y='count', color='is_sensitive',
                          labels={'count': 'Message Label', 'is_sensitive': 'Sensitive'},
                          barmode='stack', 
                          title='Analysis of User Message Types',
                          template='plotly_dark'),  # Set plot template to dark mode
            style={'display': 'inline-block', 'width': '33%', 'padding': '20px'},
        ),
        dcc.Graph(
            id='type-graph',
            figure=px.bar(df_type, x='type', y='datatype', color='is_sensitive', 
                          labels={'datatype': 'Message Label', 'is_sensitive': 'Sensitive'},
                          barmode='stack',
                          title='Text Message Classification',
                          template='plotly_dark'),  # Set plot template to dark mode
            style={'display': 'inline-block', 'width': '33%', 'padding': '20px'},
        ),
        dcc.Graph(
            id='user-pie',
            figure=px.pie(df, names='is_sensitive', title='Distribution of Sensitive and insensitive messages in chat',
                          template='plotly_dark'),  # Set plot template to dark mode
            style={'display': 'inline-block', 'width': '33%', 'padding': '20px'}  # Default background color
        ),
    ], style={'display': 'flex', 'align-items': 'center', 'padding': '20px'}),
    
    html.Hr(style={'backgroundColor': '#CCCCCC'}),
    
    html.Div([
        html.H2('Messages by User', style={'textAlign': 'center', 'color': '#red'}),
        html.Div([
            dcc.Dropdown(
                id='user-dropdown',
                options=[{'label': user, 'value': user} for user in users],
                value=users[0],  # Default to the first user
                clearable=False,
                style={'width': '50%', 'margin': 'auto'}
            ),
        ], style={'textAlign': 'center', 'padding': '20px'}),
        
        dcc.Graph(
            id='user-pie_select',
            figure=px.pie(df_users, names='is_sensitive', template='plotly_dark'),
            style={'width': '100%', 'height': '400px', 'margin': 'auto', 'padding': '20px'}  # Default background color
        ),    
    ], style={'padding': '20px'}),
    
    html.Hr(style={'backgroundColor': '#CCCCCC'}),
    
    html.Div([
        html.H2('Message Labels over a Time Range', style={'textAlign': 'center', 'color': 'red'}),
        dcc.DatePickerRange(
            id='date-picker-range-time-sensitive',
            start_date=df_analytics['timestamp'].min(),
            end_date=df_analytics['timestamp'].max(),
            display_format='YYYY-MM-DD HH:mm',  # Format for displaying dates and times
            end_date_placeholder_text='Select end date',
            start_date_placeholder_text='Select start date',
            style={'margin': 'auto', 'justifycontent':'center'}
        ),
        dcc.RangeSlider(
            id='time-slider',
            min=df_analytics['timestamp'].min(),
            max=df_analytics['timestamp'].max(),
            value=[df_analytics['timestamp'].min(), df_analytics['timestamp'].max()],
            step=None  # Allows for continuous slider movement
        ),
        dcc.Graph(
            id='time_sensitive',
            figure=px.scatter(df_analytics, x='timestamp', y='is_sensitive', color='is_sensitive',
                              labels={'is_sensitive': 'Message Label', 'timestamp': 'Timestamp'},
                              hover_data=['timestamp', 'message_text'],
                              template='plotly_dark'),  # Set plot template to dark mode
            style={'padding': '20px'}  # Default background color
        ),
    ], style={'padding': '20px'}),
    
    html.Hr(style={'backgroundColor': '#CCCCCC'}),
    
    html.Div([ 
        html.H2('Sensitivity by message', style={'textAlign': 'center', 'color': 'red'}),  
        dcc.Graph(
            id='message_sensitive',
            figure=px.scatter(df_analytics, x='message_text', y='is_sensitive', template='plotly_dark'),
            style={'padding': '20px'}  # Default background color
        ),
    ], style={'padding': '20px'}),
    
    html.Hr(style={'backgroundColor': '#CCCCCC'}),
])

@app.callback(
    Output('user-pie_select', 'figure'),
    [Input('user-dropdown', 'value')]
)
def update_user_pie_chart(selected_user):
    filtered_data = df_users[df_users['user_name'] == selected_user]
    
    fig = px.pie(filtered_data, names='is_sensitive',
                 title=f'Distribution of Sensitive and Insensitive Messages for User {selected_user}',
                 template='plotly_dark')  # Set plot template to dark mode
    
    return fig

@app.callback(
    Output('time_sensitive', 'figure'),
    [Input('date-picker-range-time-sensitive', 'start_date'),
     Input('date-picker-range-time-sensitive', 'end_date'),
     Input('time-slider', 'value')]
)
def update_time_sensitive_graph(start_date, end_date, slider_value):
    filtered_data = df_analytics[(df_analytics['timestamp'] >= start_date) & (df_analytics['timestamp'] <= end_date) &
                                 (df_analytics['timestamp'] >= slider_value[0]) & (df_analytics['timestamp'] <= slider_value[1])]
    
    fig = px.scatter(filtered_data, x='timestamp', y='is_sensitive', color='is_sensitive',
                     labels={'is_sensitive': 'Message Label', 'timestamp': 'Timestamp'},
                     hover_data=['timestamp', 'message_text'],
                     template='plotly_dark')  # Set plot template to dark mode
    
    return fig

# Run the app
if __name__ == '__main__':
    app.run_server(debug=True)

import dash
import dash_html_components as html
from dash.dependencies import Input, Output, State

app = dash.Dash(__name__)

# Define a list of div IDs and class name
div_ids = ['div-1', 'div-2', 'div-3']
common_class_name = 'custom-div'

# Layout with divs and output div
app.layout = html.Div([
    html.Div('Div 1', id='div-1', n_clicks=0, className=common_class_name, style={'cursor': 'pointer'}),
    html.Div('Div 2', id='div-2', n_clicks=0, className=common_class_name, style={'cursor': 'pointer'}),
    html.Div('Div 3', id='div-3', n_clicks=0, className=common_class_name, style={'cursor': 'pointer'}),
    html.Div(id='output-div')
])

# Callback to update the style of clicked div
@app.callback(
    Output({'type': 'custom-div-style', 'index': Input('div-1', 'id')}, 'style'),
    [Input(div_id, 'n_clicks') for div_id in div_ids],
    prevent_initial_call=True
)
def update_div_style(*n_clicks):
    ctx = dash.callback_context
    if not ctx.triggered:
        return {'backgroundColor': 'white', 'color': 'black', 'border': '1px solid gray', 'padding': '10px', 'margin': '10px'}
    triggered_div_id = ctx.triggered[0]['prop_id'].split('.')[0]
    return {'backgroundColor': 'green'}



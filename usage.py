"""
Example usage of Dash Honeycomb components
"""

import dash
from dash import html, Input, Output, State
import dash_honeycomb as dhc

# Initialize the Dash app
app = dash.Dash(__name__)

# Define the layout
app.layout = dhc.Container([
    html.H1('Dash Honeycomb Components Demo', className='hc-heading-1'),

    # Tabs demo
    dhc.Tabs(
        id='demo-tabs',
        activeKey='buttons',
        items=[
            {
                'key': 'buttons',
                'label': 'Buttons & Forms',
                'children': dhc.Panel(
                    header='Button & Form Components',
                    children=[
                        html.H3('Buttons'),
                        dhc.Row([
                            dhc.Column([
                                dhc.Button('Primary', id='btn-primary', variant='primary', size='medium'),
                            ], span=2),
                            dhc.Column([
                                dhc.Button('Secondary', variant='secondary'),
                            ], span=2),
                            dhc.Column([
                                dhc.Button('Danger', variant='danger'),
                            ], span=2),
                            dhc.Column([
                                dhc.Button('Success', variant='success'),
                            ], span=2),
                        ]),

                        html.Hr(),
                        html.H3('Form Elements'),

                        dhc.Input(
                            id='input-example',
                            label='Username',
                            placeholder='Enter your username',
                            required=True,
                            fullWidth=True,
                            helperText='This is a required field'
                        ),

                        html.Br(),

                        dhc.Select(
                            id='select-example',
                            label='Select an option',
                            placeholder='Choose one',
                            options=[
                                {'label': 'Option 1', 'value': 'opt1'},
                                {'label': 'Option 2', 'value': 'opt2'},
                                {'label': 'Option 3', 'value': 'opt3'},
                            ],
                            fullWidth=True
                        ),

                        html.Br(),

                        dhc.Checkbox(
                            id='checkbox-example',
                            label='I agree to the terms and conditions',
                            checked=False
                        ),

                        html.Br(),

                        dhc.Radio(
                            id='radio-example',
                            options=[
                                {'label': 'Option A', 'value': 'a'},
                                {'label': 'Option B', 'value': 'b'},
                                {'label': 'Option C', 'value': 'c'},
                            ],
                            value='a'
                        ),
                    ]
                )
            },
            {
                'key': 'display',
                'label': 'Display Components',
                'children': dhc.Panel(
                    header='Display Components',
                    children=[
                        html.H3('Cards'),
                        dhc.Row([
                            dhc.Column([
                                dhc.Card(
                                    title='Card 1',
                                    subtitle='This is a card',
                                    children=[
                                        html.P('Card content goes here with some text.')
                                    ],
                                    hoverable=True
                                )
                            ], span=4),
                            dhc.Column([
                                dhc.Card(
                                    title='Card 2',
                                    subtitle='Another card',
                                    children=[
                                        html.P('More card content.')
                                    ],
                                    hoverable=True
                                )
                            ], span=4),
                            dhc.Column([
                                dhc.Card(
                                    title='Card 3',
                                    subtitle='Yet another card',
                                    children=[
                                        html.P('Even more content.')
                                    ],
                                    hoverable=True
                                )
                            ], span=4),
                        ]),

                        html.Hr(),
                        html.H3('Badges'),
                        dhc.Badge('Default', variant='default'),
                        ' ',
                        dhc.Badge('Primary', variant='primary'),
                        ' ',
                        dhc.Badge('Success', variant='success'),
                        ' ',
                        dhc.Badge('Warning', variant='warning'),
                        ' ',
                        dhc.Badge('Danger', variant='danger'),

                        html.Hr(),
                        html.H3('Alerts'),
                        dhc.Alert(
                            id='alert-info',
                            title='Information',
                            children='This is an informational alert.',
                            variant='info',
                            closable=True
                        ),
                        html.Br(),
                        dhc.Alert(
                            title='Success',
                            children='Operation completed successfully!',
                            variant='success'
                        ),
                        html.Br(),
                        dhc.Alert(
                            title='Warning',
                            children='Please be careful with this action.',
                            variant='warning'
                        ),
                        html.Br(),
                        dhc.Alert(
                            title='Error',
                            children='An error occurred. Please try again.',
                            variant='danger'
                        ),
                    ]
                )
            },
            {
                'key': 'layout',
                'label': 'Layout',
                'children': dhc.Panel(
                    header='Layout Components',
                    children=[
                        html.H3('Grid Layout'),
                        dhc.Grid(
                            children=[
                                dhc.Panel('Grid Item 1', padding='medium', bordered=True),
                                dhc.Panel('Grid Item 2', padding='medium', bordered=True),
                                dhc.Panel('Grid Item 3', padding='medium', bordered=True),
                                dhc.Panel('Grid Item 4', padding='medium', bordered=True),
                            ],
                            columns=2,
                            gap='1rem'
                        ),

                        html.Hr(),
                        html.H3('Row & Column Layout'),
                        dhc.Row([
                            dhc.Column([
                                dhc.Panel('Column 1 (6/12)', padding='medium', bordered=True)
                            ], span=6),
                            dhc.Column([
                                dhc.Panel('Column 2 (6/12)', padding='medium', bordered=True)
                            ], span=6),
                        ]),
                        html.Br(),
                        dhc.Row([
                            dhc.Column([
                                dhc.Panel('Column 1 (4/12)', padding='medium', bordered=True)
                            ], span=4),
                            dhc.Column([
                                dhc.Panel('Column 2 (4/12)', padding='medium', bordered=True)
                            ], span=4),
                            dhc.Column([
                                dhc.Panel('Column 3 (4/12)', padding='medium', bordered=True)
                            ], span=4),
                        ]),
                    ]
                )
            }
        ],
        type='line',
        size='medium'
    ),

    html.Hr(),

    # Modal demo
    html.Div([
        dhc.Button('Open Modal', id='open-modal-btn', variant='primary'),
        dhc.Modal(
            id='demo-modal',
            title='Example Modal',
            visible=False,
            children=[
                html.P('This is a modal dialog. You can put any content here.'),
                html.P('Click outside or use the close button to dismiss.')
            ],
            footer=[
                dhc.Button('Cancel', id='modal-cancel', variant='secondary'),
                dhc.Button('OK', id='modal-ok', variant='primary')
            ],
            size='medium',
            closable=True,
            centered=True
        )
    ]),

    # Output display
    html.Div(id='output-container', style={'marginTop': '20px'}),

], fluid=False, size='large')


# Callbacks
@app.callback(
    Output('output-container', 'children'),
    Input('btn-primary', 'n_clicks'),
    prevent_initial_call=True
)
def button_clicked(n_clicks):
    return dhc.Alert(
        children=f'Button clicked {n_clicks} times!',
        variant='success',
        closable=True
    )


@app.callback(
    Output('demo-modal', 'visible'),
    Input('open-modal-btn', 'n_clicks'),
    Input('modal-cancel', 'n_clicks'),
    Input('modal-ok', 'n_clicks'),
    State('demo-modal', 'visible'),
    prevent_initial_call=True
)
def toggle_modal(open_clicks, cancel_clicks, ok_clicks, current_visible):
    """Toggle modal visibility"""
    return not current_visible


if __name__ == '__main__':
    app.run_server(debug=True, port=8050)

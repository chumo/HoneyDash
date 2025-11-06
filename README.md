# Dash Honeycomb Components

A Dash component library for the [Flix Honeycomb design system](https://styleguide.hive.flix.tech/).

## Installation

```bash
pip install dash-honeycomb
```

For development:

```bash
# Clone the repository
git clone https://github.com/chumo/HoneyDash.git
cd HoneyDash

# Install Python dependencies
pip install -r requirements.txt

# Install npm dependencies
npm install

# Build the components
npm run build
```

## Usage

```python
import dash
from dash import html
import dash_honeycomb as dhc

app = dash.Dash(__name__)

app.layout = dhc.Container([
    dhc.Row([
        dhc.Column([
            dhc.Panel(
                header='Welcome to Honeycomb',
                children=[
                    html.P('This is a panel component from the Honeycomb design system.'),
                    dhc.Button('Click me!', id='my-button', variant='primary')
                ]
            )
        ], span=12)
    ])
])

if __name__ == '__main__':
    app.run_server(debug=True)
```

## Available Components

### Form Components
- **Button** - Customizable button with various styles and sizes
- **Input** - Text input field with validation support
- **Select** - Dropdown selector
- **Checkbox** - Checkbox input
- **Radio** - Radio button group

### Layout Components
- **Container** - Centered container with max-width
- **Row** - Flex row container
- **Column** - Responsive column for grid layouts
- **Grid** - CSS Grid layout system
- **Panel** - Container with header and footer

### Display Components
- **Card** - Flexible content container
- **Badge** - Status indicator or counter
- **Alert** - Display important messages
- **Modal** - Dialog overlay
- **Tabs** - Organize content into tabs
- **Tooltip** - Contextual information on hover

## Component Examples

### Button

```python
dhc.Button(
    'Click me!',
    id='my-button',
    variant='primary',  # primary, secondary, tertiary, danger, success, warning
    size='medium',      # small, medium, large
    fullWidth=False,
    loading=False,
    disabled=False
)
```

### Input

```python
dhc.Input(
    id='my-input',
    type='text',
    placeholder='Enter text...',
    label='Username',
    required=True,
    fullWidth=True,
    size='medium',
    error=False,
    helperText='Please enter your username'
)
```

### Card

```python
dhc.Card(
    id='my-card',
    title='Card Title',
    subtitle='Card subtitle',
    children=[
        html.P('Card content goes here')
    ],
    actions=dhc.Button('Action', variant='primary'),
    hoverable=True,
    bordered=True
)
```

### Grid Layout

```python
dhc.Grid(
    children=[
        dhc.Card('Item 1'),
        dhc.Card('Item 2'),
        dhc.Card('Item 3'),
        dhc.Card('Item 4')
    ],
    columns=2,
    gap='1rem'
)
```

### Panel

```python
dhc.Panel(
    header='Panel Header',
    footer=dhc.Button('Submit'),
    children=[
        html.P('Panel content')
    ],
    variant='default',  # default, primary, secondary, info, warning, danger
    padding='medium',   # none, small, medium, large
    bordered=True
)
```

### Modal

```python
dhc.Modal(
    id='my-modal',
    title='Modal Title',
    visible=False,
    children=[
        html.P('Modal content')
    ],
    footer=[
        dhc.Button('Cancel', variant='secondary'),
        dhc.Button('OK', variant='primary')
    ],
    size='medium',     # small, medium, large, fullscreen
    closable=True,
    centered=False
)
```

### Tabs

```python
dhc.Tabs(
    id='my-tabs',
    activeKey='tab1',
    items=[
        {
            'key': 'tab1',
            'label': 'Tab 1',
            'children': html.Div('Content 1')
        },
        {
            'key': 'tab2',
            'label': 'Tab 2',
            'children': html.Div('Content 2')
        }
    ],
    type='line',  # line, card, pill
    size='medium'
)
```

## Development

### Building Components

```bash
# Development build with watch
npm run build:watch

# Production build
npm run build
```

### Project Structure

```
HoneyDash/
├── dash_honeycomb/          # Python package
│   ├── __init__.py
│   ├── Button.py
│   ├── Input.py
│   └── ...
├── src/
│   └── lib/
│       ├── components/      # React components
│       │   ├── Button.react.js
│       │   ├── Input.react.js
│       │   └── ...
│       └── index.js
├── package.json
├── webpack.config.js
├── setup.py
└── README.md
```

## Styling

These components are designed to work with the Honeycomb CSS framework. Make sure to include the Honeycomb CSS in your Dash app:

```python
app = dash.Dash(
    __name__,
    external_stylesheets=[
        'https://path-to-honeycomb-css/honeycomb.css'
    ]
)
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

MIT

## About Honeycomb

Honeycomb is the design system used by Flix. It provides a consistent set of components and guidelines for building user interfaces across Flix products.

For more information, visit the [Honeycomb Design System](https://styleguide.hive.flix.tech/).

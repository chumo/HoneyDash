# AUTO GENERATED FILE - DO NOT EDIT

from dash.development.base_component import Component, _explicitize_args


class Button(Component):
    """A Button component.
Button component from Honeycomb design system.
A customizable button with various styles and sizes.

Keyword arguments:

- id (string; optional):
    The ID used to identify this component in Dash callbacks.

- children (a list of or a singular dash component, string or number; optional):
    The content of the button.

- n_clicks (number; default 0):
    An integer that represents the number of times that this button
    has been clicked.

- n_clicks_timestamp (number; default -1):
    An integer that represents the time (in ms since 1970) at which
    n_clicks changed.

- className (string; optional):
    Additional CSS class names.

- style (dict; optional):
    Inline styles.

- variant (a value equal to: 'primary', 'secondary', 'tertiary', 'danger', 'success', 'warning'; default 'primary'):
    Button variant.

- size (a value equal to: 'small', 'medium', 'large'; default 'medium'):
    Button size.

- disabled (boolean; default False):
    Whether the button is disabled.

- fullWidth (boolean; default False):
    Whether the button should take full width of its container.

- loading (boolean; default False):
    Whether the button is in loading state."""
    _children_props = []
    _base_nodes = ['children']
    _namespace = 'dash_honeycomb'
    _type = 'Button'
    @_explicitize_args
    def __init__(self, children=None, id=Component.UNDEFINED, n_clicks=Component.UNDEFINED, n_clicks_timestamp=Component.UNDEFINED, className=Component.UNDEFINED, style=Component.UNDEFINED, variant=Component.UNDEFINED, size=Component.UNDEFINED, disabled=Component.UNDEFINED, fullWidth=Component.UNDEFINED, loading=Component.UNDEFINED, **kwargs):
        self._prop_names = ['id', 'children', 'n_clicks', 'n_clicks_timestamp', 'className', 'style', 'variant', 'size', 'disabled', 'fullWidth', 'loading']
        self._valid_wildcard_attributes =            []
        self.available_properties = ['id', 'children', 'n_clicks', 'n_clicks_timestamp', 'className', 'style', 'variant', 'size', 'disabled', 'fullWidth', 'loading']
        self.available_wildcard_properties =            []
        _explicit_args = kwargs.pop('_explicit_args')
        _locals = locals()
        _locals.update(kwargs)  # For wildcard attrs and excess named props
        args = {k: _locals[k] for k in _explicit_args}

        super(Button, self).__init__(**args)

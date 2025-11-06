# AUTO GENERATED FILE - DO NOT EDIT

from dash.development.base_component import Component, _explicitize_args


class Card(Component):
    """A Card component.
Card component from Honeycomb design system.

Keyword arguments:

- id (string; optional)

- children (a list of or a singular dash component, string or number; optional)

- title (a list of or a singular dash component, string or number; optional)

- subtitle (a list of or a singular dash component, string or number; optional)

- image (string | a list of or a singular dash component, string or number; optional)

- actions (a list of or a singular dash component, string or number; optional)

- className (string; optional)

- style (dict; optional)

- hoverable (boolean; default False)

- bordered (boolean; default True)

- n_clicks (number; default 0)

- n_clicks_timestamp (number; default -1)"""
    _children_props = ['children', 'title', 'subtitle', 'image', 'actions']
    _base_nodes = ['children', 'title', 'subtitle', 'image', 'actions']
    _namespace = 'dash_honeycomb'
    _type = 'Card'
    @_explicitize_args
    def __init__(self, children=None, id=Component.UNDEFINED, title=Component.UNDEFINED, subtitle=Component.UNDEFINED, image=Component.UNDEFINED, actions=Component.UNDEFINED, className=Component.UNDEFINED, style=Component.UNDEFINED, hoverable=Component.UNDEFINED, bordered=Component.UNDEFINED, n_clicks=Component.UNDEFINED, n_clicks_timestamp=Component.UNDEFINED, **kwargs):
        self._prop_names = ['id', 'children', 'title', 'subtitle', 'image', 'actions', 'className', 'style', 'hoverable', 'bordered', 'n_clicks', 'n_clicks_timestamp']
        self._valid_wildcard_attributes =            []
        self.available_properties = ['id', 'children', 'title', 'subtitle', 'image', 'actions', 'className', 'style', 'hoverable', 'bordered', 'n_clicks', 'n_clicks_timestamp']
        self.available_wildcard_properties =            []
        _explicit_args = kwargs.pop('_explicit_args')
        _locals = locals()
        _locals.update(kwargs)  # For wildcard attrs and excess named props
        args = {k: _locals[k] for k in _explicit_args}

        super(Card, self).__init__(**args)

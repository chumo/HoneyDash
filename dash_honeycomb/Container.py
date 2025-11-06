# AUTO GENERATED FILE - DO NOT EDIT

from dash.development.base_component import Component, _explicitize_args


class Container(Component):
    """A Container component.
Container component from Honeycomb design system.

Keyword arguments:

- id (string; optional)

- children (a list of or a singular dash component, string or number; optional)

- className (string; optional)

- style (dict; optional)

- fluid (boolean; default False)

- size (a value equal to: 'small', 'medium', 'large', 'xlarge'; default 'large')"""
    _children_props = ['children']
    _base_nodes = ['children']
    _namespace = 'dash_honeycomb'
    _type = 'Container'
    @_explicitize_args
    def __init__(self, children=None, id=Component.UNDEFINED, className=Component.UNDEFINED, style=Component.UNDEFINED, fluid=Component.UNDEFINED, size=Component.UNDEFINED, **kwargs):
        self._prop_names = ['id', 'children', 'className', 'style', 'fluid', 'size']
        self._valid_wildcard_attributes =            []
        self.available_properties = ['id', 'children', 'className', 'style', 'fluid', 'size']
        self.available_wildcard_properties =            []
        _explicit_args = kwargs.pop('_explicit_args')
        _locals = locals()
        _locals.update(kwargs)  # For wildcard attrs and excess named props
        args = {k: _locals[k] for k in _explicit_args}

        super(Container, self).__init__(**args)

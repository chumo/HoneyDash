# AUTO GENERATED FILE - DO NOT EDIT

from dash.development.base_component import Component, _explicitize_args


class Badge(Component):
    """A Badge component.
Badge component from Honeycomb design system.

Keyword arguments:

- id (string; optional)

- children (a list of or a singular dash component, string or number; optional)

- className (string; optional)

- style (dict; optional)

- variant (a value equal to: 'default', 'primary', 'secondary', 'success', 'warning', 'danger', 'info'; default 'default')

- size (a value equal to: 'small', 'medium', 'large'; default 'medium')

- pill (boolean; default False)

- dot (boolean; default False)"""
    _children_props = ['children']
    _base_nodes = ['children']
    _namespace = 'dash_honeycomb'
    _type = 'Badge'
    @_explicitize_args
    def __init__(self, children=None, id=Component.UNDEFINED, className=Component.UNDEFINED, style=Component.UNDEFINED, variant=Component.UNDEFINED, size=Component.UNDEFINED, pill=Component.UNDEFINED, dot=Component.UNDEFINED, **kwargs):
        self._prop_names = ['id', 'children', 'className', 'style', 'variant', 'size', 'pill', 'dot']
        self._valid_wildcard_attributes =            []
        self.available_properties = ['id', 'children', 'className', 'style', 'variant', 'size', 'pill', 'dot']
        self.available_wildcard_properties =            []
        _explicit_args = kwargs.pop('_explicit_args')
        _locals = locals()
        _locals.update(kwargs)  # For wildcard attrs and excess named props
        args = {k: _locals[k] for k in _explicit_args}

        super(Badge, self).__init__(**args)

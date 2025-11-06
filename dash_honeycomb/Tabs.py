# AUTO GENERATED FILE - DO NOT EDIT

from dash.development.base_component import Component, _explicitize_args


class Tabs(Component):
    """A Tabs component.
Tabs component from Honeycomb design system.

Keyword arguments:

- id (string; optional)

- children (a list of or a singular dash component, string or number; optional)

- className (string; optional)

- style (dict; optional)

- activeKey (string; optional)

- items (list of dicts; default []):
    `items` is a list of dicts with keys:

    - key (string; required)

    - label (a list of or a singular dash component, string or number; required)

    - children (a list of or a singular dash component, string or number; optional)

    - disabled (boolean; optional)

    - icon (a list of or a singular dash component, string or number; optional)

- type (a value equal to: 'line', 'card', 'pill'; default 'line')

- size (a value equal to: 'small', 'medium', 'large'; default 'medium')"""
    _children_props = ['children', 'items[].label', 'items[].children', 'items[].icon']
    _base_nodes = ['children', 'items[].label', 'items[].children', 'items[].icon']
    _namespace = 'dash_honeycomb'
    _type = 'Tabs'
    @_explicitize_args
    def __init__(self, children=None, id=Component.UNDEFINED, className=Component.UNDEFINED, style=Component.UNDEFINED, activeKey=Component.UNDEFINED, items=Component.UNDEFINED, type=Component.UNDEFINED, size=Component.UNDEFINED, **kwargs):
        self._prop_names = ['id', 'children', 'className', 'style', 'activeKey', 'items', 'type', 'size']
        self._valid_wildcard_attributes =            []
        self.available_properties = ['id', 'children', 'className', 'style', 'activeKey', 'items', 'type', 'size']
        self.available_wildcard_properties =            []
        _explicit_args = kwargs.pop('_explicit_args')
        _locals = locals()
        _locals.update(kwargs)  # For wildcard attrs and excess named props
        args = {k: _locals[k] for k in _explicit_args}

        super(Tabs, self).__init__(**args)

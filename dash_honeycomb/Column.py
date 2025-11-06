# AUTO GENERATED FILE - DO NOT EDIT

from dash.development.base_component import Component, _explicitize_args


class Column(Component):
    """A Column component.
Column component from Honeycomb design system.

Keyword arguments:

- id (string; optional)

- children (a list of or a singular dash component, string or number; optional)

- className (string; optional)

- style (dict; optional)

- span (number; default 12)

- offset (number; optional)

- xs (number; optional)

- sm (number; optional)

- md (number; optional)

- lg (number; optional)

- xl (number; optional)"""
    _children_props = ['children']
    _base_nodes = ['children']
    _namespace = 'dash_honeycomb'
    _type = 'Column'
    @_explicitize_args
    def __init__(self, children=None, id=Component.UNDEFINED, className=Component.UNDEFINED, style=Component.UNDEFINED, span=Component.UNDEFINED, offset=Component.UNDEFINED, xs=Component.UNDEFINED, sm=Component.UNDEFINED, md=Component.UNDEFINED, lg=Component.UNDEFINED, xl=Component.UNDEFINED, **kwargs):
        self._prop_names = ['id', 'children', 'className', 'style', 'span', 'offset', 'xs', 'sm', 'md', 'lg', 'xl']
        self._valid_wildcard_attributes =            []
        self.available_properties = ['id', 'children', 'className', 'style', 'span', 'offset', 'xs', 'sm', 'md', 'lg', 'xl']
        self.available_wildcard_properties =            []
        _explicit_args = kwargs.pop('_explicit_args')
        _locals = locals()
        _locals.update(kwargs)  # For wildcard attrs and excess named props
        args = {k: _locals[k] for k in _explicit_args}

        super(Column, self).__init__(**args)

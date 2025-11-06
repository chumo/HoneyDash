# AUTO GENERATED FILE - DO NOT EDIT

from dash.development.base_component import Component, _explicitize_args


class Grid(Component):
    """A Grid component.
Grid component from Honeycomb design system.

Keyword arguments:

- id (string; optional)

- children (a list of or a singular dash component, string or number; optional)

- className (string; optional)

- style (dict; optional)

- columns (number; default 12)

- gap (string; default '1rem')

- rowGap (string; optional)

- columnGap (string; optional)

- align (a value equal to: 'start', 'center', 'end', 'stretch', 'baseline'; optional)

- justify (a value equal to: 'start', 'center', 'end', 'space-between', 'space-around', 'space-evenly'; optional)"""
    _children_props = ['children']
    _base_nodes = ['children']
    _namespace = 'dash_honeycomb'
    _type = 'Grid'
    @_explicitize_args
    def __init__(self, children=None, id=Component.UNDEFINED, className=Component.UNDEFINED, style=Component.UNDEFINED, columns=Component.UNDEFINED, gap=Component.UNDEFINED, rowGap=Component.UNDEFINED, columnGap=Component.UNDEFINED, align=Component.UNDEFINED, justify=Component.UNDEFINED, **kwargs):
        self._prop_names = ['id', 'children', 'className', 'style', 'columns', 'gap', 'rowGap', 'columnGap', 'align', 'justify']
        self._valid_wildcard_attributes =            []
        self.available_properties = ['id', 'children', 'className', 'style', 'columns', 'gap', 'rowGap', 'columnGap', 'align', 'justify']
        self.available_wildcard_properties =            []
        _explicit_args = kwargs.pop('_explicit_args')
        _locals = locals()
        _locals.update(kwargs)  # For wildcard attrs and excess named props
        args = {k: _locals[k] for k in _explicit_args}

        super(Grid, self).__init__(**args)

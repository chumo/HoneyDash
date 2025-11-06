# AUTO GENERATED FILE - DO NOT EDIT

from dash.development.base_component import Component, _explicitize_args


class Tooltip(Component):
    """A Tooltip component.
Tooltip component from Honeycomb design system.

Keyword arguments:

- id (string; optional)

- children (a list of or a singular dash component, string or number; optional)

- title (a list of or a singular dash component, string or number; optional)

- className (string; optional)

- style (dict; optional)

- placement (a value equal to: 'top', 'bottom', 'left', 'right'; default 'top')

- trigger (a value equal to: 'hover', 'click'; default 'hover')

- visible (boolean; optional)"""
    _children_props = ['children', 'title']
    _base_nodes = ['children', 'title']
    _namespace = 'dash_honeycomb'
    _type = 'Tooltip'
    @_explicitize_args
    def __init__(self, children=None, id=Component.UNDEFINED, title=Component.UNDEFINED, className=Component.UNDEFINED, style=Component.UNDEFINED, placement=Component.UNDEFINED, trigger=Component.UNDEFINED, visible=Component.UNDEFINED, **kwargs):
        self._prop_names = ['id', 'children', 'title', 'className', 'style', 'placement', 'trigger', 'visible']
        self._valid_wildcard_attributes =            []
        self.available_properties = ['id', 'children', 'title', 'className', 'style', 'placement', 'trigger', 'visible']
        self.available_wildcard_properties =            []
        _explicit_args = kwargs.pop('_explicit_args')
        _locals = locals()
        _locals.update(kwargs)  # For wildcard attrs and excess named props
        args = {k: _locals[k] for k in _explicit_args}

        super(Tooltip, self).__init__(**args)

# AUTO GENERATED FILE - DO NOT EDIT

from dash.development.base_component import Component, _explicitize_args


class Modal(Component):
    """A Modal component.
Modal component from Honeycomb design system.

Keyword arguments:

- id (string; optional)

- children (a list of or a singular dash component, string or number; optional)

- className (string; optional)

- style (dict; optional)

- visible (boolean; default False)

- title (a list of or a singular dash component, string or number; optional)

- footer (a list of or a singular dash component, string or number; optional)

- closable (boolean; default True)

- size (a value equal to: 'small', 'medium', 'large', 'fullscreen'; default 'medium')

- centered (boolean; default False)"""
    _children_props = ['children', 'title', 'footer']
    _base_nodes = ['children', 'title', 'footer']
    _namespace = 'dash_honeycomb'
    _type = 'Modal'
    @_explicitize_args
    def __init__(self, children=None, id=Component.UNDEFINED, className=Component.UNDEFINED, style=Component.UNDEFINED, visible=Component.UNDEFINED, title=Component.UNDEFINED, footer=Component.UNDEFINED, closable=Component.UNDEFINED, size=Component.UNDEFINED, centered=Component.UNDEFINED, **kwargs):
        self._prop_names = ['id', 'children', 'className', 'style', 'visible', 'title', 'footer', 'closable', 'size', 'centered']
        self._valid_wildcard_attributes =            []
        self.available_properties = ['id', 'children', 'className', 'style', 'visible', 'title', 'footer', 'closable', 'size', 'centered']
        self.available_wildcard_properties =            []
        _explicit_args = kwargs.pop('_explicit_args')
        _locals = locals()
        _locals.update(kwargs)  # For wildcard attrs and excess named props
        args = {k: _locals[k] for k in _explicit_args}

        super(Modal, self).__init__(**args)

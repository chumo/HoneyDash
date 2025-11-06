# AUTO GENERATED FILE - DO NOT EDIT

from dash.development.base_component import Component, _explicitize_args


class Alert(Component):
    """An Alert component.
Alert component from Honeycomb design system.

Keyword arguments:

- id (string; optional)

- children (a list of or a singular dash component, string or number; optional)

- className (string; optional)

- style (dict; optional)

- variant (a value equal to: 'info', 'success', 'warning', 'danger'; default 'info')

- title (a list of or a singular dash component, string or number; optional)

- closable (boolean; default False)

- visible (boolean; default True)

- icon (a list of or a singular dash component, string or number; optional)"""
    _children_props = ['children', 'title', 'icon']
    _base_nodes = ['children', 'title', 'icon']
    _namespace = 'dash_honeycomb'
    _type = 'Alert'
    @_explicitize_args
    def __init__(self, children=None, id=Component.UNDEFINED, className=Component.UNDEFINED, style=Component.UNDEFINED, variant=Component.UNDEFINED, title=Component.UNDEFINED, closable=Component.UNDEFINED, visible=Component.UNDEFINED, icon=Component.UNDEFINED, **kwargs):
        self._prop_names = ['id', 'children', 'className', 'style', 'variant', 'title', 'closable', 'visible', 'icon']
        self._valid_wildcard_attributes =            []
        self.available_properties = ['id', 'children', 'className', 'style', 'variant', 'title', 'closable', 'visible', 'icon']
        self.available_wildcard_properties =            []
        _explicit_args = kwargs.pop('_explicit_args')
        _locals = locals()
        _locals.update(kwargs)  # For wildcard attrs and excess named props
        args = {k: _locals[k] for k in _explicit_args}

        super(Alert, self).__init__(**args)

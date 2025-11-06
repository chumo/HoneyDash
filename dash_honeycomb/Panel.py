# AUTO GENERATED FILE - DO NOT EDIT

from dash.development.base_component import Component, _explicitize_args


class Panel(Component):
    """A Panel component.
Panel component from Honeycomb design system.

Keyword arguments:

- id (string; optional)

- children (a list of or a singular dash component, string or number; optional)

- header (a list of or a singular dash component, string or number; optional)

- footer (a list of or a singular dash component, string or number; optional)

- className (string; optional)

- style (dict; optional)

- variant (a value equal to: 'default', 'primary', 'secondary', 'info', 'warning', 'danger'; default 'default')

- padding (a value equal to: 'none', 'small', 'medium', 'large'; default 'medium')

- bordered (boolean; default False)"""
    _children_props = ['children', 'header', 'footer']
    _base_nodes = ['children', 'header', 'footer']
    _namespace = 'dash_honeycomb'
    _type = 'Panel'
    @_explicitize_args
    def __init__(self, children=None, id=Component.UNDEFINED, header=Component.UNDEFINED, footer=Component.UNDEFINED, className=Component.UNDEFINED, style=Component.UNDEFINED, variant=Component.UNDEFINED, padding=Component.UNDEFINED, bordered=Component.UNDEFINED, **kwargs):
        self._prop_names = ['id', 'children', 'header', 'footer', 'className', 'style', 'variant', 'padding', 'bordered']
        self._valid_wildcard_attributes =            []
        self.available_properties = ['id', 'children', 'header', 'footer', 'className', 'style', 'variant', 'padding', 'bordered']
        self.available_wildcard_properties =            []
        _explicit_args = kwargs.pop('_explicit_args')
        _locals = locals()
        _locals.update(kwargs)  # For wildcard attrs and excess named props
        args = {k: _locals[k] for k in _explicit_args}

        super(Panel, self).__init__(**args)

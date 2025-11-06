# AUTO GENERATED FILE - DO NOT EDIT

from dash.development.base_component import Component, _explicitize_args


class Checkbox(Component):
    """A Checkbox component.
Checkbox component from Honeycomb design system.

Keyword arguments:

- id (string; optional)

- checked (boolean; default False)

- label (string; optional)

- disabled (boolean; default False)

- className (string; optional)

- style (dict; optional)

- indeterminate (boolean; default False)

- value (string; optional)"""
    _children_props = []
    _base_nodes = []
    _namespace = 'dash_honeycomb'
    _type = 'Checkbox'
    @_explicitize_args
    def __init__(self, id=Component.UNDEFINED, checked=Component.UNDEFINED, label=Component.UNDEFINED, disabled=Component.UNDEFINED, className=Component.UNDEFINED, style=Component.UNDEFINED, indeterminate=Component.UNDEFINED, value=Component.UNDEFINED, **kwargs):
        self._prop_names = ['id', 'checked', 'label', 'disabled', 'className', 'style', 'indeterminate', 'value']
        self._valid_wildcard_attributes =            []
        self.available_properties = ['id', 'checked', 'label', 'disabled', 'className', 'style', 'indeterminate', 'value']
        self.available_wildcard_properties =            []
        _explicit_args = kwargs.pop('_explicit_args')
        _locals = locals()
        _locals.update(kwargs)  # For wildcard attrs and excess named props
        args = {k: _locals[k] for k in _explicit_args}

        super(Checkbox, self).__init__(**args)

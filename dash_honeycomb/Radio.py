# AUTO GENERATED FILE - DO NOT EDIT

from dash.development.base_component import Component, _explicitize_args


class Radio(Component):
    """A Radio component.
Radio component from Honeycomb design system.

Keyword arguments:

- id (string; optional)

- options (list of dicts; default []):
    `options` is a list of dicts with keys:

    - label (string; required)

    - value (string; required)

    - disabled (boolean; optional)

- value (string; optional)

- name (string; optional)

- disabled (boolean; default False)

- className (string; optional)

- style (dict; optional)

- inline (boolean; default False)"""
    _children_props = []
    _base_nodes = []
    _namespace = 'dash_honeycomb'
    _type = 'Radio'
    @_explicitize_args
    def __init__(self, id=Component.UNDEFINED, options=Component.UNDEFINED, value=Component.UNDEFINED, name=Component.UNDEFINED, disabled=Component.UNDEFINED, className=Component.UNDEFINED, style=Component.UNDEFINED, inline=Component.UNDEFINED, **kwargs):
        self._prop_names = ['id', 'options', 'value', 'name', 'disabled', 'className', 'style', 'inline']
        self._valid_wildcard_attributes =            []
        self.available_properties = ['id', 'options', 'value', 'name', 'disabled', 'className', 'style', 'inline']
        self.available_wildcard_properties =            []
        _explicit_args = kwargs.pop('_explicit_args')
        _locals = locals()
        _locals.update(kwargs)  # For wildcard attrs and excess named props
        args = {k: _locals[k] for k in _explicit_args}

        super(Radio, self).__init__(**args)

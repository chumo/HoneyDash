# AUTO GENERATED FILE - DO NOT EDIT

from dash.development.base_component import Component, _explicitize_args


class Select(Component):
    """A Select component.
Select component from Honeycomb design system.

Keyword arguments:

- id (string; optional)

- value (string | list of strings; default ''):
    The selected value(s).

- options (list of dicts; default []):
    Available options.

    `options` is a list of dicts with keys:

    - label (string; required)

    - value (string; required)

    - disabled (boolean; optional)

- placeholder (string; optional)

- disabled (boolean; default False)

- className (string; optional)

- style (dict; optional)

- size (a value equal to: 'small', 'medium', 'large'; default 'medium')

- error (boolean; default False)

- helperText (string; optional)

- label (string; optional)

- required (boolean; default False)

- fullWidth (boolean; default False)

- multiple (boolean; default False)"""
    _children_props = []
    _base_nodes = []
    _namespace = 'dash_honeycomb'
    _type = 'Select'
    @_explicitize_args
    def __init__(self, id=Component.UNDEFINED, value=Component.UNDEFINED, options=Component.UNDEFINED, placeholder=Component.UNDEFINED, disabled=Component.UNDEFINED, className=Component.UNDEFINED, style=Component.UNDEFINED, size=Component.UNDEFINED, error=Component.UNDEFINED, helperText=Component.UNDEFINED, label=Component.UNDEFINED, required=Component.UNDEFINED, fullWidth=Component.UNDEFINED, multiple=Component.UNDEFINED, **kwargs):
        self._prop_names = ['id', 'value', 'options', 'placeholder', 'disabled', 'className', 'style', 'size', 'error', 'helperText', 'label', 'required', 'fullWidth', 'multiple']
        self._valid_wildcard_attributes =            []
        self.available_properties = ['id', 'value', 'options', 'placeholder', 'disabled', 'className', 'style', 'size', 'error', 'helperText', 'label', 'required', 'fullWidth', 'multiple']
        self.available_wildcard_properties =            []
        _explicit_args = kwargs.pop('_explicit_args')
        _locals = locals()
        _locals.update(kwargs)  # For wildcard attrs and excess named props
        args = {k: _locals[k] for k in _explicit_args}

        super(Select, self).__init__(**args)

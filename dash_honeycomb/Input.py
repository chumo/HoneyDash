# AUTO GENERATED FILE - DO NOT EDIT

from dash.development.base_component import Component, _explicitize_args


class Input(Component):
    """An Input component.
Input component from Honeycomb design system.
A text input field with various configurations.

Keyword arguments:

- id (string; optional):
    The ID used to identify this component in Dash callbacks.

- value (string; default ''):
    The current value of the input.

- type (a value equal to: 'text', 'password', 'email', 'number', 'tel', 'url', 'search'; default 'text'):
    The type of input.

- placeholder (string; optional):
    Placeholder text.

- disabled (boolean; default False):
    Whether the input is disabled.

- className (string; optional):
    Additional CSS class names.

- style (dict; optional):
    Inline styles.

- size (a value equal to: 'small', 'medium', 'large'; default 'medium'):
    Input size.

- error (boolean; default False):
    Whether the input has an error.

- helperText (string; optional):
    Helper text displayed below the input.

- label (string; optional):
    Label for the input.

- required (boolean; default False):
    Whether the input is required.

- fullWidth (boolean; default False):
    Whether the input should take full width."""
    _children_props = []
    _base_nodes = []
    _namespace = 'dash_honeycomb'
    _type = 'Input'
    @_explicitize_args
    def __init__(self, id=Component.UNDEFINED, value=Component.UNDEFINED, type=Component.UNDEFINED, placeholder=Component.UNDEFINED, disabled=Component.UNDEFINED, className=Component.UNDEFINED, style=Component.UNDEFINED, size=Component.UNDEFINED, error=Component.UNDEFINED, helperText=Component.UNDEFINED, label=Component.UNDEFINED, required=Component.UNDEFINED, fullWidth=Component.UNDEFINED, **kwargs):
        self._prop_names = ['id', 'value', 'type', 'placeholder', 'disabled', 'className', 'style', 'size', 'error', 'helperText', 'label', 'required', 'fullWidth']
        self._valid_wildcard_attributes =            []
        self.available_properties = ['id', 'value', 'type', 'placeholder', 'disabled', 'className', 'style', 'size', 'error', 'helperText', 'label', 'required', 'fullWidth']
        self.available_wildcard_properties =            []
        _explicit_args = kwargs.pop('_explicit_args')
        _locals = locals()
        _locals.update(kwargs)  # For wildcard attrs and excess named props
        args = {k: _locals[k] for k in _explicit_args}

        super(Input, self).__init__(**args)

"""Dash Honeycomb Components

A Dash component library for the Flix Honeycomb design system.
"""

import os as _os
import sys as _sys
import json

from .Button import Button
from .Input import Input
from .Select import Select
from .Checkbox import Checkbox
from .Radio import Radio
from .Panel import Panel
from .Card import Card
from .Badge import Badge
from .Alert import Alert
from .Modal import Modal
from .Tabs import Tabs
from .Tooltip import Tooltip
from .Grid import Grid
from .Container import Container
from .Row import Row
from .Column import Column

__all__ = [
    'Button',
    'Input',
    'Select',
    'Checkbox',
    'Radio',
    'Panel',
    'Card',
    'Badge',
    'Alert',
    'Modal',
    'Tabs',
    'Tooltip',
    'Grid',
    'Container',
    'Row',
    'Column',
]

__version__ = '0.1.0'

_current_path = _os.path.dirname(_os.path.abspath(__file__))

_this_module = _sys.modules[__name__]

# This is the boilerplate code for loading the JavaScript bundle
_js_dist = [
    {
        'relative_package_path': 'dash_honeycomb.min.js',
        'namespace': 'dash_honeycomb'
    }
]

_css_dist = []

for _component_name in __all__:
    setattr(
        _this_module,
        _component_name,
        getattr(_this_module, _component_name)
    )

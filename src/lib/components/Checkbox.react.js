import React from 'react';
import PropTypes from 'prop-types';

/**
 * Checkbox component from Honeycomb design system.
 */
const Checkbox = (props) => {
    const {
        id,
        checked,
        label,
        disabled,
        className,
        style,
        indeterminate,
        value,
        setProps
    } = props;

    const handleChange = (e) => {
        if (setProps) {
            setProps({ checked: e.target.checked });
        }
    };

    const classNames = [
        'hc-checkbox',
        indeterminate && 'hc-checkbox--indeterminate',
        className
    ].filter(Boolean).join(' ');

    return (
        <label className="hc-checkbox-wrapper" style={style}>
            <input
                id={id}
                type="checkbox"
                checked={checked}
                disabled={disabled}
                className={classNames}
                onChange={handleChange}
                value={value}
            />
            {label && <span className="hc-checkbox-label">{label}</span>}
        </label>
    );
};

Checkbox.defaultProps = {
    checked: false,
    disabled: false,
    indeterminate: false,
};

Checkbox.propTypes = {
    id: PropTypes.string,
    checked: PropTypes.bool,
    label: PropTypes.string,
    disabled: PropTypes.bool,
    className: PropTypes.string,
    style: PropTypes.object,
    indeterminate: PropTypes.bool,
    value: PropTypes.string,
    setProps: PropTypes.func
};

export default Checkbox;

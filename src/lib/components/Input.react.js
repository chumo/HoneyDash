import React from 'react';
import PropTypes from 'prop-types';

/**
 * Input component from Honeycomb design system.
 * A text input field with various configurations.
 */
const Input = (props) => {
    const {
        id,
        value,
        type,
        placeholder,
        disabled,
        className,
        style,
        size,
        error,
        helperText,
        label,
        required,
        fullWidth,
        setProps
    } = props;

    const handleChange = (e) => {
        if (setProps) {
            setProps({ value: e.target.value });
        }
    };

    const handleBlur = (e) => {
        if (setProps) {
            setProps({ value: e.target.value });
        }
    };

    const classNames = [
        'hc-input',
        size && `hc-input--${size}`,
        error && 'hc-input--error',
        fullWidth && 'hc-input--full-width',
        className
    ].filter(Boolean).join(' ');

    return (
        <div className="hc-input-wrapper">
            {label && (
                <label htmlFor={id} className="hc-input-label">
                    {label}
                    {required && <span className="hc-input-required">*</span>}
                </label>
            )}
            <input
                id={id}
                type={type}
                value={value}
                placeholder={placeholder}
                disabled={disabled}
                className={classNames}
                style={style}
                onChange={handleChange}
                onBlur={handleBlur}
                required={required}
            />
            {helperText && (
                <span className={`hc-input-helper-text ${error ? 'hc-input-helper-text--error' : ''}`}>
                    {helperText}
                </span>
            )}
        </div>
    );
};

Input.defaultProps = {
    value: '',
    type: 'text',
    disabled: false,
    size: 'medium',
    error: false,
    required: false,
    fullWidth: false,
};

Input.propTypes = {
    id: PropTypes.string,
    value: PropTypes.string,
    type: PropTypes.oneOf(['text', 'password', 'email', 'number', 'tel', 'url', 'search']),
    placeholder: PropTypes.string,
    disabled: PropTypes.bool,
    className: PropTypes.string,
    style: PropTypes.object,
    size: PropTypes.oneOf(['small', 'medium', 'large']),
    error: PropTypes.bool,
    helperText: PropTypes.string,
    label: PropTypes.string,
    required: PropTypes.bool,
    fullWidth: PropTypes.bool,
    setProps: PropTypes.func
};

export default Input;

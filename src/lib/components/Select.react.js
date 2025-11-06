import React from 'react';
import PropTypes from 'prop-types';

/**
 * Select component from Honeycomb design system.
 * A dropdown selector with various options.
 */
const Select = (props) => {
    const {
        id,
        value,
        options,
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
        multiple,
        setProps
    } = props;

    const handleChange = (e) => {
        if (setProps) {
            if (multiple) {
                const values = Array.from(e.target.selectedOptions, option => option.value);
                setProps({ value: values });
            } else {
                setProps({ value: e.target.value });
            }
        }
    };

    const classNames = [
        'hc-select',
        size && `hc-select--${size}`,
        error && 'hc-select--error',
        fullWidth && 'hc-select--full-width',
        className
    ].filter(Boolean).join(' ');

    return (
        <div className="hc-select-wrapper">
            {label && (
                <label htmlFor={id} className="hc-select-label">
                    {label}
                    {required && <span className="hc-select-required">*</span>}
                </label>
            )}
            <select
                id={id}
                value={value}
                disabled={disabled}
                className={classNames}
                style={style}
                onChange={handleChange}
                required={required}
                multiple={multiple}
            >
                {placeholder && <option value="">{placeholder}</option>}
                {options && options.map((option) => (
                    <option key={option.value} value={option.value} disabled={option.disabled}>
                        {option.label}
                    </option>
                ))}
            </select>
            {helperText && (
                <span className={`hc-select-helper-text ${error ? 'hc-select-helper-text--error' : ''}`}>
                    {helperText}
                </span>
            )}
        </div>
    );
};

Select.defaultProps = {
    value: '',
    disabled: false,
    size: 'medium',
    error: false,
    required: false,
    fullWidth: false,
    multiple: false,
    options: [],
};

Select.propTypes = {
    id: PropTypes.string,
    value: PropTypes.oneOfType([PropTypes.string, PropTypes.arrayOf(PropTypes.string)]),
    options: PropTypes.arrayOf(PropTypes.shape({
        label: PropTypes.string.isRequired,
        value: PropTypes.string.isRequired,
        disabled: PropTypes.bool,
    })),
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
    multiple: PropTypes.bool,
    setProps: PropTypes.func
};

export default Select;

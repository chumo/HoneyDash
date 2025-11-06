import React from 'react';
import PropTypes from 'prop-types';

/**
 * Radio component from Honeycomb design system.
 */
const Radio = (props) => {
    const {
        id,
        options,
        value,
        name,
        disabled,
        className,
        style,
        inline,
        setProps
    } = props;

    const handleChange = (e) => {
        if (setProps) {
            setProps({ value: e.target.value });
        }
    };

    const wrapperClassNames = [
        'hc-radio-group',
        inline && 'hc-radio-group--inline',
        className
    ].filter(Boolean).join(' ');

    return (
        <div id={id} className={wrapperClassNames} style={style}>
            {options && options.map((option, index) => (
                <label key={option.value || index} className="hc-radio-wrapper">
                    <input
                        type="radio"
                        name={name || id}
                        value={option.value}
                        checked={value === option.value}
                        disabled={disabled || option.disabled}
                        className="hc-radio"
                        onChange={handleChange}
                    />
                    <span className="hc-radio-label">{option.label}</span>
                </label>
            ))}
        </div>
    );
};

Radio.defaultProps = {
    disabled: false,
    inline: false,
    options: [],
};

Radio.propTypes = {
    id: PropTypes.string,
    options: PropTypes.arrayOf(PropTypes.shape({
        label: PropTypes.string.isRequired,
        value: PropTypes.string.isRequired,
        disabled: PropTypes.bool,
    })),
    value: PropTypes.string,
    name: PropTypes.string,
    disabled: PropTypes.bool,
    className: PropTypes.string,
    style: PropTypes.object,
    inline: PropTypes.bool,
    setProps: PropTypes.func
};

export default Radio;

import React from 'react';
import PropTypes from 'prop-types';

/**
 * Button component from Honeycomb design system.
 * A customizable button with various styles and sizes.
 */
const Button = (props) => {
    const {
        id,
        children,
        n_clicks,
        n_clicks_timestamp,
        className,
        style,
        variant,
        size,
        disabled,
        fullWidth,
        loading,
        setProps
    } = props;

    const onClick = () => {
        if (!disabled && !loading && setProps) {
            setProps({
                n_clicks: n_clicks + 1,
                n_clicks_timestamp: Date.now()
            });
        }
    };

    const classNames = [
        'hc-button',
        variant && `hc-button--${variant}`,
        size && `hc-button--${size}`,
        fullWidth && 'hc-button--full-width',
        loading && 'hc-button--loading',
        className
    ].filter(Boolean).join(' ');

    return (
        <button
            id={id}
            className={classNames}
            style={style}
            onClick={onClick}
            disabled={disabled || loading}
            type="button"
        >
            {loading && <span className="hc-button__spinner">⟳</span>}
            {children}
        </button>
    );
};

Button.defaultProps = {
    n_clicks: 0,
    n_clicks_timestamp: -1,
    variant: 'primary',
    size: 'medium',
    disabled: false,
    fullWidth: false,
    loading: false,
};

Button.propTypes = {
    /**
     * The ID used to identify this component in Dash callbacks.
     */
    id: PropTypes.string,

    /**
     * The content of the button.
     */
    children: PropTypes.node,

    /**
     * An integer that represents the number of times that this button has been clicked.
     */
    n_clicks: PropTypes.number,

    /**
     * An integer that represents the time (in ms since 1970) at which n_clicks changed.
     */
    n_clicks_timestamp: PropTypes.number,

    /**
     * Additional CSS class names.
     */
    className: PropTypes.string,

    /**
     * Inline styles.
     */
    style: PropTypes.object,

    /**
     * Button variant: 'primary', 'secondary', 'tertiary', 'danger', 'success', 'warning'
     */
    variant: PropTypes.oneOf(['primary', 'secondary', 'tertiary', 'danger', 'success', 'warning']),

    /**
     * Button size: 'small', 'medium', 'large'
     */
    size: PropTypes.oneOf(['small', 'medium', 'large']),

    /**
     * Whether the button is disabled.
     */
    disabled: PropTypes.bool,

    /**
     * Whether the button should take full width of its container.
     */
    fullWidth: PropTypes.bool,

    /**
     * Whether the button is in loading state.
     */
    loading: PropTypes.bool,

    /**
     * Dash-assigned callback that should be called to report property changes
     * to Dash, to make them available for callbacks.
     */
    setProps: PropTypes.func
};

export default Button;

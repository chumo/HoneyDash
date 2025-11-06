import React from 'react';
import PropTypes from 'prop-types';

/**
 * Alert component from Honeycomb design system.
 * Display important messages and notifications.
 */
const Alert = (props) => {
    const {
        id,
        children,
        className,
        style,
        variant,
        title,
        closable,
        visible,
        icon,
        setProps
    } = props;

    const handleClose = () => {
        if (setProps) {
            setProps({ visible: false });
        }
    };

    if (!visible) {
        return null;
    }

    const classNames = [
        'hc-alert',
        variant && `hc-alert--${variant}`,
        className
    ].filter(Boolean).join(' ');

    return (
        <div id={id} className={classNames} style={style} role="alert">
            {icon && <span className="hc-alert__icon">{icon}</span>}
            <div className="hc-alert__content">
                {title && <div className="hc-alert__title">{title}</div>}
                <div className="hc-alert__message">{children}</div>
            </div>
            {closable && (
                <button
                    className="hc-alert__close"
                    onClick={handleClose}
                    aria-label="Close"
                    type="button"
                >
                    ×
                </button>
            )}
        </div>
    );
};

Alert.defaultProps = {
    variant: 'info',
    closable: false,
    visible: true,
};

Alert.propTypes = {
    id: PropTypes.string,
    children: PropTypes.node,
    className: PropTypes.string,
    style: PropTypes.object,
    variant: PropTypes.oneOf(['info', 'success', 'warning', 'danger']),
    title: PropTypes.node,
    closable: PropTypes.bool,
    visible: PropTypes.bool,
    icon: PropTypes.node,
    setProps: PropTypes.func
};

export default Alert;

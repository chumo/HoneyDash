import React from 'react';
import PropTypes from 'prop-types';

/**
 * Panel component from Honeycomb design system.
 * A container with optional header, footer, and padding.
 */
const Panel = (props) => {
    const {
        id,
        children,
        header,
        footer,
        className,
        style,
        variant,
        padding,
        bordered,
    } = props;

    const classNames = [
        'hc-panel',
        variant && `hc-panel--${variant}`,
        padding && `hc-panel--padding-${padding}`,
        bordered && 'hc-panel--bordered',
        className
    ].filter(Boolean).join(' ');

    return (
        <div id={id} className={classNames} style={style}>
            {header && <div className="hc-panel__header">{header}</div>}
            <div className="hc-panel__body">{children}</div>
            {footer && <div className="hc-panel__footer">{footer}</div>}
        </div>
    );
};

Panel.defaultProps = {
    variant: 'default',
    padding: 'medium',
    bordered: false,
};

Panel.propTypes = {
    id: PropTypes.string,
    children: PropTypes.node,
    header: PropTypes.node,
    footer: PropTypes.node,
    className: PropTypes.string,
    style: PropTypes.object,
    variant: PropTypes.oneOf(['default', 'primary', 'secondary', 'info', 'warning', 'danger']),
    padding: PropTypes.oneOf(['none', 'small', 'medium', 'large']),
    bordered: PropTypes.bool,
};

export default Panel;

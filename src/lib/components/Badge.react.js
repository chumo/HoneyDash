import React from 'react';
import PropTypes from 'prop-types';

/**
 * Badge component from Honeycomb design system.
 * A small status indicator or counter.
 */
const Badge = (props) => {
    const {
        id,
        children,
        className,
        style,
        variant,
        size,
        pill,
        dot,
    } = props;

    const classNames = [
        'hc-badge',
        variant && `hc-badge--${variant}`,
        size && `hc-badge--${size}`,
        pill && 'hc-badge--pill',
        dot && 'hc-badge--dot',
        className
    ].filter(Boolean).join(' ');

    return (
        <span id={id} className={classNames} style={style}>
            {!dot && children}
        </span>
    );
};

Badge.defaultProps = {
    variant: 'default',
    size: 'medium',
    pill: false,
    dot: false,
};

Badge.propTypes = {
    id: PropTypes.string,
    children: PropTypes.node,
    className: PropTypes.string,
    style: PropTypes.object,
    variant: PropTypes.oneOf(['default', 'primary', 'secondary', 'success', 'warning', 'danger', 'info']),
    size: PropTypes.oneOf(['small', 'medium', 'large']),
    pill: PropTypes.bool,
    dot: PropTypes.bool,
};

export default Badge;

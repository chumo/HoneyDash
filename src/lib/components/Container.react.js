import React from 'react';
import PropTypes from 'prop-types';

/**
 * Container component from Honeycomb design system.
 * A centered container with max-width.
 */
const Container = (props) => {
    const {
        id,
        children,
        className,
        style,
        fluid,
        size,
    } = props;

    const classNames = [
        'hc-container',
        fluid ? 'hc-container--fluid' : `hc-container--${size}`,
        className
    ].filter(Boolean).join(' ');

    return (
        <div id={id} className={classNames} style={style}>
            {children}
        </div>
    );
};

Container.defaultProps = {
    fluid: false,
    size: 'large',
};

Container.propTypes = {
    id: PropTypes.string,
    children: PropTypes.node,
    className: PropTypes.string,
    style: PropTypes.object,
    fluid: PropTypes.bool,
    size: PropTypes.oneOf(['small', 'medium', 'large', 'xlarge']),
};

export default Container;

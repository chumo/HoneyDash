import React, { useState } from 'react';
import PropTypes from 'prop-types';

/**
 * Tooltip component from Honeycomb design system.
 * Display contextual information on hover or focus.
 */
const Tooltip = (props) => {
    const {
        id,
        children,
        title,
        className,
        style,
        placement,
        trigger,
        visible: controlledVisible,
        setProps
    } = props;

    const [internalVisible, setInternalVisible] = useState(false);
    const isControlled = controlledVisible !== undefined;
    const visible = isControlled ? controlledVisible : internalVisible;

    const handleMouseEnter = () => {
        if (trigger === 'hover' && !isControlled) {
            setInternalVisible(true);
        }
        if (isControlled && setProps) {
            setProps({ visible: true });
        }
    };

    const handleMouseLeave = () => {
        if (trigger === 'hover' && !isControlled) {
            setInternalVisible(false);
        }
        if (isControlled && setProps) {
            setProps({ visible: false });
        }
    };

    const handleClick = () => {
        if (trigger === 'click') {
            if (isControlled && setProps) {
                setProps({ visible: !visible });
            } else {
                setInternalVisible(!internalVisible);
            }
        }
    };

    const classNames = [
        'hc-tooltip-wrapper',
        className
    ].filter(Boolean).join(' ');

    const tooltipClassNames = [
        'hc-tooltip',
        placement && `hc-tooltip--${placement}`,
        visible && 'hc-tooltip--visible'
    ].filter(Boolean).join(' ');

    return (
        <div
            id={id}
            className={classNames}
            style={style}
            onMouseEnter={handleMouseEnter}
            onMouseLeave={handleMouseLeave}
            onClick={handleClick}
        >
            {children}
            {title && (
                <div className={tooltipClassNames} role="tooltip">
                    <div className="hc-tooltip__content">{title}</div>
                    <div className="hc-tooltip__arrow" />
                </div>
            )}
        </div>
    );
};

Tooltip.defaultProps = {
    placement: 'top',
    trigger: 'hover',
};

Tooltip.propTypes = {
    id: PropTypes.string,
    children: PropTypes.node,
    title: PropTypes.node,
    className: PropTypes.string,
    style: PropTypes.object,
    placement: PropTypes.oneOf(['top', 'bottom', 'left', 'right']),
    trigger: PropTypes.oneOf(['hover', 'click']),
    visible: PropTypes.bool,
    setProps: PropTypes.func
};

export default Tooltip;

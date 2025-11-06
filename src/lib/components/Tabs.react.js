import React from 'react';
import PropTypes from 'prop-types';

/**
 * Tabs component from Honeycomb design system.
 * Organize content into different views.
 */
const Tabs = (props) => {
    const {
        id,
        children,
        className,
        style,
        activeKey,
        items,
        type,
        size,
        setProps
    } = props;

    const handleTabChange = (key) => {
        if (setProps) {
            setProps({ activeKey: key });
        }
    };

    const classNames = [
        'hc-tabs',
        type && `hc-tabs--${type}`,
        size && `hc-tabs--${size}`,
        className
    ].filter(Boolean).join(' ');

    return (
        <div id={id} className={classNames} style={style}>
            <div className="hc-tabs__nav" role="tablist">
                {items && items.map((item) => (
                    <button
                        key={item.key}
                        className={`hc-tabs__tab ${activeKey === item.key ? 'hc-tabs__tab--active' : ''}`}
                        onClick={() => handleTabChange(item.key)}
                        disabled={item.disabled}
                        role="tab"
                        aria-selected={activeKey === item.key}
                        type="button"
                    >
                        {item.icon && <span className="hc-tabs__icon">{item.icon}</span>}
                        {item.label}
                    </button>
                ))}
            </div>
            <div className="hc-tabs__content" role="tabpanel">
                {items && items.find(item => item.key === activeKey)?.children}
                {children}
            </div>
        </div>
    );
};

Tabs.defaultProps = {
    type: 'line',
    size: 'medium',
    items: [],
};

Tabs.propTypes = {
    id: PropTypes.string,
    children: PropTypes.node,
    className: PropTypes.string,
    style: PropTypes.object,
    activeKey: PropTypes.string,
    items: PropTypes.arrayOf(PropTypes.shape({
        key: PropTypes.string.isRequired,
        label: PropTypes.node.isRequired,
        children: PropTypes.node,
        disabled: PropTypes.bool,
        icon: PropTypes.node,
    })),
    type: PropTypes.oneOf(['line', 'card', 'pill']),
    size: PropTypes.oneOf(['small', 'medium', 'large']),
    setProps: PropTypes.func
};

export default Tabs;

import React from 'react';
import PropTypes from 'prop-types';

/**
 * Card component from Honeycomb design system.
 * A flexible content container.
 */
const Card = (props) => {
    const {
        id,
        children,
        title,
        subtitle,
        image,
        actions,
        className,
        style,
        hoverable,
        bordered,
        n_clicks,
        n_clicks_timestamp,
        setProps
    } = props;

    const handleClick = () => {
        if (setProps) {
            setProps({
                n_clicks: n_clicks + 1,
                n_clicks_timestamp: Date.now()
            });
        }
    };

    const classNames = [
        'hc-card',
        hoverable && 'hc-card--hoverable',
        bordered && 'hc-card--bordered',
        className
    ].filter(Boolean).join(' ');

    return (
        <div id={id} className={classNames} style={style} onClick={handleClick}>
            {image && (
                <div className="hc-card__image">
                    {typeof image === 'string' ? <img src={image} alt="" /> : image}
                </div>
            )}
            {(title || subtitle) && (
                <div className="hc-card__header">
                    {title && <h3 className="hc-card__title">{title}</h3>}
                    {subtitle && <p className="hc-card__subtitle">{subtitle}</p>}
                </div>
            )}
            <div className="hc-card__body">{children}</div>
            {actions && <div className="hc-card__actions">{actions}</div>}
        </div>
    );
};

Card.defaultProps = {
    n_clicks: 0,
    n_clicks_timestamp: -1,
    hoverable: false,
    bordered: true,
};

Card.propTypes = {
    id: PropTypes.string,
    children: PropTypes.node,
    title: PropTypes.node,
    subtitle: PropTypes.node,
    image: PropTypes.oneOfType([PropTypes.string, PropTypes.node]),
    actions: PropTypes.node,
    className: PropTypes.string,
    style: PropTypes.object,
    hoverable: PropTypes.bool,
    bordered: PropTypes.bool,
    n_clicks: PropTypes.number,
    n_clicks_timestamp: PropTypes.number,
    setProps: PropTypes.func
};

export default Card;

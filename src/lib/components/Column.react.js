import React from 'react';
import PropTypes from 'prop-types';

/**
 * Column component from Honeycomb design system.
 * A flexible column for grid layouts.
 */
const Column = (props) => {
    const {
        id,
        children,
        className,
        style,
        span,
        offset,
        xs,
        sm,
        md,
        lg,
        xl,
    } = props;

    const getColumnClass = () => {
        const classes = [];
        if (span) classes.push(`hc-col-${span}`);
        if (offset) classes.push(`hc-col-offset-${offset}`);
        if (xs) classes.push(`hc-col-xs-${xs}`);
        if (sm) classes.push(`hc-col-sm-${sm}`);
        if (md) classes.push(`hc-col-md-${md}`);
        if (lg) classes.push(`hc-col-lg-${lg}`);
        if (xl) classes.push(`hc-col-xl-${xl}`);
        return classes;
    };

    const classNames = [
        'hc-col',
        ...getColumnClass(),
        className
    ].filter(Boolean).join(' ');

    return (
        <div id={id} className={classNames} style={style}>
            {children}
        </div>
    );
};

Column.defaultProps = {
    span: 12,
};

Column.propTypes = {
    id: PropTypes.string,
    children: PropTypes.node,
    className: PropTypes.string,
    style: PropTypes.object,
    span: PropTypes.number,
    offset: PropTypes.number,
    xs: PropTypes.number,
    sm: PropTypes.number,
    md: PropTypes.number,
    lg: PropTypes.number,
    xl: PropTypes.number,
};

export default Column;

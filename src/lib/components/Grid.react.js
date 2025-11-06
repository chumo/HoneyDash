import React from 'react';
import PropTypes from 'prop-types';

/**
 * Grid component from Honeycomb design system.
 * A flexible grid layout system.
 */
const Grid = (props) => {
    const {
        id,
        children,
        className,
        style,
        columns,
        gap,
        rowGap,
        columnGap,
        align,
        justify,
    } = props;

    const gridStyle = {
        display: 'grid',
        gridTemplateColumns: columns ? `repeat(${columns}, 1fr)` : undefined,
        gap: gap,
        rowGap: rowGap,
        columnGap: columnGap,
        alignItems: align,
        justifyContent: justify,
        ...style
    };

    const classNames = [
        'hc-grid',
        className
    ].filter(Boolean).join(' ');

    return (
        <div id={id} className={classNames} style={gridStyle}>
            {children}
        </div>
    );
};

Grid.defaultProps = {
    columns: 12,
    gap: '1rem',
};

Grid.propTypes = {
    id: PropTypes.string,
    children: PropTypes.node,
    className: PropTypes.string,
    style: PropTypes.object,
    columns: PropTypes.number,
    gap: PropTypes.string,
    rowGap: PropTypes.string,
    columnGap: PropTypes.string,
    align: PropTypes.oneOf(['start', 'center', 'end', 'stretch', 'baseline']),
    justify: PropTypes.oneOf(['start', 'center', 'end', 'space-between', 'space-around', 'space-evenly']),
};

export default Grid;

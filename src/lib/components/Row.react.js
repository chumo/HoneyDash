import React from 'react';
import PropTypes from 'prop-types';

/**
 * Row component from Honeycomb design system.
 * A flex row container for layout.
 */
const Row = (props) => {
    const {
        id,
        children,
        className,
        style,
        gutter,
        align,
        justify,
        wrap,
    } = props;

    const rowStyle = {
        display: 'flex',
        flexWrap: wrap ? 'wrap' : 'nowrap',
        marginLeft: gutter ? `-${gutter / 2}px` : undefined,
        marginRight: gutter ? `-${gutter / 2}px` : undefined,
        alignItems: align,
        justifyContent: justify,
        ...style
    };

    const classNames = [
        'hc-row',
        className
    ].filter(Boolean).join(' ');

    return (
        <div id={id} className={classNames} style={rowStyle}>
            {children}
        </div>
    );
};

Row.defaultProps = {
    gutter: 16,
    wrap: true,
    align: 'stretch',
};

Row.propTypes = {
    id: PropTypes.string,
    children: PropTypes.node,
    className: PropTypes.string,
    style: PropTypes.object,
    gutter: PropTypes.number,
    align: PropTypes.oneOf(['start', 'center', 'end', 'stretch', 'baseline']),
    justify: PropTypes.oneOf(['start', 'center', 'end', 'space-between', 'space-around', 'space-evenly']),
    wrap: PropTypes.bool,
};

export default Row;

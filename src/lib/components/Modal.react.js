import React from 'react';
import PropTypes from 'prop-types';

/**
 * Modal component from Honeycomb design system.
 * A dialog overlay for important content.
 */
const Modal = (props) => {
    const {
        id,
        children,
        className,
        style,
        visible,
        title,
        footer,
        closable,
        size,
        centered,
        onCancel,
        setProps
    } = props;

    const handleClose = () => {
        if (setProps) {
            setProps({ visible: false });
        }
        if (onCancel) {
            onCancel();
        }
    };

    const handleBackdropClick = (e) => {
        if (e.target === e.currentTarget && closable) {
            handleClose();
        }
    };

    if (!visible) {
        return null;
    }

    const modalClassNames = [
        'hc-modal',
        size && `hc-modal--${size}`,
        centered && 'hc-modal--centered',
        className
    ].filter(Boolean).join(' ');

    return (
        <div className="hc-modal-overlay" onClick={handleBackdropClick}>
            <div id={id} className={modalClassNames} style={style}>
                {(title || closable) && (
                    <div className="hc-modal__header">
                        {title && <h3 className="hc-modal__title">{title}</h3>}
                        {closable && (
                            <button
                                className="hc-modal__close"
                                onClick={handleClose}
                                aria-label="Close"
                                type="button"
                            >
                                ×
                            </button>
                        )}
                    </div>
                )}
                <div className="hc-modal__body">{children}</div>
                {footer && <div className="hc-modal__footer">{footer}</div>}
            </div>
        </div>
    );
};

Modal.defaultProps = {
    visible: false,
    closable: true,
    size: 'medium',
    centered: false,
};

Modal.propTypes = {
    id: PropTypes.string,
    children: PropTypes.node,
    className: PropTypes.string,
    style: PropTypes.object,
    visible: PropTypes.bool,
    title: PropTypes.node,
    footer: PropTypes.node,
    closable: PropTypes.bool,
    size: PropTypes.oneOf(['small', 'medium', 'large', 'fullscreen']),
    centered: PropTypes.bool,
    onCancel: PropTypes.func,
    setProps: PropTypes.func
};

export default Modal;

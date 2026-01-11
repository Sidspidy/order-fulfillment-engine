from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models import Order
from app.enums import OrderStatus
from app.models import OrderStatusHistory

def _record_status(db: Session, order_id: int, status: OrderStatus):
    history = OrderStatusHistory(
        order_id=order_id,
        status=status
    )
    db.add(history)


def create_order(db: Session, total_amount: float) -> Order:
    order = Order(total_amount=total_amount)
    db.add(order)
    db.commit()
    db.refresh(order)

    _record_status(db, order.id, OrderStatus.CREATED)
    db.commit()
    return order

def _get_order(db: Session, order_id: int) -> Order:
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )
    return order


def _validate_state(order: Order, expected_status: OrderStatus):
    if order.status != expected_status:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid state. Expected {expected_status}, got {order.status}"
        )

def pay_order(db: Session, order_id: int) -> Order:
    order = _get_order(db, order_id)
    _validate_state(order, OrderStatus.CREATED)

    order.status = OrderStatus.PAID
    _record_status(db, order.id, OrderStatus.PAID)
    db.commit()
    db.refresh(order)
    return order

def pack_order(db: Session, order_id: int) -> Order:
    order = _get_order(db, order_id)
    _validate_state(order, OrderStatus.PAID)

    order.status = OrderStatus.PACKED
    _record_status(db, order.id, OrderStatus.PACKED)
    db.commit()
    db.refresh(order)
    return order

def ship_order(db: Session, order_id: int) -> Order:
    order = _get_order(db, order_id)
    _validate_state(order, OrderStatus.PACKED)

    order.status = OrderStatus.SHIPPED
    _record_status(db, order.id, OrderStatus.SHIPPED)
    db.commit()
    db.refresh(order)
    return order


def deliver_order(db: Session, order_id: int) -> Order:
    order = _get_order(db, order_id)
    _validate_state(order, OrderStatus.SHIPPED)

    order.status = OrderStatus.DELIVERED
    _record_status(db, order.id, OrderStatus.DELIVERED)
    db.commit()
    db.refresh(order)
    return order

def get_order_timeline(db: Session, order_id: int):
    order = _get_order(db, order_id)

    timeline = (
        db.query(OrderStatusHistory)
        .filter(OrderStatusHistory.order_id == order.id)
        .order_by(OrderStatusHistory.timestamp.asc())
        .all()
    )

    return {
        "order_id": order.id,
        "timeline": timeline
    }

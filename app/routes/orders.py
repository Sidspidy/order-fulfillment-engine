from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import (
    CreateOrderRequest,
    OrderResponse,
    OrderTimelineResponse
)
from app.services import order_service

router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)

@router.post("/", response_model=OrderResponse)
def create_order(
    payload: CreateOrderRequest,
    db: Session = Depends(get_db)
):
    return order_service.create_order(db, payload.total_amount)

@router.post("/{order_id}/pay", response_model=OrderResponse)
def pay_order(
    order_id: int,
    db: Session = Depends(get_db)
):
    return order_service.pay_order(db, order_id)

@router.post("/{order_id}/pack", response_model=OrderResponse)
def pack_order(
    order_id: int,
    db: Session = Depends(get_db)
):
    return order_service.pack_order(db, order_id)

@router.post("/{order_id}/ship", response_model=OrderResponse)
def ship_order(
    order_id: int,
    db: Session = Depends(get_db)
):
    return order_service.ship_order(db, order_id)

@router.post("/{order_id}/deliver", response_model=OrderResponse)
def deliver_order(
    order_id: int,
    db: Session = Depends(get_db)
):
    return order_service.deliver_order(db, order_id)

@router.get("/{order_id}/timeline", response_model=OrderTimelineResponse)
def get_timeline(
    order_id: int,
    db: Session = Depends(get_db)
):
    return order_service.get_order_timeline(db, order_id)

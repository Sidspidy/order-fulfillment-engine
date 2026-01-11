from pydantic import BaseModel
from typing import List
from datetime import datetime
from app.enums import OrderStatus


class CreateOrderRequest(BaseModel):
    total_amount: float

class OrderResponse(BaseModel):
    id: int
    total_amount: float
    status: OrderStatus
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True


class OrderStatusHistory(BaseModel):
    status: OrderStatus
    timestamp: datetime

    class Config:
        orm_mode = True



class OrderTimelineResponse(BaseModel):
    order_id: int
    timeline: list[OrderStatusHistory]


from sqlalchemy import Column, Integer, String, DateTime, Enum as SqlEnum, Float
from datetime import datetime

from .database import Base
from .enums import OrderStatus


class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    total_amount = Column(Float, nullable=False)

    status = Column(
        SqlEnum(OrderStatus),
        default=OrderStatus.CREATED,
        nullable=False
    )

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

class OrderStatusHistory(Base):
    __tablename__ = "order_status_history"

    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, nullable=False)
    status = Column(SqlEnum(OrderStatus), nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow)

from ORM.session import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, func
import datetime

class UsersORM(Base):
    __tablename__ = "users"
    id:Mapped[int] = mapped_column(primary_key=True)
    name:Mapped[str]
    born_year:Mapped[int]
    budget:Mapped[float] = mapped_column(server_default="0.0")

class ProductsORM(Base):
    __tablename__ = "products"
    id:Mapped[int] = mapped_column(primary_key=True)
    barcode:Mapped[str] = mapped_column(unique=True)
    user_id:Mapped[int] = ForeignKey("users.id")
    name:Mapped[str]
    price:Mapped[float]
    count:Mapped[int]
    description:Mapped[str] = mapped_column(nullable=True)


class TransactionsORM(Base):
    __tablename__ = "transactions"

    id:Mapped[int] = mapped_column(primary_key=True)
    buyer_id:Mapped[int] = ForeignKey("users.id")
    product_barcode:Mapped[str] = ForeignKey("products.barcode")
    price:Mapped[float]
    b_change:Mapped[float]
    count:Mapped[int]
    date:Mapped[datetime.datetime] = mapped_column(server_default=func.now())
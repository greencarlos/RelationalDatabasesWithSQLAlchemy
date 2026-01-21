from typing import List, Optional
from sqlalchemy import (
    create_engine,
    Integer,
    String,
    ForeignKey,
    Column
)
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    mapped_column,
    relationship,
    sessionmaker
)

engine = create_engine("sqlite:///shop.db", echo=True)
Session = sessionmaker(bind=engine)

class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(50))
    email: Mapped[Optional[str]] = mapped_column(String(200))

    orders: Mapped[List["Order"]] = relationship("Order", back_populates="user")

class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(50))
    price: Mapped[int] = mapped_column(Integer)

    order_items: Mapped[List["OrderItem"]] = relationship("OrderItem", back_populates="product")

class Order(Base):
    __tablename__ = "orders"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))

    user: Mapped["User"] = relationship("User", back_populates="orders")
    order_items: Mapped[List["OrderItem"]] = relationship("OrderItem", back_populates="order")

class OrderItem(Base):
    __tablename__ = "order_items"

    order_id: Mapped[int] = mapped_column(ForeignKey("orders.id"), primary_key=True)
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"), primary_key=True)
    quantity: Mapped[int] = mapped_column(Integer)

    order: Mapped["Order"] = relationship("Order", back_populates="order_items")
    product: Mapped["Product"] = relationship("Product", back_populates="order_items")

Base.metadata.create_all(engine)

session = Session()

virgil = User(name="Virgil", email="the@aneid.com")
shoes = Product(name="Jordans", price=60)
shirt = Product(name="Hoodie", price=120)

session.add_all([virgil, shoes, shirt])
session.commit()

order = Order(user=virgil)
item1 = OrderItem(order=order, product=shoes, quantity=2)
item2 = OrderItem(order=order, product=shirt, quantity=1)

session.add(order)
session.commit()


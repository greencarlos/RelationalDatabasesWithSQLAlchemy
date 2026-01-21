from typing import List, Optional
from sqlalchemy import create_engine, Integer, String, ForeignKey, Table, Column
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, sessionmaker

# 1. Create engine and session
engine = create_engine('sqlite:///shop.db', echo=True)
Session = sessionmaker(bind=engine)
session = Session()

# 2. Base class
class Base(DeclarativeBase):
    pass

# 3. Association table for many-to-many between users and products through orders
user_order = Table(
    "user_order",
    Base.metadata,
    Column("user_id", ForeignKey("users.id"), primary_key=True),
    Column("product_id", ForeignKey("products.id"), primary_key=True),
)

# 4. User model
class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(50))
    email: Mapped[Optional[str]] = mapped_column(String(200))

    products: Mapped[List["Product"]] = relationship(
        "Product",
        secondary=user_order,
        back_populates="users",
    )

# 5. Product model
class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(50))
    price: Mapped[int] = mapped_column(Integer)

    users: Mapped[List[User]] = relationship(
        "User",
        secondary=user_order,
        back_populates="products",
    )

# Create the tables
Base.metadata.create_all(engine)

# Add some data
virgil = User(name="Virgil", email="the@aneid.com")
dante = User(name="Dante", email="the@divinecomedy.com")

shoes = Product(name="Jordans", price=60)
shirt = Product(name="Hoodie", price=120)

virgil.products.append(shoes)
dante.products.append(shirt)

session.add_all([virgil, dante, shoes, shirt])
session.commit()


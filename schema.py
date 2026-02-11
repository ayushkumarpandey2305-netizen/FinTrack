from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey
from sqlalchemy.orm import relationship
from config import BaseModel

class Category(BaseModel):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True)
    name = Column(String(60), nullable=False, unique=True)

    expense_list = relationship("Expense", back_populates="category_ref")


class Expense(BaseModel):
    __tablename__ = "expenses"

    id = Column(Integer, primary_key=True)
    title = Column(String(100), nullable=False)
    amount = Column(Float, nullable=False)
    expense_date = Column(Date, nullable=False)
    category_id = Column(Integer, ForeignKey("categories.id"))

    category_ref = relationship("Category", back_populates="expense_list")


class Subscription(BaseModel):
    __tablename__ = "subscriptions"

    id = Column(Integer, primary_key=True)
    service = Column(String(100), nullable=False)
    cost = Column(Float, nullable=False)
    renewal = Column(Date, nullable=False)


class Budget(BaseModel):
    __tablename__ = "budgets"

    id = Column(Integer, primary_key=True)
    month = Column(String(7), nullable=False, unique=True)
    limit = Column(Float, nullable=False)

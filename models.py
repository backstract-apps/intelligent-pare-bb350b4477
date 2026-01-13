from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Categories(Base):
    __tablename__ = 'categories'
    category_id = Column(Integer, primary_key=True, autoincrement=True )
    category_name = Column(String, primary_key=False, autoincrement=True )


class Expenses(Base):
    __tablename__ = 'expenses'
    expense_id = Column(Integer, primary_key=True, autoincrement=True )
    group_id = Column(Integer, primary_key=False )
    user_id = Column(Integer, primary_key=False )
    category_id = Column(Integer, primary_key=False )
    amount = Column(String, primary_key=False, autoincrement=True )
    expense_date = Column(Date, primary_key=False, autoincrement=True )
    note = Column(String, primary_key=False, autoincrement=True )
    created_at = Column(DateTime, primary_key=False, autoincrement=True )


class UserGroups(Base):
    __tablename__ = 'user_groups'
    group_id = Column(Integer, primary_key=True, autoincrement=True )
    group_name = Column(String, primary_key=False, autoincrement=True )
    created_by = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False, autoincrement=True )


class Users(Base):
    __tablename__ = 'users'
    user_id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False, autoincrement=True )
    email = Column(String, primary_key=False, autoincrement=True )
    password = Column(String, primary_key=False, autoincrement=True )
    created_at = Column(DateTime, primary_key=False, autoincrement=True )


class GroupMembers(Base):
    __tablename__ = 'group_members'
    member_id = Column(Integer, primary_key=True, autoincrement=True )
    group_id = Column(Integer, primary_key=False )
    user_id = Column(Integer, primary_key=False )
    role = Column(String, primary_key=False, autoincrement=True )


class Notes(Base):
    __tablename__ = 'notes'
    note_id = Column(Integer, primary_key=True, autoincrement=True )
    group_id = Column(Integer, primary_key=False )
    user_id = Column(Integer, primary_key=False )
    note_text = Column(Text, primary_key=False, autoincrement=True )
    created_at = Column(DateTime, primary_key=False, autoincrement=True )


class Reminders(Base):
    __tablename__ = 'reminders'
    reminder_id = Column(Integer, primary_key=True, autoincrement=True )
    group_id = Column(Integer, primary_key=False )
    title = Column(String, primary_key=False, autoincrement=True )
    due_date = Column(Date, primary_key=False, autoincrement=True )
    amount = Column(String, primary_key=False, autoincrement=True )
    status = Column(String, primary_key=False, autoincrement=True )



from sqlalchemy import Column, Integer, String, DECIMAL, DateTime, ForeignKey
from sqlalchemy.orm import DeclarativeBase, relationship
from datetime import datetime


class Base(DeclarativeBase):
    pass


# Table-level semantic decorator
@semantic_table(
    description="Customer orders and purchases",
    synonyms=["sales", "transactions", "purchases"],
    common_filters=[
        "WHERE status = 'completed'",
        "WHERE order_date >= CURRENT_DATE - INTERVAL '30 days'"
    ],
    business_context="""
        Orders represent customer purchases in our e-commerce system.
        Only orders with status = 'completed' count toward revenue.
        Cancelled and refunded orders are kept for audit purposes but
        excluded from financial reporting.
    """
)
class Order(Base):
    __tablename__ = 'orders'

    # Primary Key
    order_id = Column(Integer, primary_key=True)
    order_id_description = "Unique identifier for each order"
    order_id_synonyms = ["order number", "transaction id", "order ID"]

    # Foreign Key
    customer_id = Column(Integer, ForeignKey('customers.customer_id'))
    customer_id_description = "Reference to the customer who placed this order"
    customer_id_synonyms = ["client id", "user id", "buyer id"]

    # Revenue Field - Most Important!
    total_amount = Column(DECIMAL(10, 2))
    total_amount_description = "Total order value in USD including tax"
    total_amount_synonyms = [
        "revenue",
        "sales",
        "order total",
        "order value",
        "amount",
        "price"
    ]
    total_amount_sample_values = ["29.99", "149.50", "5.99", "1250.00"]
    total_amount_business_rules = [
        "Only count toward revenue when status = 'completed'",
        "Includes product costs and sales tax",
        "Does NOT include shipping fees (stored separately)",
        "Currency is always USD",
        "NULL values indicate data corruption - exclude from analysis"
    ]

    # Status Field - Critical for Business Logic
    status = Column(String(20), default='pending')
    status_description = "Current state of the order in our fulfillment pipeline"
    status_synonyms = ["order status", "state", "order state"]
    status_sample_values = ["pending", "completed", "cancelled", "refunded"]
    status_business_rules = [
        "pending: Order placed, awaiting payment or processing",
        "completed: Order fulfilled and payment received",
        "cancelled: Customer cancelled before fulfillment",
        "refunded: Completed order that was later refunded"
    ]

    # Date Field
    order_date = Column(DateTime, default=datetime.utcnow)
    order_date_description = "Timestamp when the order was placed"
    order_date_synonyms = [
        "purchase date",
        "transaction date",
        "created date",
        "order timestamp"
    ]
    order_date_business_rules = [
        "All timestamps stored in UTC",
        "Use this field for time-based analysis and reporting",
        "Orders before 2020-01-01 are from legacy system migration"
    ]

    # Shipping Information
    shipping_address = Column(String(500))
    shipping_address_description = "Full delivery address for the order"
    shipping_address_business_rules = [
        "Format varies - not normalized",
        "May be NULL for digital products"
    ]

    shipping_country = Column(String(2))
    shipping_country_description = "Destination country code"
    shipping_country_synonyms = ["country", "destination country"]
    shipping_country_sample_values = ["US", "UK", "CA", "DE", "FR", "AU"]
    shipping_country_business_rules = [
        "ISO 3166-1 alpha-2 country codes",
        "Used for international shipping cost calculations"
    ]

    # Relationship
    customer = relationship("Customer", back_populates="orders")
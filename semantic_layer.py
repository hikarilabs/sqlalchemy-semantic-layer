from sqlalchemy_semantic_integration import SQLAlchemySemanticBridge

# Create the bridge
bridge = SQLAlchemySemanticBridge(Base)

# Sync semantic layer from your models
semantic_layer = bridge.sync_from_models()

# Add business glossary
semantic_layer.business_glossary.update({
    "revenue": "Total order amount from completed orders only",
    "active customer": "Customer with at least one completed order in last 90 days",
    "lifetime value": "Sum of all completed order amounts for a customer",
    "conversion rate": "Percentage of visitors who completed a purchase"
})

# Add example queries for few-shot learning
semantic_layer.common_queries.extend([
    {
        "question": "What is our total revenue?",
        "sql": "SELECT SUM(total_amount) FROM orders WHERE status = 'completed'"
    },
    {
        "question": "What was our revenue last month?",
        "sql": """
            SELECT SUM(total_amount) as monthly_revenue
            FROM orders
            WHERE status = 'completed'
              AND order_date >= DATE_TRUNC('month', CURRENT_DATE - INTERVAL '1 month')
              AND order_date < DATE_TRUNC('month', CURRENT_DATE)
        """
    },
    {
        "question": "Show me our top 10 customers by revenue",
        "sql": """
            SELECT 
                customer_id,
                SUM(total_amount) as lifetime_value
            FROM orders
            WHERE status = 'completed'
            GROUP BY customer_id
            ORDER BY lifetime_value DESC
            LIMIT 10
        """
    }
])
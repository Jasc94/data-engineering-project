keys_mapper = {
    'orders': ['order_id'],
    'order_items': ['order_id', 'order_item_id'],
    'order_reviews': ['review_id'],
    'customers': ['customer_id'],
    'order_payments': ['order_id', 'payment_sequential'],
    'products': ['product_id'],
    'sellers': ['seller_id'],
    'product_category_name_translation': ['product_category_name', 'product_category_name_english']
}

BRONZE_SCHEMA = 'de_pipeline.bronze'
SILVER_SCHEMA = 'de_pipeline.silver'
GOLD_SCHEMA = 'de_pipeline.gold'
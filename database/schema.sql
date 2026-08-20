CREATE TABLE IF NOT EXISTS supply_chain_records (
    id BIGSERIAL PRIMARY KEY,
    record_date DATE NOT NULL,
    sku_id VARCHAR(100),
    warehouse_id VARCHAR(100),
    region VARCHAR(100),
    units_sold NUMERIC,
    inventory_level NUMERIC,
    supplier_lead_time NUMERIC,
    reorder_point NUMERIC,
    order_quantity NUMERIC,
    promotions INTEGER,
    stockout_events INTEGER,
    supplier_id VARCHAR(100),
    unit_cost NUMERIC,
    unit_price NUMERIC,
    forecasted_demand NUMERIC,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_supply_chain_date ON supply_chain_records(record_date);
CREATE INDEX IF NOT EXISTS idx_supply_chain_sku ON supply_chain_records(sku_id);
CREATE INDEX IF NOT EXISTS idx_supply_chain_supplier ON supply_chain_records(supplier_id);

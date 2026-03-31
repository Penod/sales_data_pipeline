CREATE TABLE IF NOT EXISTS raw_sales (
    id          SERIAL PRIMARY KEY,
    order_id    TEXT,
    customer    TEXT,
    email       TEXT,
    product     TEXT,
    category    TEXT,
    quantity    TEXT,
    unit_price  TEXT,
    total       TEXT,
    order_date  TEXT,
    region      TEXT,
    status      TEXT,
    loaded_at   TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS clean_sales (
    id          SERIAL PRIMARY KEY,
    order_id    TEXT        NOT NULL,
    customer    TEXT,
    email       TEXT,
    product     TEXT,
    category    TEXT,
    quantity    INTEGER,
    unit_price  NUMERIC(10, 2),
    total       NUMERIC(10, 2),
    order_date  DATE,
    region      TEXT,
    status      TEXT,
    loaded_at   TIMESTAMP   DEFAULT NOW()
);

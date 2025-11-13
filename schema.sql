CREATE TABLE companies ( 
    id              BIGINT PRIMARY KEY AUTO_INCREMENT, 
    name            VARCHAR(255) NOT NULL UNIQUE, 
    created_at      TIMESTAMP NOT NULL DEFAULT NOW() 
);

CREATE TABLE products ( 
    id              BIGINT PRIMARY KEY AUTO_INCREMENT, 
    company_id      BIGINT NOT NULL,  
    name            VARCHAR(255) NOT NULL, 
    sku             VARCHAR(100) NOT NULL, 
    is_bundle       BOOLEAN NOT NULL DEFAULT FALSE, 
    price           DECIMAL(12, 2),       
    created_at      TIMESTAMP NOT NULL DEFAULT NOW(), 
 
    UNIQUE (company_id, sku), 
    FOREIGN KEY(company_id) REFERENCES companies(id) ON DELETE CASCADE 
); 

CREATE TABLE bundle_items ( 
    bundle_id       BIGINT NOT NULL, 
    product_id      BIGINT NOT NULL, 
    quantity        INTEGER NOT NULL, 
 
    PRIMARY KEY (bundle_id, product_id), 
 
    FOREIGN KEY(bundle_id) REFERENCES products(id) ON DELETE CASCADE, 
    FOREIGN KEY(product_id) REFERENCES products(id) ON DELETE CASCADE, 
); 

CREATE TABLE warehouses ( 
    id              BIGINT PRIMARY KEY AUTO_INCREMENT, 
    company_id      BIGINT NOT NULL, 
    name            VARCHAR(255) NOT NULL, 
    location        VARCHAR(255), 
    created_at      TIMESTAMP NOT NULL DEFAULT NOW(), 
 
    FOREIGN KEY(company_id) REFERENCES companies(id) ON DELETE CASCADE 
); 

CREATE TABLE suppliers ( 
    id              BIGINT PRIMARY KEY AUTO_INCREMENT, 
    name            VARCHAR(255) NOT NULL UNIQUE, 
    contact_email   VARCHAR(255), 
    contact_phone   VARCHAR(50) 
); 

CREATE TABLE supplier_products ( 
    supplier_id     BIGINT NOT NULL, 
    product_id      BIGINT NOT NULL, 
    lead_time_days  INTEGER, 
    cost_price      DECIMAL(12, 2), 
 
    PRIMARY KEY (supplier_id, product_id), 
 
    FOREIGN KEY(supplier_id) REFERENCES suppliers(id) ON DELETE CASCADE, 
    FOREIGN KEY(product_id) REFERENCES products(id) ON DELETE CASCADE 
); 


CREATE TABLE inventory ( 
    warehouse_id    BIGINT NOT NULL, 
    product_id      BIGINT NOT NULL, 
    quantity        INTEGER NOT NULL, 
 
    PRIMARY KEY (warehouse_id, product_id), 
 
    FOREIGN KEY(warehouse_id) REFERENCES warehouses(id) ON DELETE CASCADE, 
    FOREIGN KEY(product_id) REFERENCES products(id) ON DELETE CASCADE 
); 



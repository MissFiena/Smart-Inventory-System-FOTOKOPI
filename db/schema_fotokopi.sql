-- CI-SRC-03 | Database Schema & Seed Script | v1.1.0
-- History:
--   1.0.0 - Initial schema and seed data (v1.0.0-prod)
--   1.1.0 - CR-003: composite indexes for stock and print-job queries

CREATE TABLE items (
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  category TEXT,
  quantity INTEGER DEFAULT 0
);

CREATE TABLE print_jobs (
  id INTEGER PRIMARY KEY,
  item_id INTEGER REFERENCES items(id),
  pages INTEGER NOT NULL,
  job_type TEXT CHECK (job_type IN ('print', 'copy')),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- CR-003: Composite indexes for faster lookups
CREATE INDEX idx_items_category_quantity ON items (category, quantity);
CREATE INDEX idx_print_jobs_item_created ON print_jobs (item_id, created_at);

-- Seed data
INSERT INTO items (name, category, quantity) VALUES
  ('A4 Paper 80gsm', 'Paper', 500),
  ('A3 Paper 80gsm', 'Paper', 100),
  ('Black Toner', 'Toner', 5),
  ('Binding Comb 10mm', 'Binding', 50);

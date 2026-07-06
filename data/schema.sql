-- ===========================================================================
-- DataPulse AI — BigQuery Schema
-- ===========================================================================
-- APAC E-Commerce Analytics Dataset
--
-- Tables:
--   1. countries    — APAC country metadata (currency, timezone, locale)
--   2. customers    — Customer profiles across 6 APAC markets
--   3. products     — Product catalogue (electronics, fashion, home goods)
--   4. orders       — Transactional order data with line-item detail
--
-- Naming convention: snake_case, singular table names avoided for clarity.
-- All monetary values are stored in LOCAL currency (see countries.currency_code).
-- Timestamps are UTC; use countries.timezone for local display.
-- ===========================================================================

-- ── 1. Countries ─────────────────────────────────────────────────────────

CREATE TABLE IF NOT EXISTS `datapulse_ecommerce.countries` (
  country_code       STRING    NOT NULL  OPTIONS(description='ISO 3166-1 alpha-2 code'),
  country_name       STRING    NOT NULL  OPTIONS(description='Full English country name'),
  region             STRING    NOT NULL  OPTIONS(description='Sub-region: South Asia, East Asia, Southeast Asia, Oceania'),
  currency_code      STRING    NOT NULL  OPTIONS(description='ISO 4217 currency code'),
  currency_symbol    STRING    NOT NULL  OPTIONS(description='Display symbol: ₹, ¥, S$, A$, Rp, ₩'),
  timezone           STRING    NOT NULL  OPTIONS(description='Primary IANA timezone'),
  fiscal_year_start  STRING    NOT NULL  OPTIONS(description='Fiscal year start month, e.g. "April" for India'),
  locale             STRING    NOT NULL  OPTIONS(description='IETF BCP 47 locale tag'),
  vat_rate           FLOAT64   NOT NULL  OPTIONS(description='Standard VAT / GST rate as decimal, e.g. 0.18')
);

-- ── 2. Customers ─────────────────────────────────────────────────────────

CREATE TABLE IF NOT EXISTS `datapulse_ecommerce.customers` (
  customer_id        STRING    NOT NULL  OPTIONS(description='Unique customer identifier (UUID)'),
  full_name          STRING    NOT NULL  OPTIONS(description='Customer full name'),
  email              STRING    NOT NULL  OPTIONS(description='Contact email'),
  country_code       STRING    NOT NULL  OPTIONS(description='FK → countries.country_code'),
  city               STRING    NOT NULL  OPTIONS(description='City of residence'),
  signup_date        DATE      NOT NULL  OPTIONS(description='Account creation date'),
  customer_segment   STRING    NOT NULL  OPTIONS(description='Segment: new, returning, vip'),
  lifetime_orders    INT64     NOT NULL  OPTIONS(description='Cumulative order count'),
  lifetime_spend     FLOAT64   NOT NULL  OPTIONS(description='Cumulative spend in local currency'),
  preferred_payment  STRING    NOT NULL  OPTIONS(description='Preferred payment method: card, upi, cod, bank_transfer, e_wallet')
);

-- ── 3. Products ──────────────────────────────────────────────────────────

CREATE TABLE IF NOT EXISTS `datapulse_ecommerce.products` (
  product_id         STRING    NOT NULL  OPTIONS(description='Unique product SKU'),
  product_name       STRING    NOT NULL  OPTIONS(description='Product display name'),
  category           STRING    NOT NULL  OPTIONS(description='Top-level category: electronics, fashion, home_goods, beauty, sports'),
  subcategory        STRING    NOT NULL  OPTIONS(description='Sub-category within the top-level category'),
  brand              STRING    NOT NULL  OPTIONS(description='Brand or manufacturer name'),
  unit_price         FLOAT64   NOT NULL  OPTIONS(description='List price in reference currency (USD) for cross-country comparison'),
  cost_price         FLOAT64   NOT NULL  OPTIONS(description='COGS in reference currency (USD)'),
  weight_kg          FLOAT64   NOT NULL  OPTIONS(description='Shipping weight in kilograms'),
  is_active          BOOL      NOT NULL  OPTIONS(description='Whether the product is currently listed'),
  created_at         TIMESTAMP NOT NULL  OPTIONS(description='When the product was first listed')
);

-- ── 4. Orders ────────────────────────────────────────────────────────────

CREATE TABLE IF NOT EXISTS `datapulse_ecommerce.orders` (
  order_id           STRING    NOT NULL  OPTIONS(description='Unique order identifier (UUID)'),
  customer_id        STRING    NOT NULL  OPTIONS(description='FK → customers.customer_id'),
  product_id         STRING    NOT NULL  OPTIONS(description='FK → products.product_id'),
  country_code       STRING    NOT NULL  OPTIONS(description='FK → countries.country_code — market where the order was placed'),
  order_date         DATE      NOT NULL  OPTIONS(description='Date the order was placed'),
  order_timestamp    TIMESTAMP NOT NULL  OPTIONS(description='Exact UTC timestamp of the order'),
  quantity           INT64     NOT NULL  OPTIONS(description='Number of units ordered'),
  unit_price_local   FLOAT64   NOT NULL  OPTIONS(description='Unit price in local currency at time of sale'),
  order_total        FLOAT64   NOT NULL  OPTIONS(description='Total order value in local currency (qty × unit_price_local)'),
  discount_pct       FLOAT64   NOT NULL  OPTIONS(description='Discount percentage applied (0.0 – 1.0)'),
  shipping_fee       FLOAT64   NOT NULL  OPTIONS(description='Shipping fee in local currency'),
  payment_method     STRING    NOT NULL  OPTIONS(description='Payment method used: card, upi, cod, bank_transfer, e_wallet'),
  order_status       STRING    NOT NULL  OPTIONS(description='Status: completed, processing, shipped, cancelled, returned'),
  delivery_days      INT64              OPTIONS(description='Days between order and delivery (NULL if not yet delivered)')
);

-- ===========================================================================
-- Relationships (logical — BigQuery does not enforce FK constraints)
-- ===========================================================================
-- orders.customer_id   → customers.customer_id
-- orders.product_id    → products.product_id
-- orders.country_code  → countries.country_code
-- customers.country_code → countries.country_code
-- ===========================================================================

# Tantecie POS - Project Brain
Last updated: 2026-12-12, Gweru / Murehwa

## What it is
POS for Tantecie shop in Murehwa.
Main file: tantecie-pos/index.html
Hosted: GitHub Pages (free)
Cloud: Supabase
Owner: Can see sales live from home

## Supabase Details
Project URL: https://zsjquvenqapkagmglgdr.supabase.co
Dashboard link: https://supabase.com/dashboard/project/zsjquvenqapkagmglgdr/editor
Table: sales
Columns: id, items (JSONB), total, payment, cashier, created_at
Keys: SUPABASE_URL + SUPABASE_KEY (anon publishable) in index.html
RLS: Currently open for anon insert/select - DEV MODE, change before public launch

## DONE - Working 100%
1. POS basic sales, cart, receipt, stock (STK, SALES, M arrays)
2. Cloud sync function added:
   const SUPABASE_URL = "https://zsjquvenqapkagmglgdr.supabase.co"
   async function syncSaleToCloud(sale) { fetch SUPABASE_URL + "/rest/v1/sales" }
3. Call site fixed: Line 150
   SALES.push(sale); syncSaleToCloud(sale);
4. TESTED LIVE: Real sale in shop appears in Supabase Table Editor > sales within seconds
5. Backup made: tantecie-pos-CLOUD-BACKUP

## NEXT - In Order
1. Offline Queue - MOST IMPORTANT. If internet fails at sale moment, queue sale and retry every 30s until success. Zero loss.
2. Owner Dashboard - Pretty page, no Supabase login. Shows Today Total, Sales Count, Top 5 Items, Live List.
3. Void Sync - When sale voided locally, update/delete in cloud so owner total stays correct.
4. Daily Close Auto-Report - Save daily summary row.
5. Low Stock Alerts - Alert when stock < 5.
6. WhatsApp Daily Summary - Nightly message to owner.
7. Multi-Shop - Add shop field for 2nd shop.

## Business Plan - Next Products
- Sell POS template to other shops: $50-$150 setup + $10/month
- Next products to build: Salon Booking, School Fees Tracker, Church App, Restaurant Menu App, Rent Tracker

## How to Run
Open tantecie-pos/index.html in browser. Make test sale, check Supabase.

## How to Continue With Any AI
If you are Meta AI or Claude, read this file first. Do NOT ask user to re-explain. Continue from NEXT list. After each session, update this file.

## UPDATE (Offline Queue)
- DONE: Offline Queue added in index.html. Sales go into localStorage queue (tt_sale_queue), retried every 30s and when internet returns. Orange badge shows "N sale(s) waiting to sync". Rejected sales go to tt_sale_failed.
- Backup before patch: index.html.before-queue
- NEXT: test with airplane mode, then Void Sync (needs a sale id column in Supabase).

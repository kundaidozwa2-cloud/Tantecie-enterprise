# TAN TECIE ENTERPRISE - POS System
Live: https://kundaidozwa2-cloud.github.io/Tantecie-enterprise/index.html?v=123
Repo: https://github.com/kundaidozwa2-cloud/Tantecie-enterprise
Stack: HTML + JS + IndexedDB (local) + Supabase (cloud) + 【entity-GitHub¦canonical_name=GitHub】 Pages (hosting)
Status: LIVE - Cleaned 14 Dec 2026 - Ready for real shop handover

## What It Does
- Sales (Cash / EcoCash / Bank) with cart, change calc
- Stock: Add product, Opening stock, Low-stock warning, Edit stock, Stock-in
- Expenses, Breakages, Transfers
- Reports: End Day, Weekly, Monthly - with 【entity-WhatsApp¦canonical_name=WhatsApp】 share
- Void sale (PATCH to cloud, not delete)
- Backup: Downloads file + auto cloud sync
- Roles: Owner (PIN full) / Worker (PIN limited)
- Offline-first: Works without internet, syncs when back online
- PWA: Chrome > Install and create shortcut > Home screen icon

## Files
- index.html = MAIN APP - use this only
- fresh.html = older copy - do not use for shop, keep for reference

## Supabase Tables (Project: tantecie)
- products (id, name, price, cost, stock, low_stock, category)
- sales (id, total, payment_method, date, voided)
- sale_items (sale_id, product_id, qty, price)
- expenses, breakages, purchases, transfers, customers
- All counts = 0 on 14 Dec 2026 after clean wipe

## How To Wipe / Fresh Start (DO NOT SKIP)
1. Supabase > SQL Editor:
TRUNCATE TABLE sales, sale_items, expenses, breakages, purchases, transfers, customers, products RESTART IDENTITY CASCADE;
2. Verify:
SELECT 'sales', COUNT(*) FROM sales UNION ALL SELECT 'products', COUNT(*) FROM products UNION ALL SELECT 'sale_items', COUNT(*) FROM sale_items UNION ALL SELECT 'transfers', COUNT(*) FROM transfers UNION ALL SELECT 'expenses', COUNT(*) FROM expenses UNION ALL SELECT 'breakages', COUNT(*) FROM breakages;
- Must all be 0
3. Phone: Chrome > Lock icon > Cookies and site data > Delete OR Settings > Privacy > Delete browsing data > Cookies + Cached, All time
4. Reopen v=123 - should show No products yet

## Owner Phone Setup (Real Shop)
1. Normal Chrome, NOT Incognito (Incognito deletes data)
2. Open .../index.html?v=123
3. Chrome > 3 dots > Install and create shortcut > Install
4. Open from home screen icon
5. Login PIN, then Stock > + New Product to enter real stock

## Fixes Done 14 Dec 2026
- Fixed Phase 2 note: End Day popup said "Cloud upload will be automatic once Phase 2 is set up" - WRONG. Cloud is already ON. Changed to "Backup saved to Downloads and sales are synced to cloud."
- Fixed More tab: "Cloud sync: not set up yet (Phase 2)" -> "Cloud sync: on - sales sync automatically"
- Version bumped to v=123
- Supabase wiped clean, all tables 0

## Daily Flow For Owner
1. Open app, Sell
2. End Day: More > End Day > Check totals > Share to 【entity-WhatsApp¦canonical_name=WhatsApp】 (Owner)
3. Backup auto-saves to Downloads + cloud

## Future Improvements / TODO
- [ ] Multi-branch / multi-shop
- [ ] Barcode scan for Stock-in / Sales
- [ ] Receipt printer (Bluetooth thermal)
- [ ] Customer credit / debt tracker
- [ ] Staff attendance + salary
- [ ] Dashboard charts (sales by day / product)
- [ ] Low-stock 【entity-WhatsApp¦canonical_name=WhatsApp】 alert to Owner
- [ ] Export to Excel / PDF for accountant
- [ ] Change PIN from inside app
- [ ] Backup restore from file

## Deploy - How To Push Change
cd ~/Tantecie-enterprise
# edit index.html
python3 -c "import re,pathlib; t=pathlib.Path('index.html').read_text(); scripts=re.findall(r'<script>(.*?)</script>',t,re.S); open('app_check.js','w').write('\n'.join(scripts))"
node --check app_check.js && echo "JS CLEAN"
rm app_check.js
git add index.html
git commit -m "describe change"
git push
# Then test in Incognito with ?v=NEWNUMBER

## Rules
- Never use Incognito for real shop
- Never open old phone with test data after wipe - it re-uploads
- Always bump ?v= number after push, else Chrome shows old cached app
- Always node --check before push

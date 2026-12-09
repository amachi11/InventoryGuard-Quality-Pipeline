# InventoryGuard
Synthetic warehouse inventory training project.
Policy: reservations may consume all available stock, but must be positive and cannot exceed available stock. Reorder when stock is at or below the threshold.
Run tests: python -m unittest -v
Generate report: python report.py
Activate CI by moving ci.yml to .github/workflows/ci.yml.

**Impact**
Users cannot download an existing order from the Orders page. Export fails with `EXPORT_502`. The defect is fixed when the selected order downloads successfully.

**Preconditions**
- An order exists on the Orders page.

**User Actions**
1. Select **Export** for the order.

**Actual Results:**
The browser shows `EXPORT_502`. The order does not download.

**Expected Results:**
The selected order downloads.

---
<details>
<summary>Technical notes</summary>

**Technical notes**
- Affected release: Unknown
- Frequency: Unknown
</details>
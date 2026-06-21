# MailForge Pro

A **full-featured desktop email-campaign platform** built in Python with a modern CustomTkinter GUI. It manages contacts, builds templates, rotates multiple SMTP accounts, and ships a suite of **deliverability tooling** — all backed by a local SQLite database.

> 🎥 **Demo:** _add your Loom link here_ · 🖼️ Screenshots in [`docs/screenshots/`](./docs/screenshots/)
>
> 🔒 This is a **showcase repo**. Full source available on request.

---

## The problem

Running email campaigns usually means juggling several disconnected tools: one for contacts, one for templates, one for sending, and nothing for checking whether your domain is even set up to land in the inbox. MailForge Pro brings the whole workflow into a single desktop app.

## The solution

A modular desktop application with three layers:

- **GUI** (`CustomTkinter`) — template builder with live preview, contact management, campaign console, dark/light themes.
- **SMTP engine** — multi-account rotation, natural send delays, and authentication headers (SPF/DMARC/Reply-To/List-Unsubscribe).
- **Data layer** (`SQLAlchemy` + SQLite) — contacts, groups, templates, campaigns, and engagement tracking.

## Tech stack

| Layer | Tools |
|---|---|
| GUI | `customtkinter`, `pillow` |
| Data | `SQLAlchemy`, SQLite |
| Email | Python `smtplib`, `dnspython` (MX/SPF/DMARC checks), `PySocks` |
| Reports | `openpyxl` (Excel), `fpdf2` (PDF) |

## Key features

- **Multi-account SMTP rotation** with automatic failover.
- **Contact management**: groups, segments, import/export, engagement scoring.
- **Campaign engine**: send, schedule, draft, and A/B test.
- **Deliverability suite**: domain audit (MX/SPF/DMARC), pre-send spam-score analysis, content cleaning.
- **Reporting**: export campaign results to PDF and Excel.
- **Bounce & complaint tracking**.

## Architecture

See [`docs/architecture.md`](./docs/architecture.md).

## Illustrative code

A representative, non-proprietary excerpt (the SQLAlchemy data model shape) is in
[`samples/illustrative_interface.py`](./samples/illustrative_interface.py).

---

> Intended for **permission-based** email to opted-in contacts. Use responsibly and in line with anti-spam law (CAN-SPAM / GDPR).

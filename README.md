1. Clone the repository:
   ```bash
   git clone [https://github.com/nicotinflow/thermal-label-batch-printer.git](https://github.com/nicotinflow/thermal-label-batch-printer.git)
   cd thermal-label-batch-printer
# Thermal Label Batch Printer (TSPL / 100x150mm)

Lightweight Python utility for generating and printing 100x150mm shipping labels directly from e-commerce CSV order exports (e.g., Shoptet, Zásilkovna, PPL) to TSPL-compatible thermal label printers (such as Xprinter XP-420B).

## Features
- Parses standard semicolon-delimited CSV order exports
- Generates raw TSPL2 commands for crisp 203 DPI barcode and address rendering
- Supports direct USB/network raw socket printing without heavy driver overhead
- Zero external heavy dependencies

## Quick Start

Clone the repository:

    git clone https://github.com/nicotinflow/thermal-label-batch-printer.git
    cd thermal-label-batch-printer

Run with your order export CSV:

    python label_printer.py orders.csv --printer-ip 192.168.1.50

## License
MIT

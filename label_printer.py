import csv
import argparse
import socket
from pathlib import Path


def build_tspl_label(order_id: str, recipient: str, street: str, city: str, zip_code: str, carrier: str) -> str:
    """Generates raw TSPL2 commands for a 100x150mm (203 DPI) shipping label."""
    tspl = [
        "SIZE 100 mm, 150 mm",
        "GAP 3 mm, 0 mm",
        "DIRECTION 1",
        "CLS",
        f'TEXT 40,40,"4",0,1,1,"CARRIER: {carrier.upper()}"',
        f'TEXT 40,100,"3",0,1,1,"ORDER: #{order_id}"',
        "BAR 40,150,720,4",
        f'TEXT 40,180,"3",0,1,1,"{recipient}"',
        f'TEXT 40,230,"3",0,1,1,"{street}"',
        f'TEXT 40,280,"3",0,1,1,"{zip_code} {city}"',
        f'BARCODE 40,360,"128",120,1,0,3,3,"{order_id}"',
        "PRINT 1,1",
        ""
    ]
    return "\r\n".join(tspl)


def send_to_network_printer(ip: str, port: int, payload: str) -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(5.0)
        sock.connect((ip, port))
        sock.sendall(payload.encode("utf-8"))


def process_csv(csv_path: Path, printer_ip: str | None, port: int, dry_run: bool) -> None:
    with csv_path.open(mode="r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f, delimiter=";")
        for row in reader:
            tspl_data = build_tspl_label(
                order_id=row.get("order_id", "0000"),
                recipient=row.get("recipient", ""),
                street=row.get("street", ""),
                city=row.get("city", ""),
                zip_code=row.get("zip", ""),
                carrier=row.get("carrier", "STANDARD"),
            )
            if dry_run or not printer_ip:
                print(f"--- Label for #{row.get('order_id')} ---")
                print(tspl_data)
            else:
                send_to_network_printer(printer_ip, port, tspl_data)
                print(f"Printed label for order #{row.get('order_id')}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Batch print 100x150mm TSPL shipping labels from CSV.")
    parser.add_argument("csv_file", type=Path, help="Path to semicolon-delimited orders CSV")
    parser.add_argument("--printer-ip", type=str, default=None, help="Thermal printer IP address")
    parser.add_argument("--port", type=int, default=9100, help="Raw printer port (default: 9100)")
    parser.add_argument("--dry-run", action="store_true", help="Print TSPL commands to stdout instead of printer")
    args = parser.parse_args()

    process_csv(args.csv_file, args.printer_ip, args.port, args.dry_run)

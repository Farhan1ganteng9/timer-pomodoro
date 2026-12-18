"""Timer Pomodoro sederhana berbasis CLI.

Contoh pemakaian:
    python pomodoro.py
    python pomodoro.py --kerja 25 --istirahat 5 --sesi 4
    python pomodoro.py --kerja 0.1 --istirahat 0.05 --sesi 2
"""

import argparse
import time


def hitung_mundur(label, menit):
    """Hitung mundur selama `menit` menit sambil menampilkan sisa waktu."""
    total_detik = int(menit * 60)
    print(f"\n{label} dimulai ({menit:g} menit). Tekan Ctrl+C untuk berhenti.")
    for sisa in range(total_detik, 0, -1):
        menit_sisa, detik_sisa = divmod(sisa, 60)
        print(f"\r{label}: {menit_sisa:02d}:{detik_sisa:02d} tersisa   ", end="", flush=True)
        time.sleep(1)
    print(f"\r{label} selesai!                 ")
    print("\a", end="", flush=True)  # bunyi bel terminal


def main():
    parser = argparse.ArgumentParser(description="Timer Pomodoro sederhana")
    parser.add_argument("--kerja", type=float, default=25,
                        help="lama sesi fokus dalam menit (bawaan: 25)")
    parser.add_argument("--istirahat", type=float, default=5,
                        help="lama istirahat dalam menit (bawaan: 5)")
    parser.add_argument("--sesi", type=int, default=4,
                        help="jumlah sesi fokus (bawaan: 4)")
    args = parser.parse_args()

    if args.kerja <= 0 or args.istirahat < 0 or args.sesi < 1:
        parser.error("kerja harus > 0, istirahat >= 0, dan sesi >= 1")

    print("=== Timer Pomodoro ===")
    print(f"Fokus {args.kerja:g} menit, istirahat {args.istirahat:g} menit, "
          f"{args.sesi} sesi.")

    try:
        for sesi in range(1, args.sesi + 1):
            hitung_mundur(f"Sesi fokus {sesi}/{args.sesi}", args.kerja)
            if sesi < args.sesi and args.istirahat > 0:
                hitung_mundur("Istirahat", args.istirahat)
    except KeyboardInterrupt:
        print("\nTimer dihentikan. Sampai jumpa!")
        return

    print("\nSemua sesi selesai. Kerja bagus!")


if __name__ == "__main__":
    main()

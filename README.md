# Timer Pomodoro

Program Python sederhana untuk timer Pomodoro di terminal: sesi fokus bergantian dengan istirahat, lengkap dengan hitung mundur dan bunyi bel saat waktu habis.

## Cara menjalankan

Pastikan Python 3 sudah terpasang, lalu jalankan:

```bash
python pomodoro.py
```

Secara bawaan program menjalankan 4 sesi fokus 25 menit dengan istirahat 5 menit di antaranya.

## Pilihan

Atur sendiri lama fokus, istirahat, dan jumlah sesi:

```bash
python pomodoro.py --kerja 25 --istirahat 5 --sesi 4
```

- `--kerja` — lama sesi fokus dalam menit (boleh desimal, mis. `0.1` untuk tes cepat)
- `--istirahat` — lama istirahat dalam menit
- `--sesi` — jumlah sesi fokus

Tekan `Ctrl+C` kapan saja untuk berhenti.

# Fluent English

Aplikasi latihan bahasa Inggris untuk level menengah–atas (bukan dari nol). Buka `index.html` di browser.

- **Rencana 90 hari** (Beranda): tugas harian 30–45 menit, yaitu kosa kata, grammar, ngobrol, terjemah, dan membaca, plus 1 hari review per minggu. Tugas tercentang otomatis.
- **Ngobrol**: 34 situasi (kerja, sehari-hari, travel, opini, sosial) + situasi bebas. Di Claude, partner AI membalas dan mengoreksi setiap kalimat.
- **Grammar**: 30 topik lanjutan dengan penjelasan bahasa Indonesia, kuis, dan soal tambahan dari AI.
- **Kosa Kata**: 624 ungkapan dengan spaced repetition + generator kata dari AI tanpa batas.
- **Terjemah**: 179 kalimat dua arah + kalimat baru dari AI.
- **Membaca**: 20 bacaan B1+–C1 dengan arti per kata + bacaan baru dari AI.

Data: `vocab.js`, `scenarios.js`, `grammar.js`, `translate.js`, `reading.js`. Progres disimpan di browser (localStorage).

## Versi offline (unduh)

`fluent-english-offline.html` adalah satu file berisi semuanya. Simpan, lalu buka di Chrome atau Edge. Untuk membuat ulang file ini setelah mengubah data: `python3 build.py`.
Di versi offline: suara baca memakai suara bahasa Inggris dari perangkat, dan mikrofon memakai pengenal suara browser (Chrome/Edge, perlu internet). Fitur AI (koreksi percakapan, cek kalimat, generator kata/kalimat/bacaan) hanya ada di versi link Claude.

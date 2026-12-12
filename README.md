# MYKA DIGITAL Kredit HP Pro — V2.0 RC3

Status: kandidat pengujian, bukan Stable. Website produksi tetap pada main sampai semua gate lulus. Backup kode lama: branch backup/pre-v2. Jangan menaruh backup pelanggan dalam repo publik.

## Penggunaan
- Isi modal dan harga tunai (kosong berarti sama dengan modal). Biaya toko mengurangi proyeksi laba; biaya tambahan pembeli dibayar saat akad.
- Pilih 3/6 bulan atau 12/24 minggu (mingguan contoh); custom 2–24. DP dan margin disimpan per tenor selama sesi. Admin standar Rp100.000; pilih Custom untuk mengubah.
- Margin sekali dari harga tunai dikurangi DP; angsuran terakhir menyesuaikan agar total tetap. Tanggal akad adalah periode 0; angsuran pertama satu periode sesudahnya.
- ROI = proyeksi laba / total biaya tercatat. BEP berbasis arus kas kumulatif. Proyeksi bukan laba akuntansi lengkap bila ada biaya lain yang belum dicatat.
- Pembukuan menggunakan kontrak lama, pembayaran penuh per angsuran, dan laporan arus kas menurut tanggal akad/pembayaran. Daftar pelanggan diturunkan dari kontrak (nama+WA); stok katalog diatur manual.
- Katalog produk menyimpan nama, merek, tipe, spesifikasi, harga, stok dan foto lokal hingga 200 KB. Simulasi tidak mengurangi stok.
- Backup JSON sebelum pembaruan; simpan di tempat pribadi dan aman. Pemulihan mengganti data setelah konfirmasi dan menyimpan salinan sebelumnya di browser. Migrasi mempertahankan key penyimpanan lama dan tidak menghitung ulang kontrak historis.
- PIN lokal dan mode pembeli hanya melindungi tampilan; bukan autentikasi server atau enkripsi. Hindari NIK/data sensitif, perangkat bersama, dan pengiriman backup melalui chat.
- PWA: buka Chrome pada HTTPS, tambahkan ke layar utama. Versi baru menawarkan pemuatan ulang; simpan pekerjaan terlebih dahulu.

## Changelog RC1
Rumus biaya dan pembulatan, tanggal akhir bulan, empat tenor dan pengaturan per sesi, laporan periodik, katalog produk, mode gelap, pembatasan mode pembeli, validasi impor, konfirmasi pemulihan/sampel, mitigasi XSS/CSV injection, cache PWA terbatas pada aset aplikasi.

## Gate sebelum Stable
1. node tests/finance.cjs
2. python -m http.server 8765 + python tests/browser.py (Playwright Chromium).
3. Uji nyata Chrome Android: instal PWA, offline, ekspor/cetak PDF, WA tanpa kirim otomatis, PIN, backup produksi/restore di profil uji, layout dan data lama.
4. Audit keamanan dan hasil migrasi data nyata tanpa membagikan backup. Publikasi hanya setelah gate penting lulus.

Batasan: localStorage bukan database terenkripsi, kuota foto terbatas, laporan hanya arus kas kontrak tercatat, belum mendukung pembayaran parsial atau sinkronisasi perangkat. Tarif denda adalah simulasi; nominal nyata harus diputuskan pemilik sesuai kesepakatan dan aturan yang berlaku.

## Changelog RC2
- Validasi tipe data cadangan, pengamanan penulisan dari tab lama (deteksi perubahan, bukan transaksi database atomik), pembatalan perubahan jika penyimpanan gagal pada transaksi utama, validasi tanggal bayar dan akad.
- Pembatasan aksi pemilik dan perubahan PIN, pemulihan cadangan dengan sesi PIN dikunci kembali, perbaikan informasi cicilan akhir katalog.
- Cache versi RC2. Cadangan asli sebelum migrasi dipertahankan.

## Rollback
Sebelum deployment simpan backup JSON pengguna di perangkat pribadi. Kode produksi sebelum V2 tersimpan di branch backup/pre-v2 (commit cbbca4d469070539aae57ebcb95f8db216c037bc). Bila perlu rollback, lakukan revert merge melalui branch baru, uji, lalu merge. Naikkan versi cache service worker pada rollback agar pengguna memperoleh aset yang benar. Jangan memulihkan backup lama secara otomatis: ekspor data terbaru dahulu dan periksa kompatibilitas; kontrak yang dibuat setelah backup harus dipertahankan. Versi lama tidak memahami seluruh fitur baru.

## Uji HP tanpa mengganggu produksi
Unduh artefak MYKA-Pro-V2-RC2-preview dari GitHub Actions setelah lulus. Ekstrak di folder Download. Jalankan server lokal hanya pada 127.0.0.1 (mis. Termux dengan Python: python -m http.server 8765 --bind 127.0.0.1 dari folder hasil ekstrak). Buka http://127.0.0.1:8765/ di Chrome Android; origin berbeda dari GitHub Pages. Gunakan data fiktif, jangan unggah data pelanggan ke GitHub. Uji empat tenor, transaksi, pembayaran, PDF/CSV, WA, PIN, instal PWA dan offline. Catat hasil. Hentikan server setelah pengujian. Jangan gunakan RC untuk transaksi nyata.

## Changelog RC3
Tiga mode jadwal (otomatis, semi, manual), tanggal akad terpisah, urutan tanggal wajib meningkat, edit kontrak dengan angsuran lunas terkunci, alasan dan riwayat, cetak lampiran akad, CSV jadwal dan laporan periode, simulasi denda sesuai pilihan angsuran. Arus kas tetap berdasarkan pembayaran aktual, bukan tanggal jatuh tempo. Kontrak lama tidak dihitung ulang. Draft tanggal kalkulator hanya selama sesi, jadwal kontrak tersimpan. PIN lokal bukan enkripsi. Uji di preview dengan data fiktif.

## Cloudflare Pages RC3 update
Direct Upload the tested RC3 preview artifact ZIP into the EXISTING myka-kredit-pro-rc2 project as a new deployment. No ZIP extraction. Preview keeps RC2's isolated data/theme key intentionally for migration. Its cache changes to RC3. Never merge preview-rc2 into main. Main release comes from development/v2 only.

## Release gate / live QA
The qa/rc3-live branch verifies five deployed assets against the exact RC3 package over HTTPS and runs isolated Chromium regression against Cloudflare. No production changes. For rollback keep backup/pre-v2; export a local backup before switching code or restoring data. Never import real data into preview. Revert production code only after preserving the current data backup; older code may not support RC3 schedule metadata.

Live QA checkpoint: owner dashboard confirmed a successful new deployment on 2026-12-12; recheck exact deployed assets and isolated browser acceptance before any production release.

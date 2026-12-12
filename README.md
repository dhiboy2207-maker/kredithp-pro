# MYKA DIGITAL Kredit HP Pro — V2.0 Stable

Rilis 12 Desember 2026. Website produksi: https://dhiboy2207-maker.github.io/kredithp-pro/. Backup kode lama: branch backup/pre-v2. Jangan menaruh backup pelanggan dalam repo publik.

## Penggunaan
- Isi modal dan harga tunai (kosong berarti sama dengan modal). Biaya toko mengurangi proyeksi laba; biaya tambahan pembeli dibayar saat akad.
- Pilih 3/6 bulan atau 12/24 minggu (mingguan contoh); custom 2–24. DP dan margin disimpan per tenor selama sesi. Admin standar Rp100.000; pilih Custom untuk mengubah.
- Margin sekali dari harga tunai dikurangi DP; angsuran terakhir menyesuaikan agar total tetap. Tanggal akad adalah periode 0; mode otomatis satu periode sesudahnya, semi otomatis dari tanggal pertama yang dipilih, manual setiap angsuran.
- ROI = proyeksi laba / total biaya tercatat. BEP berbasis arus kas kumulatif. Proyeksi bukan laba akuntansi lengkap bila ada biaya lain yang belum dicatat.
- Pembukuan menggunakan kontrak lama, pembayaran penuh per angsuran, dan laporan arus kas menurut tanggal akad/pembayaran. Daftar pelanggan diturunkan dari kontrak (nama+WA); stok katalog diatur manual.
- Katalog produk menyimpan nama, merek, tipe, spesifikasi, harga, stok dan foto lokal hingga 200 KB. Simulasi tidak mengurangi stok.
- Backup JSON sebelum pembaruan; simpan di tempat pribadi dan aman. Pemulihan mengganti data setelah konfirmasi dan menyimpan salinan sebelumnya di browser. Migrasi mempertahankan key penyimpanan lama dan tidak menghitung ulang kontrak historis.
- PIN lokal dan mode pembeli hanya melindungi tampilan; bukan autentikasi server atau enkripsi. Hindari NIK/data sensitif, perangkat bersama, dan pengiriman backup melalui chat.
- PWA: buka Chrome pada HTTPS, tambahkan ke layar utama. Versi baru menawarkan pemuatan ulang; simpan pekerjaan terlebih dahulu.

## Changelog RC1
Rumus biaya dan pembulatan, tanggal akhir bulan, empat tenor dan pengaturan per sesi, laporan periodik, katalog produk, mode gelap, pembatasan mode pembeli, validasi impor, konfirmasi pemulihan/sampel, mitigasi XSS/CSV injection, cache PWA terbatas pada aset aplikasi.

## Bukti dan batas validasi
- RC3: 552 kombinasi pembulatan dan 138 kombinasi jadwal, browser Chromium dan migrasi data sintetis lulus (Actions 48925541102).
- Live Cloudflare: lima aset identik melalui HTTPS dan browser regression lulus (Actions 48939882169).
- Pemilik menguji input tanggal manual pada Android: 30 Jan, 27 Feb, 30 Mar 2027; hasil tabel cocok. Pemilik menyatakan website utama kosong. Instalasi PWA, cetak PDF dan WA pada perangkat fisik belum diuji menyeluruh; browser otomatis menguji fungsi terkait tanpa mengirim pesan. Tidak ada audit penetrasi independen.

Batasan: localStorage bukan database terenkripsi, kuota foto terbatas, laporan hanya arus kas kontrak tercatat, belum mendukung pembayaran parsial atau sinkronisasi perangkat. Tarif denda adalah simulasi; nominal nyata harus diputuskan pemilik sesuai kesepakatan dan aturan yang berlaku.

## Changelog RC2
- Validasi tipe data cadangan, pengamanan penulisan dari tab lama (deteksi perubahan, bukan transaksi database atomik), pembatalan perubahan jika penyimpanan gagal pada transaksi utama, validasi tanggal bayar dan akad.
- Pembatasan aksi pemilik dan perubahan PIN, pemulihan cadangan dengan sesi PIN dikunci kembali, perbaikan informasi cicilan akhir katalog.
- Cache versi RC2. Cadangan asli sebelum migrasi dipertahankan.

## Rollback
Sebelum deployment simpan backup JSON pengguna di perangkat pribadi. Kode produksi sebelum V2 tersimpan di branch backup/pre-v2 (commit cbbca4d469070539aae57ebcb95f8db216c037bc). Bila perlu rollback, lakukan revert merge melalui branch baru, uji, lalu merge. Naikkan versi cache service worker pada rollback agar pengguna memperoleh aset yang benar. Jangan memulihkan backup lama secara otomatis: ekspor data terbaru dahulu dan periksa kompatibilitas; kontrak yang dibuat setelah backup harus dipertahankan. Versi lama tidak memahami seluruh fitur baru.

## Uji HP tanpa mengganggu produksi
Buka https://myka-kredit-pro-rc2.pages.dev/ dengan data fiktif. Jangan impor data asli ke situs uji. Tidak perlu Termux, ekstrak ZIP atau APK.

## Changelog RC3
Tiga mode jadwal (otomatis, semi, manual), tanggal akad terpisah, urutan tanggal wajib meningkat, edit kontrak dengan angsuran lunas terkunci, alasan dan riwayat, cetak lampiran akad, CSV jadwal dan laporan periode, simulasi denda sesuai pilihan angsuran. Arus kas tetap berdasarkan pembayaran aktual, bukan tanggal jatuh tempo. Kontrak lama tidak dihitung ulang. Draft tanggal kalkulator hanya selama sesi, jadwal kontrak tersimpan. PIN lokal bukan enkripsi. Uji di preview dengan data fiktif.

## Rilis V2.0 Stable
Perubahan dari RC3 teruji: label rilis, cache PWA baru, dokumentasi dan pengujian rilis. Rumus dan fitur bisnis tidak diubah. Penyimpanan produksi tetap kredithp_pro_v1_data, tidak memakai key preview. Tidak ada penghapusan data. Gunakan ekspor JSON lokal rutin, PIN dan kunci layar perangkat; hindari NIK/identitas sensitif. Versi lokal tanpa sinkronisasi atau enkripsi database.

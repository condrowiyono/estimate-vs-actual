# Data dan Notebook

Repositori ini melengkapi Karya Akhir berjudul "Keterkaitan Estimasi dan Realisasi *Effort* pada Tim Lintas Situs di
Perusahaan Dompet Digital" (Magister Teknologi Informasi, Fakultas Ilmu Komputer, Universitas Indonesia). Isinya
dataset tersamar dan notebook Jupyter (Python) yang menghasilkan angka, tabel, dan gambar analisis kuantitatif.

Susunan repositori mengikuti paket replikasi Tawosi, Moussa, dan Sarro (2022), "On the Relationship Between Story
Point and Development Effort in Agile Open-Source Software" (ESEM '22):
<https://github.com/SOLAR-group/SPvsDevelopmentEffort>. Bedanya, analisis di sini ditulis sebagai notebook Jupyter,
bukan skrip R, dan datanya berasal dari satu perusahaan (disamarkan sebagai XYZ), bukan dari proyek sumber terbuka.

## Isi

```
Dataset/
  Penyaringan sampel/proyek.csv      satu baris per proyek OKR sampai 2026/Q2 (7.872 proyek)
  P1 dan P2/T01.csv ... T18.csv      sampel: satu baris per proyek, satu berkas per tim (1.398 proyek)
  Estimasi ulang Epic/T01.csv ...    satu baris per Epic proyek sampel, satu berkas per tim (1.507 Epic)
Notebooks/
  0_Penyaringan_Sampel_dan_Proksi_Realisasi.ipynb
  P1_Korelasi.ipynb
  P2_Konsistensi.ipynb
  P2_Estimasi_Ulang_Epic.ipynb
  Rangkuman_Proposisi_dan_Sensitivitas.ipynb
  fungsi.py                          pembacaan dataset, statistik, uji permutasi, bantuan gambar
```

| Notebook | Isi | Dataset |
|---|---|---|
| `0_Penyaringan_Sampel_dan_Proksi_Realisasi` | Proyek yang gugur per kriteria S1–S5; dua pemeriksaan realisasi sebagai proksi | `Penyaringan sampel`, `P1 dan P2` |
| `P1_Korelasi` | ρ Spearman estimasi dengan realisasi per kelompok, uji permutasi di dalam tim, ρ per tim | `P1 dan P2` |
| `P2_Konsistensi` | Median rasio realisasi/estimasi per kelompok, uji permutasi, arah per tim, kelas ukuran estimasi, kelas jumlah *assignee* | `P1 dan P2` |
| `P2_Estimasi_Ulang_Epic` | Estimasi ulang *Epic* sesudah pengembangan dimulai; rasio dipecah menjadi penjadwalan, pengembangan, dan sisa | `Estimasi ulang Epic`, `P1 dan P2` |
| `Rangkuman_Proposisi_dan_Sensitivitas` | Putusan P1 dan P2 serta dua analisis sensitivitas | `P1 dan P2` |

Proposisi yang diuji:

- **P1 (korelasi):** korelasi estimasi dengan realisasi *effort* lebih rendah pada proyek lintas situs daripada proyek
  satu situs.
- **P2 (konsistensi):** realisasi lebih besar terhadap estimasinya pada proyek lintas situs daripada proyek satu situs.

## Cara menjalankan

Python 3.12.

```sh
python -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/jupyter lab Notebooks
```

Setiap notebook berdiri sendiri dan dapat dijalankan dari atas ke bawah. Notebook yang tersimpan sudah memuat
keluarannya. Uji permutasi memakai 10.000 pengacakan dengan benih tetap, jadi nilai p sama pada setiap kali jalan
selama urutan baris data (kolom `Urutan`) tidak diubah.

## Kamus data

Satuan *effort* adalah orang-hari. Nilai kosong ditulis `NULL`, seperti pada dataset Tawosi dkk.

### `Penyaringan sampel/proyek.csv`

| Kolom | Arti |
|---|---|
| `Kode_Proyek` | Kode acak proyek; `Pxxxx` masuk sampel, `Xxxxx` tidak |
| `S1_Data_Dapat_Dipakai` | 1 bila proyek lolos kriteria S1 |
| `S2_Proyek_Selesai` | 1 bila proyek lolos kriteria S2 |
| `Estimasi` | Estimasi proyek OKR |
| `Realisasi` | Realisasi *effort* proyek |
| `Jumlah_Epic` | Banyaknya *Epic* proyek |
| `Jumlah_Effort_Epic` | Jumlah *effort* semua *Epic* proyek |
| `Epic_Bersama` | 1 bila ada *Epic* yang juga dimiliki proyek lain |
| `Jumlah_Assignee` | Banyaknya *assignee* (developer dan tester) yang situsnya diketahui |

Kolom angka hanya diisi untuk proyek yang lolos S1 dan S2. Kriteria S3–S5 dihitung dari kolom itu di notebook 0.

### `P1 dan P2/Txx.csv`

| Kolom | Arti |
|---|---|
| `Urutan` | Urutan baris asli sampel; dipakai agar uji permutasi dapat diulang persis |
| `Kode_Proyek` | Kode acak proyek |
| `Tim` | Kode acak tim (T01–T18) |
| `Triwulan` | Triwulan OKR proyek |
| `Kelompok` | `satu situs` atau `lintas situs`, menurut situs para *assignee* |
| `Jumlah_Assignee` | Banyaknya *assignee* proyek |
| `Estimasi` | Estimasi proyek OKR |
| `Realisasi` | Realisasi *effort* proyek |
| `Realisasi_Tidak_Diubah` | 1 bila tidak ada *Epic* yang Total *effort*-nya berubah sesudah masuk Developing; 0 bila ada; `NULL` bila tidak ada *Epic* yang pernah masuk Developing |

### `Estimasi ulang Epic/Txx.csv`

`<X>` adalah `Dev` atau `QA`.

| Kolom | Arti |
|---|---|
| `Kode_Epic` | Kode acak *Epic* |
| `Kode_Proyek`, `Tim` | Proyek dan tim pemilik *Epic* |
| `Estimasi_<X>_Saat_Mulai` | Estimasi *Epic* saat masuk Developing (sampai satu jam sesudahnya); `NULL` bila belum bernilai |
| `Estimasi_<X>_Akhir` | Estimasi *Epic* sesudah perubahan terakhir |
| `Jumlah_Perubahan_<X>` | Banyaknya perubahan estimasi lebih dari satu jam sesudah *Epic* masuk Developing |
| `Perubahan_<X>_Bersama_Total` | Banyaknya perubahan itu yang terjadi bersama perubahan Total *effort* |
| `Hari_Ke_Perubahan_Pertama_<X>` | Hari dari *Epic* masuk Developing sampai perubahan pertama |
| `In_Progress_Time` | Jumlah waktu pengerjaan *Task* di bawah *Epic* (proksi In-Progress Time Tawosi dkk., 2022) |

## Penyamaran data

Data berasal dari sistem pengelolaan proyek dan Jira perusahaan studi kasus. Dataset di sini hanya memuat kode acak
dan angka. Nama orang, alamat surel, nama tim, nama proyek, kunci Jira, tanggal, dan negara situs tidak disertakan.
Peta dari kode acak ke identitas asli tidak disimpan di repositori ini. Karena itu, langkah dari ekspor mentah ke
dataset ini tidak dapat diulang dari repositori ini.

## Penulis

Condro Wiyono

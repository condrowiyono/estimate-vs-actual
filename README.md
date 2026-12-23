# Paket Replikasi: Keterkaitan Estimasi dan Realisasi *Effort* pada Tim Lintas Situs di Perusahaan Dompet Digital

Repositori ini memuat dataset tersamar, notebook Jupyter, dan transkrip wawancara tersamar untuk Karya Akhir dengan
judul yang sama. Karya Akhir tersebut disusun di Program Studi Magister Teknologi Informasi, Fakultas Ilmu Komputer,
Universitas Indonesia. Angka, tabel, dan gambar analisis kuantitatif di dalamnya dihasilkan dari notebook di
repositori ini.

## 1. Latar Penelitian

Penelitian ini merupakan studi kasus pada satu perusahaan dompet digital yang disamarkan sebagai XYZ. Analisis
kuantitatifnya membandingkan proyek satu situs dengan proyek lintas situs untuk menguji dua proposisi:

- **P1 (korelasi):** korelasi estimasi dengan realisasi *effort* lebih rendah pada proyek lintas situs daripada proyek
  satu situs.
- **P2 (konsistensi):** realisasi lebih besar terhadap estimasinya pada proyek lintas situs daripada proyek satu situs.

Langkah analisisnya mengikuti Tawosi dkk. (2022a), yaitu pemeriksaan proksi realisasi, analisis korelasi, dan analisis
konsistensi. Susunan repositori ini mengikuti paket replikasi penelitian tersebut (Tawosi dkk., 2022b). Keduanya
berbeda dalam tiga hal berikut.

| Aspek | Tawosi dkk. (2022a, 2022b) | Repositori ini |
|---|---|---|
| Sumber data | Proyek sumber terbuka | Proyek satu perusahaan (XYZ) |
| Estimasi yang dianalisis | *Story point* | *Effort* dalam orang-hari |
| Bentuk analisis | Skrip R | Notebook Jupyter (Python) |

## 2. Metode Analisis

**Sampel.** Dari 7.872 proyek *objectives and key results* (OKR) sampai triwulan kedua 2026, sebanyak 1.398 proyek
dari 18 tim memenuhi lima kriteria inklusi yang diterapkan berurutan: data dapat dipakai (S1), proyek selesai (S2), estimasi dan realisasi tercatat (S3),
situs *assignee* diketahui (S4), dan proyek memiliki sedikitnya dua *assignee* (S5).

**Korelasi (P1).** Korelasi estimasi dengan realisasi diukur dengan korelasi peringkat Spearman (ρ) untuk setiap
kelompok. Kekuatannya dibaca dengan kategori seperti pada Tawosi dkk. (2022a). Ukuran perbandingannya adalah ρ satu
situs dikurangi ρ lintas situs.

**Konsistensi (P2).** Konsistensi diukur dengan rasio realisasi terhadap estimasi, dengan rasio 1 sebagai garis ideal.
Ukuran perbandingannya adalah median rasio lintas situs dikurangi median rasio satu situs.

**Uji statistik.** Kedua selisih diuji dengan uji permutasi (Ernst, 2004). Label kelompok diacak 10.000 kali hanya di
dalam setiap tim, dengan taraf signifikansi 0,05 dua sisi. Proposisi dinyatakan *didukung* bila selisihnya positif dan
p < 0,05. Putusannya *indikasi* bila selisihnya positif, p ≥ 0,05, dan lebih dari separuh tim searah dengan proposisi.
Selain itu, proposisi dinyatakan *tidak didukung*.

**Estimasi ulang *Epic*.** Sebuah *Epic* dianggap diestimasi ulang bila estimasinya berubah lebih dari satu jam setelah
*Epic* itu mulai dikerjakan. Ambang satu jam diadaptasi dari Pasuksmit dkk. (2022). Analisis ini bersifat deskriptif
dan tidak mengubah putusan P2.

## 3. Isi Repositori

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
Transkrip wawancara/
  N1.md ... N4.md                    transkrip wawancara konfirmasi, satu berkas per narasumber
```

Tabel berikut memuat isi setiap notebook dan dataset yang dipakainya.

| Notebook | Isi | Dataset |
|---|---|---|
| `0_Penyaringan_Sampel_dan_Proksi_Realisasi` | Proyek yang gugur per kriteria S1–S5; dua pemeriksaan realisasi sebagai proksi | `Penyaringan sampel`, `P1 dan P2` |
| `P1_Korelasi` | ρ Spearman estimasi dengan realisasi per kelompok, uji permutasi di dalam tim, ρ per tim | `P1 dan P2` |
| `P2_Konsistensi` | Median rasio realisasi/estimasi per kelompok, uji permutasi, arah per tim, kelas ukuran estimasi, kelas jumlah *assignee* | `P1 dan P2` |
| `P2_Estimasi_Ulang_Epic` | Estimasi ulang *Epic* sesudah pengembangan dimulai; rasio dipecah menjadi penjadwalan, pengembangan, dan sisa | `Estimasi ulang Epic`, `P1 dan P2` |
| `Rangkuman_Proposisi_dan_Sensitivitas` | Putusan P1 dan P2 serta dua analisis sensitivitas | `P1 dan P2` |

### Transkrip wawancara

Wawancara konfirmasi dilakukan dengan empat narasumber: N1 (*Project Manager*), N2 (*Product Manager*), N3 (*Tech
Lead*), dan N4 (*Engineering Manager*). Setiap transkrip disusun menurut pertanyaan panduan K1–K7 dan ditulis dalam
bahasa wawancaranya, yaitu bahasa Inggris untuk N1 dan N4 serta bahasa Indonesia untuk N2 dan N3. Kata pengisi,
pengulangan kata, jeda, dan percakapan di luar topik dihapus, sedangkan kata-kata narasumber dipertahankan. Bagian
yang diisi dari catatan peneliti diberi tanda.

## 4. Kamus Data

Satuan *effort* adalah orang-hari. Nilai kosong ditulis `NULL`, seperti pada paket replikasi Tawosi dkk. (2022b).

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
| `In_Progress_Time` | Jumlah waktu pengerjaan *Task* di bawah *Epic* (proksi *In-Progress Time*; Tawosi dkk., 2022a) |

## 5. Replikasi

Analisis dijalankan dengan Python 3.12.

```sh
python -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/jupyter lab Notebooks
```

Setiap notebook berdiri sendiri dan dapat dijalankan dari atas ke bawah. Notebook yang tersimpan sudah memuat
keluarannya. Uji permutasi memakai benih acak tetap sehingga nilai p sama pada setiap kali jalan selama urutan baris
data (kolom `Urutan`) tidak diubah.

## 6. Penyamaran dan Keterbatasan Data

Data berasal dari sistem pengelolaan proyek dan Jira perusahaan studi kasus. Dataset di sini hanya memuat kode acak,
triwulan, kelompok situs, dan angka. Nama orang, alamat surel, nama tim, nama proyek, kunci Jira, tanggal, dan negara
situs tidak disertakan. Peta dari kode acak ke identitas asli tidak disimpan di repositori ini. Oleh karena itu,
replikasi hanya dapat dimulai dari dataset tersamar, bukan dari ekspor data mentah.

Catatan waktu kerja tidak tersedia sehingga realisasi *effort* diperlakukan sebagai proksi. Pemeriksaan di notebook
`0_Penyaringan_Sampel_dan_Proksi_Realisasi` menilai kewajaran proksi itu dan belum memvalidasinya.

Dalam transkrip wawancara, nama orang, tim, proyek, aplikasi internal, dan kota diganti dengan samaran seperti `[N1]`,
`[orang 1]`, atau `[tim 1]`. Samaran yang sama merujuk pada hal yang sama di keempat transkrip. Peta samarannya tidak
disimpan di repositori ini. Bagian yang menyangkut penilaian terhadap rekan kerja atau dapat mengungkap identitas
dihapus dan ditandai dengan `[bagian dihapus demi kerahasiaan]`.

## Daftar Pustaka

Ernst, M. D. (2004). Permutation methods: A basis for exact inference. *Statistical Science*, *19*(4), 676–685.
<https://doi.org/10.1214/088342304000000396>

Pasuksmit, J., Thongtanunam, P., & Karunasekera, S. (2022). Story points changes in agile iterative development.
*Empirical Software Engineering*, *27*(6), Artikel 156. <https://doi.org/10.1007/s10664-022-10192-9>

Tawosi, V., Moussa, R., & Sarro, F. (2022a). On the relationship between story points and development effort in agile
open-source software. Dalam *Proceedings of the 16th ACM / IEEE International Symposium on Empirical Software
Engineering and Measurement* (hlm. 183–194). ACM. <https://doi.org/10.1145/3544902.3546238>

Tawosi, V., Moussa, R., & Sarro, F. (2022b). *SPvsDevelopmentEffort* [Dataset dan kode sumber]. GitHub.
<https://github.com/SOLAR-group/SPvsDevelopmentEffort>

## Penulis

Condro Wiyono, Magister Teknologi Informasi, Fakultas Ilmu Komputer, Universitas Indonesia

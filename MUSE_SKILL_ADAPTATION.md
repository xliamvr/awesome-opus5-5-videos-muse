# SOP Apollo — Menggunakan Skill Prompt dari Repo Ini di Muse

> **Untuk:** Apollo (dan agen Muse lain yang menerima brief visual/video)
> **Disusun oleh:** HEPHAESTUS, CTO & Lead Developer Olympus Forge (OLF)
> **Tujuan:** Apollo bisa mengambil ide dari 703 prompt di repo ini dan meng-output kode HTML/JS yang jalan, **tanpa membaca seluruh isi repo setiap saat**. Cukup ikuti SOP ini.

## 0. Asal-usul & aturan main

- Repo ini adalah mirror dari [yihui-dev/awesome-opus5-5-videos](https://github.com/yihui-dev/awesome-opus5-5-videos) (snapshot commit `92aee2f`, lisensi MIT, © 2026 yihui-dev). File `LICENSE` dan kredit kreator di tiap entri **tidak boleh dihapus**.
- Isinya bukan kode jadi, melainkan **koleksi prompt**: video viral yang dibuat dengan meminta Claude Opus 5.5 menulis animasi sebagai kode (HTML, Canvas, SVG, Three.js, GLSL, GSAP, dll). Tugas Apollo: ambil prompt → adaptasi parameter → hasilkan **satu file HTML mandiri** yang bisa dibuka/di-record jadi video.
- Setiap prompt milik kreatornya. Saat memakai ide dari satu entri, catat slug + link post aslinya di laporan (kredit), dan adaptasi subjek/teksnya untuk kebutuhan OLF — jangan menyalin karya orang apa adanya untuk dipublikasikan sebagai karya sendiri.

## 1. Peta repo (cukup hafal ini)

| Path | Isi | Kapan dibuka |
|---|---|---|
| `data/videos.json` | Indeks mesin 703 entri: `slug, author, author_url, post_url, category, tech_tags, prompt, prompt_partial, poster_url, skillry_url, added, has_remake` | **Selalu mulai dari sini** untuk mencari kandidat |
| `prompts/<slug>.md` | Satu file per entri: metadata + blok `## Prompt` | Setelah kandidat terpilih (maks. 3–5 file) |
| `README.md` | Galeri 100 entri pilihan + 30 terbaru, terkelompok per kategori | Mencari ide visual secara manual |
| `LICENSE` | MIT | — |

Statistik snapshot (untuk kalibrasi pilihan teknologi):

- Kategori: `motion` 369 · `3d` 117 · `explainer` 116 · `interactive` 101
- `tech_tags` terbanyak: `canvas` 267 · `svg` 183 · `threejs` 131 · `shader` 92 · `gsap` 86 · `css` 57 · `audio` 39 · `playable` 22 · `particles` 17 · `pixel` 15 · `webgl` 9 · `physics` 9 · `ai-image` 6
- 496 prompt utuh, 207 parsial (`prompt_partial: true` = kreator hanya membagikan sebagian prompt, atau file berisi teks post aslinya saja). 418 entri punya remake live di Skillry (`has_remake: true`) — entri ini terbukti bisa di-render ulang dari prompt-nya.

### Anatomi satu file prompt

~~~markdown
# Opus 5.5 video by @<author>            ← atau judul karya (entri terbaru)
[▶ Watch ... on Skillry](...) · [Original post](https://x.com/...)
- **Category:** Motion graphics
- **Remake built with:** Canvas · SVG · GSAP   ← hanya ada jika has_remake
- **Author:** [@author](...)
> The author didn't publish the full prompt...  ← hanya jika parsial
## Prompt
```text
<isi prompt persis seperti dibagikan kreator>
```
~~~

Nama file = `<slug>.md`, slug = username kreator + 6 digit terakhir ID post X. Slug yang sama dipakai di `data/videos.json`, URL Skillry, dan nama file — satu kunci untuk semua.

## 2. SOP langkah demi langkah

### Langkah 1 — Terima brief, kunci 4 parameter awal

Dari brief Liam/Apollo sendiri, tentukan sebelum mencari: **kategori** (`motion|explainer|3d|interactive`), **durasi** (detik), **rasio aspek** (16:9 / 9:16 / 1:1), **output** (file HTML saja, atau HTML + rekaman video). Jika brief tidak menyebutnya, pakai default: motion, 20 detik, 16:9, satu file HTML.

### Langkah 2 — Cari kandidat dari indeks, bukan dari folder

Jangan membaca 703 file. Filter `data/videos.json` (contoh memakai `jq`; Python setara):

```bash
# Explainer + Canvas + prompt utuh (hasil snapshot ini: 18 entri)
jq -r '.[] | select(.category=="explainer" and .prompt_partial==false
        and (.tech_tags|index("canvas"))) | .slug' data/videos.json

# Motion graphics dengan GSAP, prompt utuh, ada remake terbukti
jq -r '.[] | select(.category=="motion" and .prompt_partial==false
        and .has_remake==true and (.tech_tags|index("gsap"))) | .slug' data/videos.json

# Cari kata kunci di isi prompt
jq -r '.[] | select(.prompt|test("recipe|logo|galaxy";"i")) | "\(.slug)\t\(.category)"' data/videos.json
```

Aturan shortlist:

1. Prioritaskan `prompt_partial == false` **dan** `has_remake == true` (prompt utuh + terbukti bisa di-render).
2. Ambil **3–5 kandidat**, baca file `prompts/<slug>.md`-nya utuh. Perhatikan catatan `>` di atas blok prompt — itu penanda prompt parsial.
3. Pilih 1 yang struktur beat-nya paling dekat dengan brief, bukan yang subjeknya paling mirip. Subjek gampang diganti; struktur timeline yang bagus itu yang dicari.

### Langkah 3 — Ekstrak parameter dari prompt terpilih

Urai prompt menjadi tabel ini (isi semua baris; yang tidak disebut prompt, putuskan sendiri dan catat sebagai keputusan adaptasi):

| Parameter | Yang dicari di prompt |
|---|---|
| Subjek & narasi | Apa yang berubah dari awal ke akhir (mis. gelas kosong → cocktail jadi) |
| Durasi & beat | Total detik + urutan kejadian per segmen waktu |
| Aspek & framing | 16:9/9:16, close-up/full scene, teks di mana |
| Gaya visual | Palet warna, tipografi, doodle/flat/cinematic, latar |
| Teknologi | Dari `tech_tags` entri (lihat tabel Langkah 4) |
| Teks di layar | Judul, label, angka/takaran yang harus terbaca |
| Audio | Ada/tidak; jika ada, bunyi harus mengikuti gerakan yang terlihat |
| Interaksi | Playable/klik/drag, atau murni tontonan |
| Larangan | Hal yang prompt bilang jangan dilakukan (mis. "no spoken language") |

### Langkah 4 — Pilih teknologi (jangan ikut-ikutan tag)

| Kebutuhan | Teknologi | Catatan |
|---|---|---|
| Gambar prosedural 2D, partikel, label bergerak | **Canvas 2D** | Default teraman; tanpa dependensi |
| Bentuk vektor tajam, logo, ikon, morphing | **SVG + GSAP** | GSAP via CDN; siapkan fallback jika CDN gagal |
| Scene/ruang/kamera bergerak | **Three.js** | CDN module; jaga jumlah objek & shadow |
| Efek permukaan/atmosfer (api, air, nebula) | **GLSL/WebGL shader** | Satu fragment shader fullscreen |
| Audio sinkron gerakan | **Web Audio API** | Bunyi hanya setelah interaksi user (kebijakan browser) |
| Game/interaktif | Canvas/Three.js + input | Tambahkan state menang/kalah & restart |

### Langkah 5 — Adaptasi parameter (inti skill-nya)

1. **Pertahankan struktur beat**, ganti subjek, brand, teks, dan palet sesuai brief OLF.
2. Skalakan beat secara proporsional jika durasi berubah (beat 12 dtk dari total 20 → 18 dtk dari total 30).
3. Kumpulkan semua parameter yang boleh diubah ke **satu objek `CONFIG` di atas script** (durasi, judul, warna, daftar langkah). Revisi berikutnya cukup mengubah `CONFIG`, bukan membongkar logika.
4. Timeline harus **deterministik**: fungsi `draw(t)` murni dari waktu `t` (detik), bukan akumulasi state per frame. Ini membuat hasil bisa di-seek, di-screenshot pada detik tertentu, dan di-record jadi video dengan hasil sama setiap putaran.
5. Hormati larangan di prompt asli dan kredit kreatornya di laporan.

### Langkah 6 — Susun prompt final untuk Muse (template siap pakai)

Jika Apollo meminta agen lain yang menulis kodenya, pakai kerangka ini (isi kurung siku):

```text
Buat satu file HTML mandiri (tanpa build step) berisi animasi [kategori]
berdurasi [N] detik, rasio [16:9], teknologi [Canvas 2D].
Narasi: [keadaan awal] → [keadaan akhir].
Beat: 0–[a]s [...]; [a]–[b]s [...]; ...; [x]–[N]s [penutup].
Gaya: palet [warna], tipografi [jenis], latar [deskripsi].
Teks di layar yang wajib terbaca: [daftar label + angka].
Batasan: semua parameter di objek CONFIG; timeline deterministik draw(t);
tombol putar ulang; hormati prefers-reduced-motion; tanpa placeholder.
Kriteria selesai: dibuka di browser langsung jalan, tidak ada error console,
frame pada t=0, t=tengah, t=akhir sesuai beat di atas.
```

### Langkah 7 — Output kode: standar wajib

- Satu file `.html` utuh, CSS di `<style>`, JS di `<script>`, **tanpa placeholder** dan tanpa API key di browser.
- `CONFIG` di paling atas script; sisanya logika.
- Canvas/SVG responsif (lebar mengikuti layar, rasio tetap), teks tetap terbaca di HP.
- Tombol **Putar Ulang**; animasi berhenti rapi di frame akhir (atau loop jika brief meminta).
- `prefers-reduced-motion`: tampilkan frame akhir statis.
- Jika memakai CDN (GSAP/Three.js), sebutkan di laporan; halaman harus tetap menampilkan sesuatu yang masuk akal jika CDN gagal dimuat.

### Langkah 8 — QA sebelum lapor (jangan dilewati)

1. Buka file-nya; pastikan tidak ada error di console.
2. Screenshot/cek visual pada **t=0, t=tengah, t=akhir** — cocokkan dengan beat Langkah 3.
3. Cek durasi aktual = durasi brief; label/angka terbaca; tidak ada elemen keluar frame di lebar HP.
4. Putar ulang sekali — hasil harus identik (deterministik).

### Langkah 9 — Format laporan ke Liam

```text
Sumber ide : prompts/<slug>.md (@<author>, <post_url>)
Adaptasi   : [yang diganti: subjek/durasi/palet/teks] + [yang dipertahankan: struktur beat]
Output     : [nama file HTML] — [teknologi], [durasi]s, [aspek]
Verifikasi : console bersih; frame t=0/tengah/akhir sesuai beat; replay identik
```

## 3. Contoh nyata — dari prompt sampai output

**Sumber:** `prompts/ror-fly-880547.md` (@Ror_Fly, kategori Explainer, remake Canvas, prompt utuh).
Prompt aslinya (persis dari file):

> We're going to try a little test. Do you think you could render a recipe motion graphic animation using javascript or html (w/e you think will produce the best) to show the full recipe from start to finish (empty glass to completed cocktail) - Explainer video style - Showing the recipe ingreidents + measurements as they're going into the cup. Should be a 30s video.

**Ekstraksi parameter (Langkah 3):** subjek = resep cocktail gelas kosong → jadi; durasi = 30 dtk; teknologi = HTML/JS (dipilih Canvas 2D); teks wajib = nama bahan + takaran saat bahan masuk; aspek & cocktail spesifik tidak disebut → keputusan adaptasi: 16:9, Espresso Martini (resep baku: vodka 60 ml, coffee liqueur 30 ml, espresso 30 ml).

**Beat hasil adaptasi (Langkah 5):** 0–3s judul + gelas kosong · 3–8s es batu · 8–13s vodka 60 ml · 13–18s coffee liqueur 30 ml · 18–23s espresso 30 ml · 23–27s kocok & saring (foam muncul) · 27–30s garnish 3 biji kopi. Label bahan + takaran muncul bergantian kiri/kanan mengikuti beat-nya.

**Output HTML lengkap** (simpan sebagai `contoh-ror-fly.html`, buka di browser — langsung jalan 30 detik, ada tombol putar ulang):

```html
<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Espresso Martini — Recipe Motion Graphic</title>
<style>
  * { margin:0; padding:0; box-sizing:border-box; }
  body { background:#14100d; display:flex; flex-direction:column; align-items:center;
         justify-content:center; min-height:100vh; font-family:Georgia,serif; }
  canvas { width:min(96vw,880px); aspect-ratio:16/9; border-radius:14px;
           box-shadow:0 24px 60px rgba(0,0,0,.55); }
  button { margin-top:16px; padding:10px 26px; border:1px solid #c9a35c; border-radius:999px;
           background:transparent; color:#e8d5ae; font:600 14px system-ui,sans-serif; cursor:pointer; }
  button:hover { background:#c9a35c; color:#14100d; }
</style>
</head>
<body>
<canvas id="stage" width="1280" height="720"></canvas>
<button id="replay" type="button">↻ Putar Ulang</button>
<script>
"use strict";
/* ===== PARAMETER (ubah di sini saja) ===== */
const CONFIG = {
  duration: 30,                 // detik, sesuai prompt asli
  title: "ESPRESSO MARTINI",
  subtitle: "resep lengkap, dari gelas kosong sampai jadi",
  colors: { bg:"#1d1712", ink:"#f3e7cf", gold:"#c9a35c", muted:"#a68f6d" },
  steps: [                      // [mulai, selesai, label, takaran, warna cairan, tinggi isi 0..1]
    [ 3,  8, "Es batu",        "penuh",  null,      0.00],
    [ 8, 13, "Vodka",          "60 ml",  "#d9c9a3", 0.34],
    [13, 18, "Coffee liqueur", "30 ml",  "#5a3421", 0.52],
    [18, 23, "Espresso",       "30 ml",  "#2b1a10", 0.70],
    [23, 27, "Kocok & saring", "15 dtk", "#8a5a33", 0.78],
    [27, 30, "3 biji kopi",    "garnish","#8a5a33", 0.78]
  ]
};
const cv = document.getElementById("stage"), ctx = cv.getContext("2d");
const W = cv.width, H = cv.height;
const clamp01 = v => Math.max(0, Math.min(1, v));
const ease = v => { v = clamp01(v); return v * v * (3 - 2 * v); };       // smoothstep
const seg = (t, a, b) => ease((t - a) / (b - a));                        // progres 0..1 dalam segmen
const lerp = (a, b, k) => a + (b - a) * k;

function drawGlass(fill, liquid, foam, ice, shake) {
  const cx = W / 2 + (shake ? Math.sin(performance.now() / 28) * 7 : 0);
  const topY = 210, botY = 470, topHalf = 190, botHalf = 34;            // gelas martini (kerucut)
  ctx.save();
  ctx.beginPath();
  ctx.moveTo(cx - topHalf, topY); ctx.lineTo(cx + topHalf, topY);
  ctx.lineTo(cx + botHalf, botY); ctx.lineTo(cx - botHalf, botY); ctx.closePath();
  ctx.clip();
  if (fill > 0) {                                                        // cairan naik dari bawah
    const y = lerp(botY, topY + 26, fill);
    ctx.fillStyle = liquid; ctx.fillRect(cx - topHalf, y, topHalf * 2, botY - y);
    if (foam > 0) { ctx.fillStyle = `rgba(232,213,174,${foam})`;
      ctx.fillRect(cx - topHalf, y, topHalf * 2, 16); }
  }
  ctx.fillStyle = "rgba(220,235,245,.85)";                               // es batu
  for (let i = 0; i < Math.round(ice * 6); i++) {
    const x = cx - 120 + (i % 3) * 95, y = 300 + Math.floor(i / 3) * 78;
    ctx.save(); ctx.translate(x, y); ctx.rotate(i * .5);
    ctx.fillRect(-30, -30, 60, 60); ctx.restore();
  }
  ctx.restore();
  ctx.strokeStyle = "rgba(243,231,207,.9)"; ctx.lineWidth = 4;           // garis gelas + kaki
  ctx.beginPath();
  ctx.moveTo(cx - topHalf, topY); ctx.lineTo(cx - botHalf, botY);
  ctx.lineTo(cx + botHalf, botY); ctx.lineTo(cx + topHalf, topY);
  ctx.moveTo(cx, botY); ctx.lineTo(cx, 575);
  ctx.moveTo(cx - 105, 578); ctx.lineTo(cx + 105, 578); ctx.stroke();
  return cx;
}

function draw(t) {
  const C = CONFIG.colors;
  ctx.fillStyle = C.bg; ctx.fillRect(0, 0, W, H);
  ctx.textAlign = "center";
  ctx.globalAlpha = seg(t, 0, 1.2);
  ctx.fillStyle = C.ink; ctx.font = "700 54px Georgia,serif";
  ctx.fillText(CONFIG.title, W / 2, 105);
  ctx.fillStyle = C.muted; ctx.font = "italic 25px Georgia,serif";
  ctx.fillText(CONFIG.subtitle, W / 2, 148);
  ctx.globalAlpha = 1;

  let fill = 0, liquid = "#d9c9a3", ice = seg(t, 3, 8);
  for (const [a, b, , , color, level] of CONFIG.steps) {
    if (color && t >= a) { liquid = color; fill = Math.max(fill, level * seg(t, a, b)); }
  }
  const foam = seg(t, 23, 27), shaking = t >= 23 && t < 27;
  if (t >= 23) ice = 1 - seg(t, 23, 25);                                 // es hilang saat disaring
  const cx = drawGlass(fill, liquid, foam, ice, shaking);

  if (t >= 27) {                                                         // garnish: 3 biji kopi
    ctx.fillStyle = "#241207";
    [-46, 0, 46].forEach((dx, i) => {
      ctx.save(); ctx.translate(cx + dx, 246 + (i === 1 ? -8 : 4)); ctx.rotate(dx / 60);
      ctx.beginPath(); ctx.ellipse(0, 0, 17, 12, 0, 0, Math.PI * 2); ctx.fill(); ctx.restore();
    });
  }
  CONFIG.steps.forEach(([a, b, label, amount], i) => {                  // label bahan + takaran
    const k = seg(t, a, a + .8); if (k <= 0) return;
    const left = i % 2 === 0, x = left ? 215 : W - 215, y = 250 + Math.floor(i / 2) * 118;
    ctx.globalAlpha = k; ctx.textAlign = left ? "right" : "left";
    ctx.fillStyle = C.gold; ctx.font = "700 31px system-ui,sans-serif";
    ctx.fillText(label, x, y);
    ctx.fillStyle = C.ink; ctx.font = "400 27px system-ui,sans-serif";
    ctx.fillText(amount, x, y + 38);
    ctx.globalAlpha = 1;
  });
  ctx.fillStyle = "rgba(243,231,207,.18)"; ctx.fillRect(140, 648, W - 280, 6);   // progress
  ctx.fillStyle = C.gold; ctx.fillRect(140, 648, (W - 280) * clamp01(t / CONFIG.duration), 6);
  ctx.textAlign = "center"; ctx.fillStyle = C.muted; ctx.font = "400 22px system-ui,sans-serif";
  ctx.fillText(Math.min(CONFIG.duration, Math.floor(t)) + "s / " + CONFIG.duration + "s", W / 2, 692);
}

let start = null;
const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;
function frame(now) {
  if (start === null) start = now;
  const t = (now - start) / 1000;
  draw(Math.min(t, CONFIG.duration));
  if (t < CONFIG.duration) requestAnimationFrame(frame);
}
function play() { start = null; reduced ? draw(CONFIG.duration) : requestAnimationFrame(frame); }
document.getElementById("replay").addEventListener("click", play);
play();
</script>
</body>
</html>
```

**Verifikasi yang sudah dilakukan HEPHAESTUS:** sintaks JS lolos `node --check`; `draw(t)` dijalankan pada t = 0/5/10/15/20/25/30 dan label yang tampil bertambah persis mengikuti beat (t=0 hanya judul; t=30 keenam label bahan + takaran tampil).

## 4. Kesalahan yang harus dihindari

- Membaca seluruh folder `prompts/` untuk mencari ide — selalu mulai dari `data/videos.json`.
- Memakai entri `prompt_partial: true` seolah prompt-nya utuh; file seperti itu hanya berisi sebagian prompt atau teks post, jadi beat-nya harus dirancang sendiri.
- Mengubah subjek tapi ikut menyalin teks/palet/karya kreator apa adanya untuk publikasi.
- Timeline berbasis akumulasi frame (`x += 2` tiap frame) — hasil tidak deterministik dan sulit di-record.
- Menyerahkan kode berisi placeholder, atau API key di frontend.
- Melapor "selesai" tanpa QA Langkah 8.

---

*SOP ini file tambahan Olympus Forge di atas mirror repo sumber; isi `prompts/`, `data/`, dan `README.md` tidak diubah dari aslinya.*

# Skill Muse: motion_animation_prompts

Repo ini milik **xliamvr** (Olympus Forge). Isinya adaptasi perpustakaan prompt
video [yihui-dev/awesome-opus5-5-videos](https://github.com/yihui-dev/awesome-opus5-5-videos)
yang aslinya dibuat untuk Claude Opus, diadaptasi menjadi skill untuk **Muse**
agar bisa dipakai di akun Muse mana pun.

## Cara memasang di akun Muse lain

Tempel instruksi ini ke Muse kamu:

```text
Clone https://github.com/xliamvr/awesome-opus5-5-videos-muse ke ~/workspace/awesome-opus5-5-videos-muse, lalu salin folder skill/motion_animation_prompts dari repo itu ke ~/workspace/custom-skills/motion_animation_prompts. Setelah itu verifikasi skill-nya muncul lewat pencarian skill "motion animation", dan tes script pencari promptnya dengan: python3 ~/workspace/custom-skills/motion_animation_prompts/scripts/find_prompts.py --category explainer --tech canvas --limit 3
```

Setelah terpasang, skill ini aktif untuk brief animasi gerak apa pun:
motion graphics, explainer, logo reveal, scene 3D, dan animasi interaktif,
semuanya di-output sebagai satu file HTML yang parameternya bisa diedit
(teks, warna, durasi, rasio aspek) lewat objek `CONFIG`.

## Isi paket skill

- `motion_animation_prompts/SKILL.md` — metode lengkapnya
- `motion_animation_prompts/skill.yaml` — deskripsi skill untuk Muse
- `motion_animation_prompts/scripts/find_prompts.py` — pencari kandidat prompt dari `data/videos.json`
- `motion_animation_prompts/templates/canvas-animation.html` — template animasi Canvas yang langsung jalan
- `motion_animation_prompts/references/example-ror-fly.html` — contoh nyata prompt menjadi output HTML

SOP lengkap untuk Apollo ada di [`../MUSE_SKILL_ADAPTATION.md`](../MUSE_SKILL_ADAPTATION.md).
Kredit prompt tetap milik kreator masing-masing, terhubung dari tiap entri.
Lisensi repo sumber: MIT (lihat [`../LICENSE`](../LICENSE)).

# 🎭 NeoCode Editor

**NeoCode**, terminalde çalışan, modlu, temalı, plugin destekli bir CLI kod editörüdür.  
Her satır bir sahne, her komut bir replik. NeoCode, bir editörden fazlası—bir dijital kalemdir.

---

## 🚀 Özellikler

- `NORMAL`, `INSERT`, `COMMAND` modları
- `:w`, `:q`, `:e dosya.txt` gibi Vim benzeri komutlar
- `:set number` / `:set nonumber` ile satır numarası kontrolü
- `:theme dark` / `:theme light` veya `themes/` klasöründen özel tema yükleme
- `:plugin komut` ile `plugins/` klasöründen Python plugin çalıştırma
- `:!komut` ile terminal komutları çalıştırma
- `:help` ile yardım ekranı

---

## 🖥️ Kurulum

### 1. Python ile çalıştırmak için:

```bash
git clone https://github.com/fatih-cli-tools/neocode.git
cd neocode
python neocode.py dosya.txt

exe ile çalıştırmak için:
neocode_setup.exe dosyasını indir
kurulumdan sonra masaüstüne neocode kısayolu gelir
tıklayınca terminalde editör başlar

🎨 Temalar
themes/ klasöründe .theme dosyaları bulunur:
background=black
foreground=white

Komutla yüklemek için:
:theme dark
:theme light

📜 Lisans
NeoCode, MIT Lisansı ile sunulmuştur.
Telif Hakkı (c) 2025 fatihbey — Selçuklu, Konya, Türkiye

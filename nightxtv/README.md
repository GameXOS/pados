# NIGHTX TV
Owncast ve InfinityFree adresleri aynı kalır. GitHub yalnızca planı doğrular. Bu açık depoya anahtar, özel adres veya kişisel video yüklemeyin.

Termux'ta Python ve FFmpeg gerekir. Mevcut yayın açıkken ikinci yayın başlamaz. Bir sonraki planlı duruşta eski FFmpeg yerine channel.py çalıştırın. Owncast açık kalmalı. Anahtarı gizli istemde girin. Ctrl+C ile durdurun.

plan.json içindeki default boşsa telefondaki Download/NightXTV/playlist.txt kullanılır. Örnek günlük plan (Türkiye saati)

    {"logo":true,"default":[],"daily":{"08:00":["ready/sabah.mp4","ads/ara.mp4"],"18:00":["programs/aksam.mp4"]}}

daily doluysa son başlayan kuşak gece yarısından sonra da geçerlidir. ready, ads ve programs telefondadır. media/klip.mp4 depodan indirilir (50 MB altı kısa klipler). Uyumlu H.264 ve AAC dosyalarını kullanın. Logo tüm videolara sol üstte eklenir. FFmpeg 7.1+ ve yeniden kodlama gerekir. Liste aynı bağlantıda süresiz döner. Plan yaklaşık 120 saniyede bir kontrol edilir. Plan değişirse FFmpeg yeniden bağlanır ve kısa bir kesinti olabilir. FFmpeg kapanırsa 15 saniye sonra tekrar denenir. Owncast ve ngrok açık kalmalıdır.

İsteğe bağlı Actions değişkeni NIGHTX_PUBLIC_URL için herkese açık HTTPS Owncast kök adresini girin. Saatlik kontrol /api/status okur. Kontrol hatası planı engellemez.

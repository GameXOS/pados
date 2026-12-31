# NIGHTX TV
Owncast ve InfinityFree adresleri aynı kalır. GitHub yalnızca planı doğrular. Bu açık depoya anahtar, özel adres veya kişisel video yüklemeyin.

Termux'ta Python ve FFmpeg gerekir. Mevcut yayın açıkken ikinci yayın başlamaz. Bir sonraki planlı duruşta eski FFmpeg yerine channel.py çalıştırın. Owncast açık kalmalı. Anahtarı gizli istemde girin. Ctrl+C ile durdurun.

plan.json içindeki default boşsa telefondaki Download/NightXTV/playlist.txt kullanılır. Örnek günlük plan (Türkiye saati)

    {"logo":true,"default":[],"daily":{"08:00":["ready/sabah.mp4","ads/ara.mp4"],"18:00":["programs/aksam.mp4"]}}

daily doluysa son başlayan kuşak gece yarısından sonra da geçerlidir. ready, ads ve programs telefondadır. media/klip.mp4 depodan indirilir (50 MB altı kısa klipler). Uyumlu H.264 ve AAC dosyalarını kullanın. logo.png için logo seçeneği yeniden kodlama gerektirir. En az 120 saniye arayla liste sonunda başarılı plan kontrol edilir. Liste tekrarında kısa bağlantı kesintisi olabilir. Hata durumunda FFmpeg tekrar denenir. Owncast otomatik başlatılmaz.

İsteğe bağlı Actions değişkeni NIGHTX_PUBLIC_URL için herkese açık HTTPS Owncast kök adresini girin. Saatlik kontrol /api/status okur. Kontrol hatası planı engellemez.

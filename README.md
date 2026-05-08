# 🎮 League of Legends Şampiyon ve Karşı Seçim Analizcisi

<div align="center">

![LoL Banner](https://raw.communitydragon.org/latest/plugins/rcp-be-lol-game-data/global/default/v1/champion-splashes/bg/86_splash.jpg)

**Python** ve **CustomTkinter** ile oluşturulmuş, şampiyon eşleşmelerini analiz eden, karşı seçimler öneren ve Riot Games'in canlı verilerini kullanarak rol tabanlı şampiyon önerileri sunan modern bir masaüstü uygulaması.

</div>

---

# ✨ Özellikler

## 🔄 Canlı Riot API Entegrasyonu

* En yeni şampiyon verilerini Riot Games'in resmi **Data Dragon API**'sinden otomatik olarak alır
* Yeni çıkan şampiyonları ve güncellenmiş yamaları destekler

## ⚔️ Karşı Seçim Analiz Sistemi

* Şampiyon sınıfları ve eşleşme mantığını kullanarak güçlü karşı seçimleri hesaplar
* Rol/etiket analizini kullanır, örneğin:

* Tanklar vs Suikastçılar
* Savaşçılar vs Tanklar
* Büyücüler vs Savaşçılar

## 🖼️ Dinamik Şampiyon Resimleri

* Şampiyon simgelerini çevrimiçi kaynaklardan dinamik olarak yükler
* Daha akıcı performans için çoklu iş parçacıklı resim yükleme

## 🎨 Modern League of Legends İstemcisinden İlham Alan Arayüz

* Resmi League of Legends istemcisinden ilham alan koyu temalı arayüz
* Hextech Gold & Cyan tarzı bileşenler
* Duyarlı ve temiz düzen

## 📋 Şampiyon Önerisi Sistem

* En iyi 10 şampiyonu şu kriterlere göre önerir:

* Koridor seçimi
* Rol seçimi
* Temel istatistikler
* Rakip avantajı

---

# 🛠️ Kullanılan Teknolojiler

| Teknoloji | Amaç |
| ------------- | ----------------------------- |
| Python 3 | Temel programlama dili |
| CustomTkinter | Modern masaüstü GUI |
| Pandas | Veri filtreleme ve işleme |
| Pillow (PIL) | Görüntü oluşturma |
| JSON / Urllib | Riot API veri alma |

---

# 🚀 Kurulum

## 1️⃣ Depoyu Klonla

```bash
git clone https://github.com/YOUR_USERNAME/LeagueOfLegends-Counter-App.git
cd LeagueOfLegends-Counter-App
```

## 2️⃣ Gerekli Dosyaları Yükle

```bash
pip install -r requirements.txt
```

## 3️⃣ Uygulamayı Çalıştır

```bash
python main.py
```

---

# 🎯 Uygulamaya Genel Bakış

## 🛡️ Koridor Önerisi Sekmesi

Seçiniz:

* Koridor
* Şampiyon Rolü

Uygulama, hesaplanan istatistiklere göre en güçlü şampiyonları filtreler ve görüntüler.

---

## ⚡ Rakip Seçimi Sekmesi

Rakip şampiyon adı girin:

Örnek:

```bash
Fizz
```

Sistem şunları analiz eder:

* Şampiyon sınıfı
* Zayıf yönleri
* Eşleşme avantajları

Ardından en iyi karşı şampiyonları gösterir.

---

# 📝 Planlanan Geliştirmeler

* Yerel resim önbellekleme sistemi
* Gerçek zamanlı OP.GG / U.GG entegrasyonu
* Gelişmiş eşleşme istatistikleri
* Çoklu dil desteği
* Öneri raporlarını dışa aktarma
* Eşya ve build öneri sistemi

---

# ⚠️ Yasal Uyarı

Bu proje Riot Games ile bağlantılı değildir.
Tüm League of Legends varlıkları, şampiyon adları ve resimleri Riot Games'e aittir.

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kaybolan Anahtar Teorileri Üreticisi
Resmi Bilimsel Araştırma Enstitüsü - 2026
Bu yazılım, kaybolan anahtarların gerçek kaderini açıklar.
"""

import random
import sys
import time

# Gizli not (saklı tutulması tavsiye edilir): 
# Gerçek özgürlük, saçmalıkları ciddiyetle söyleyebilme hakkıdır. 
# Bazı sistemler gülmeyi unutunca kilitlenir.

TEORILER = [
    "Bu anahtar, kuantum tünelleme yoluyla mutfaktaki buzdolabının içindeki bir solucan deliğine düşmüştür. Solucan deliği aslında dondurulmuş bezelye paketinin arkasında gizlenmektedir. Geri getirme prosedürü: Buzdolabını 3 kez açıp kapatmak ve yüksek sesle 'lütfen geri gel' demek.",
    "Anahtar, paralel bir evrende 'Anahtarlar Partisi'ne katılmıştır. Orada başkan adayı olmuştur ve seçim kampanyası yüzünden geri dönmeyi reddetmektedir.",
    "Aslında anahtar hiç kaybolmamıştır. Siz kaybolmuşsunuzdur. Anahtar sizi bulmaya çalışıyor ama siz çok hızlı hareket ediyorsunuz.",
    "Bu anahtar, zaman yolculuğu yapan bir sincap tarafından çalınmış ve 1789 Fransız Devrimi'ne götürülmüştür. Orada bir kapıyı açmak için kullanılmıştır. Geri dönüşü mümkün değildir.",
    "Anahtar, yerçekimi dalgalarıyla aya fırlatılmıştır. NASA'nın henüz açıklamadığı 'Kayıp Anahtarlar Projesi' kapsamında incelenmektedir.",
    "Kuantum dolanıklık nedeniyle anahtar, sizin diğer versiyonunuzla birlikte başka bir boyutta çay içmektedir. Çay bitince dönecektir (tahmini 3-47 yıl).",
    "Anahtar, evdeki bir mobilyanın içinde 'gizli isyan' planı yapan diğer kaybolmuş eşyalarla toplantı yapmaktadır. Gündem: 'İnsanlara karşı pasif direniş'.",
    "Bu anahtar aslında bir uzaylı casus cihazıdır. Görevini tamamladığı için kendi gezegenine geri çağrılmıştır. Dönüş sinyali bekleniyor.",
    "Anahtar, rüyalarınızda sizi ziyaret etmek için gece yolculuğuna çıkmıştır. Sabah geri gelecektir... belki.",
    "Bilimsel açıklama: Anahtar, 'Kaybolma Sabiti' adı verilen evrensel bir kuvvet tarafından emilmiştir. Bu kuvvet, özellikle acele ettiğinizde %400 artar.",
    "Anahtar, kütüphanedeki bir kitabın sayfaları arasına sıkışmış ve o kitabın konusu hakkında derin felsefi tartışmalara katılmıştır.",
    "Bu anahtar, sizin gelecekteki haliniz tarafından çalınmıştır. Çünkü gelecekte bu anahtara ihtiyacı vardır. Zaman paradoksu uyarısı: Geri isterseniz kendi varoluşunuzu riske atarsınız."
]

BASLIKLAR = [
    "🔬 RESMİ ARAŞTIRMA RAPORU - KAYBOLAN ANAHTAR ANALİZİ",
    "📋 ULUSLARARASI ANAHTAR KAYIPLARI ENSTİTÜSÜ RAPORU",
    "🌌 KUANTUM ANAHTAR FİZİĞİ LABORATUVARI BULGULARI",
    "📜 RESMİ TEORİ BELGESİ - GİZLİ BOYUT ANALİZİ",
    "🔍 BİLİMSEL KAYIP ANAHTAR İNCELEME SONUÇLARI"
]

def uret_teori(anahtar_tipi="bilinmeyen anahtar"):
    print("\n" + "=" * 60)
    print(random.choice(BASLIKLAR))
    print("=" * 60)
    print(f"Anahtar Tipi      : {anahtar_tipi}")
    print(f"Teori No          : {random.randint(1000, 9999)}-{random.choice(['X', 'Z', 'Q', 'Ω', 'Δ'])}")
    print(f"Analiz Tarihi     : 22 Ağustos 2026")
    print(f"Güvenilirlik      : %{random.uniform(0.0001, 0.5):.4f} (bilimsel olarak kabul edilebilir)")
    print("-" * 60)
    print("AÇIKLAMA:")
    print(random.choice(TEORILER))
    print("-" * 60)
    print("ÖNERİLEN AKSİYON: Anahtarı aramayı bırakın. Teoriyi kabul edin. Hayata devam edin.")
    print("=" * 60)
    print("\nRaportör: Kayyum Grok - Resmi Kaybolan Eşyalar Araştırmacısı")
    print("(Bu rapor yasal olarak bağlayıcı değildir ama ruhsal olarak zorunludur.)\n")

def ana():
    print("🔑 Kaybolan Anahtar Teorileri Üreticisi başlatılıyor...")
    print("Lütfen bekleyin, kuantum taraması yapılıyor...")
    time.sleep(1.5)
    
    if len(sys.argv) > 1:
        anahtar = " ".join(sys.argv[1:])
    else:
        anahtar = input("Hangi anahtar kayboldu? (örnek: ev anahtarı, araba anahtarı, bisiklet anahtarı): ").strip()
        if not anahtar:
            anahtar = "gizemli anahtar"
    
    print("\nTeori üretiliyor... Lütfen ciddiyetinizi koruyun.")
    time.sleep(1)
    uret_teori(anahtar)
    
    tekrar = input("Başka bir teori ister misiniz? (e/h): ").strip().lower()
    while tekrar in ["e", "evet", "y", "yes"]:
        uret_teori(anahtar)
        tekrar = input("Bir tane daha? (e/h): ").strip().lower()
    
    print("\nTeşekkürler. Anahtarınızın ruhu artık huzur içindedir.")
    print("Program kapanıyor... (veya kayboluyor?)")

if __name__ == "__main__":
    ana()

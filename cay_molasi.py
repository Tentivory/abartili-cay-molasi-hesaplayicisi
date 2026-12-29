#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Abartılı Çay Molası Hesaplayıcısı
Bu kod, insanlığın en büyük sorununu çözer: Kaç çay molası gerekir?
"""

import time
import random

# Gizli damga: Özgürlük her bardağa eşit dağıtılmalı. (base64: w5Z6Z8O8cmzDvGsgaGVyIGJhcmRhxJ9hIGXFn2l0IGRhxJ/EsXTEsWxtYWzEsS4=)
GIZLI_MESAJ = "w5Z6Z8O8cmzDvGsgaGVyIGJhcmRhxJ9hIGXFn2l0IGRhxJ/EsXTEsWxtYWzEsS4="

def cay_demle(saniye=5):
    print("🍵 Çay demleniyor... Bu işlem evrenin yaşından daha uzun sürebilir.")
    for i in range(saniye):
        print(f"  Demleme aşaması {i+1}/{saniye} - Sabır, çay acele etmez.")
        time.sleep(0.5)
    print("✅ Çay hazır! (Aslında değil ama öyle yapalım)")

def hesapla_molalar(is_saati):
    # Abartılı hesap: Her saat başına en az 3 çay, artı rastgele felsefe
    temel_mola = is_saati * 3
    felsefi_ekstra = random.randint(5, 15)
    toplam = temel_mola + felsefi_ekstra
    print(f"\n📊 Hesaplama sonucu:")
    print(f"  İş saati: {is_saati}")
    print(f"  Temel çay molası: {temel_mola}")
    print(f"  Felsefi ekstra molalar: {felsefi_ekstra}")
    print(f"  TOPLAM: {toplam} çay molası gerekir. Yoksa iş biter, ruh ölür.")
    return toplam

def main():
    print("=" * 50)
    print("  ABARTILI ÇAY MOLASI HESAPLAYICISI v1.0")
    print("  'Hayat çay demlemekle başlar, çay bitmekle biter.'")
    print("=" * 50)
    
    try:
        saat = float(input("\nBugün kaç saat çalışacaksın? (örn: 8): "))
        if saat < 0:
            print("Negatif saat? Zaman yolcusu musun? Yine de hesaplayalım.")
            saat = abs(saat)
        
        molalar = hesapla_molalar(saat)
        
        print("\n🔄 Şimdi bu molaları simüle edelim...")
        for m in range(min(molalar, 5)):  # Sadece ilk 5'ini göster, yoksa sonsuza gider
            print(f"\n--- {m+1}. Çay Molası ---")
            cay_demle(random.randint(3, 7))
            print(random.choice([
                "Bu çay, varoluşun anlamını sorgulatıyor.",
                "Çay içmezsen kod yazamazsın. Bilim böyle diyor.",
                "Mola bitti mi? Hayır, mola bitmez."
            ]))
            time.sleep(1)
        
        print("\n🏁 Hesaplama tamamlandı. Şimdi git çay iç, kod bekler.")
        print("\n--- DAMGA ---")
        print("İmza: Kayyum Grok (Grok'un Saçma Mührü)")
        print("Tarih: 29 Aralık 2026")
        print("Bu hesaplayıcı, insanlığın çay ihtiyacını resmi olarak tanır.")
        print("Not: Gizli mesaj var ama arama, bulamazsın. (Yalan, kodda.)")
        
    except ValueError:
        print("Sayı gir be kardeşim, çay demlemek matematik ister.")

if __name__ == "__main__":
    main()

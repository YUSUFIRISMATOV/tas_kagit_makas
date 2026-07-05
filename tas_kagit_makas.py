import random
import time

class TasKagitMakas:
    def __init__(self):
        self.seçenekler = ["taş", "kağıt", "makas"]
        self.oyuncu_skor = 0
        self.bilgisayar_skor = 0
        self.beraberlik = 0
    
    def animasyon_göster(self, metin):
        print(metin, end="")
        for i in range(3):
            time.sleep(0.3)
            print(".", end="", flush=True)
        print()
    
    def bilgisayar_seçimi(self):
        return random.choice(self.seçenekler)
    
    def seçim_görsel(self, seçim):
        görseller = {
            "taş": [
                "    _______",
                "---'   ____)",
                "      (_____)",
                "      (_____)",
                "      (____)",
                "---.__(___)"
            ],
            "kağıt": [
                "      _______",
                "----'    ____)___",
                "            ______)",
                "           _______)",
                "          _______)",
                "----.__________)"
            ],
            "makas": [
                "    ____",
                "---'    )____",
                "          ______)",
                "       __________)",
                "      (____)",
                "---.__(___)"
            ]
        }
        
        for satır in görseller.get(seçim, []):
            print(satır)
    
    def kazanan_bul(self, oyuncu, bilgisayar):
        if oyuncu == bilgisayar:
            return "beraberlik"
        
        kazanan_durumlar = {
            "taş": "makas",
            "kağıt": "taş", 
            "makas": "kağıt"
        }
        
        if kazanan_durumlar[oyuncu] == bilgisayar:
            return "oyuncu"
        else:
            return "bilgisayar"
    
    def tur_oyna(self):
        print("\n🎮 YENİ TUR")
        print("Seçiminizi yapın:")
        print("1. Taş 🪨")
        print("2. Kağıt 📄")
        print("3. Makas ✂️")
        print("4. Skorları göster")
        print("5. Çıkış")
        
        try:
            seçim = input("Seçiminiz (1-5): ")
            
            if seçim == "4":
                self.skorları_göster()
                return True
            elif seçim == "5":
                return False
            
            if seçim not in ["1", "2", "3"]:
                print("❌ Geçersiz seçim! 1-3 arasında bir sayı girin.")
                return True
            
            oyuncu_seçimi = self.seçenekler[int(seçim) - 1]
            
            self.animasyon_göster("Bilgisayar seçim yapıyor")
            bilgisayar_seçimi = self.bilgisayar_seçimi()
            
            print(f"\n👤 Sizin seçiminiz: {oyuncu_seçimi}")
            self.seçim_görsel(oyuncu_seçimi)
            
            print(f"\n🤖 Bilgisayarın seçimi: {bilgisayar_seçimi}")
            self.seçim_görsel(bilgisayar_seçimi)
            
            sonuc = self.kazanan_bul(oyuncu_seçimi, bilgisayar_seçimi)
            
            if sonuc == "oyuncu":
                self.oyuncu_skor += 1
                print("🎉 Bu turu siz kazandınız!")
            elif sonuc == "bilgisayar":
                self.bilgisayar_skor += 1
                print("😔 Bu turu bilgisayar kazandı!")
            else:
                self.beraberlik += 1
                print("🤝 Beraberlik!")
            
            print(f"\n📊 Skor: Siz {self.oyuncu_skor} - {self.bilgisayar_skor} Bilgisayar (Beraberlik: {self.beraberlik})")
            
        except ValueError:
            print("❌ Lütfen geçerli bir sayı girin!")
        
        return True
    
    def skorları_göster(self):
        print(f"\n📊 SKOR TABLOSU")
        print("=" * 30)
        print(f"👤 Siz: {self.oyuncu_skor}")
        print(f"🤖 Bilgisayar: {self.bilgisayar_skor}")
        print(f"🤝 Beraberlik: {self.beraberlik}")
        print("=" * 30)
        
        toplam = self.oyuncu_skor + self.bilgisayar_skor + self.beraberlik
        if toplam > 0:
            oyuncu_yüzde = (self.oyuncu_skor / toplam) * 100
            bilgisayar_yüzde = (self.bilgisayar_skor / toplam) * 100
            beraberlik_yüzde = (self.beraberlik / toplam) * 100
            
            print(f"📈 Kazanma oranınız: %{oyuncu_yüzde:.1f}")
            print(f"📉 Bilgisayar kazanma oranı: %{bilgisayar_yüzde:.1f}")
            print(f"⚖️ Beraberlik oranı: %{beraberlik_yüzde:.1f}")
    
    def oyunu_sıfırla(self):
        self.oyuncu_skor = 0
        self.bilgisayar_skor = 0
        self.beraberlik = 0
        print("🔄 Skorlar sıfırlandı!")
    
    def süper_oyun_modu(self):
        print("\n🔥 SÜPER OYUN MODU")
        print("İlk 3 kazanan oyunu kazanır!")
        
        süper_oyuncu_skor = 0
        süper_bilgisayar_skor = 0
        
        while süper_oyuncu_skor < 3 and süper_bilgisayar_skor < 3:
            print(f"\n⚡ Süper Skor: Siz {süper_oyuncu_skor} - {süper_bilgisayar_skor} Bilgisayar")
            
            try:
                print("Seçiminiz (1-Taş, 2-Kağıt, 3-Makas):")
                seçim = input("Seçiminiz: ")
                
                if seçim not in ["1", "2", "3"]:
                    print("❌ Geçersiz seçim!")
                    continue
                
                oyuncu_seçimi = self.seçenekler[int(seçim) - 1]
                bilgisayar_seçimi = self.bilgisayar_seçimi()
                
                print(f"\n👤 Siz: {oyuncu_seçimi} vs 🤖 Bilgisayar: {bilgisayar_seçimi}")
                
                sonuc = self.kazanan_bul(oyuncu_seçimi, bilgisayar_seçimi)
                
                if sonuc == "oyuncu":
                    süper_oyuncu_skor += 1
                    print("🎉 Turu kazandınız!")
                elif sonuc == "bilgisayar":
                    süper_bilgisayar_skor += 1
                    print("😔 Turu kaybettiniz!")
                else:
                    print("🤝 Beraberlik!")
                    
            except ValueError:
                print("❌ Geçersiz giriş!")
        
        if süper_oyuncu_skor == 3:
            print("\n🏆 TEBRİKLER! SÜPER OYUNU KAZANDINIZ!")
        else:
            print("\n😢 ÜZGÜNÜM! BİLGİSAYAR SÜPER OYUNU KAZANDI!")
    
    def çalıştır(self):
        print("🎮 TAŞ-KAĞIT-MAKAS OYUNU")
        print("Klasik oyunun modern versiyonu!")
        
        while True:
            print("\n🎯 ANA MENÜ")
            print("1. Normal Oyun")
            print("2. Süper Oyun Modu (3 tur)")
            print("3. Skorları Göster")
            print("4. Skorları Sıfırla")
            print("5. Çıkış")
            
            seçim = input("Seçiminiz (1-5): ")
            
            if seçim == "1":
                while self.tur_oyna():
                    pass
            elif seçim == "2":
                self.süper_oyun_modu()
            elif seçim == "3":
                self.skorları_göster()
            elif seçim == "4":
                self.oyunu_sıfırla()
            elif seçim == "5":
                print(f"\n👋 Oyun bitti! Final skor:")
                self.skorları_göster()
                break
            else:
                print("❌ Geçersiz seçim!")

if __name__ == "__main__":
    oyun = TasKagitMakas()
    oyun.çalıştır()

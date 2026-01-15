from src.domain.exceptions import InvalidAmountError, InsufficientFundsError


class CLI:
    def __init__(self, service):
        self._service = service

    def run(self):
        while True:
            self.print_menu()
            print("Yapmak istediğiniz işlemi seçiniz")
            kullanici_Secimi = input().strip()

            if kullanici_Secimi == "1":
                self.get_mevcutBakiye()

            elif kullanici_Secimi == "2":
                self.paraCekme()

            elif kullanici_Secimi == "3":
                self.paraYatırma()

            elif kullanici_Secimi == "4":
                print("çıkış yapılıyor.")
                break

            else:
                print("lütfen geçerli bir işlem giriniz.")

    def print_menu(self):
        print("\n1- Bakiye Sorgula")
        print("2- Para Çekme")
        print("3- Para Yatırma")
        print("4- Çıkış")

    def get_mevcutBakiye(self):
        bakiye = self._service.get_mevcutBakiye()
        print(f"Mevcut bakiyeniz: {bakiye:.2f}")

    def _tutarOku(self, mesaj):
        print(mesaj)
        tutarStr = input().strip().replace(",", ".")
        try:
            return float(tutarStr)
        except ValueError:
            print("Geçersiz tutar formatı. Örn: 100 veya 100.50")
            return None

    def paraCekme(self):
        cekilecekTutar = self._tutarOku("çekilecek Tutarı giriniz:")

        if cekilecekTutar is None:
            return

        try:
            self._service.paraCekme(cekilecekTutar)
            print("Para çekme başarılı.")
            self.get_mevcutBakiye()

        except InvalidAmountError as e:
            print(f"Hata: {e}")

        except InsufficientFundsError as e:
            print(f"Hata: {e}")

    def paraYatırma(self):
        yatırılacakTutar = self._tutarOku("Yatırılacak tutarı giriniz:")

        if yatırılacakTutar is None:
            return

        try:
            self._service.paraYatırma(yatırılacakTutar)
            print("Para yatırma başarılı.")
            self.get_mevcutBakiye()

        except InvalidAmountError as e:
            print(f"Hata: {e}")

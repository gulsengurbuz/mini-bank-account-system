from src.domain.exceptions import *
class Account(object):
    def __init__(self):
        self._bakiye = 0
class Account:
    def __init__(self, baslangic_bakiye = 0):
        if baslangic_bakiye < 0 :
            raise InvalidAmountError("Başlangıç bakiyesi negatif olamaz.")
        self._bakiye = float(baslangic_bakiye)

    def paraYatırma(self, tutar):
        if tutar <= 0 :
            raise InvalidAmountError("Yatırılacak tutar 0'dan büyük olmalıdır.")
        self._bakiye += float(tutar)

    def paraCekme(self,tutar:float):
        if tutar <= 0 :
            raise InvalidAmountError("Çekilecek tutar 0'dan büyük olmalıdır.")
        if tutar > self._bakiye :
            raise InsufficientFundsError("yetersiz bakiye")

        self._bakiye -= float(tutar)

    def get_mevcutBakiye(self):
        return self._bakiye
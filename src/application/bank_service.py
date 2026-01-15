from src.domain.account import Account

class bankService:
    def __init__(self):
      self._account = Account()

    def paraYatırma(self,tutar):
     self._account.paraYatırma(tutar)
    def paraCekme(self,tutar):
     self._account.paraCekme(tutar)
    def get_mevcutBakiye(self):
      return self._account.get_mevcutBakiye()
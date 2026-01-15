class InvalidAmountError(Exception):
    """Tutar 0 veya negatif olduğunda fırlatılır."""
    pass


class InsufficientFundsError(Exception):
    """Çekilmek istenen tutar bakiyeden büyük olduğunda fırlatılır."""
    pass

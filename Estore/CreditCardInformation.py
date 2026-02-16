class CreditCardInformation:

    def __init__(self, credit_card_number: int, credit_card_name: str, cvv: int, card_expiry_month: int, card_expiry_year: int, card_type: CardType):
        self.credit_card_number = credit_card_number
        self.credit_card_name = credit_card_name
        self.cvv = cvv
        self.card_expiry_month = card_expiry_month
        self.card_expiry_year = card_expiry_year
        self.card_type = card_type



class bank_account():
    def __init__(self,Account_number:int,account_holders_name:str,Deposition_Amount:int,Balance:int):
        self.Account_number = Account_number
        self.account_holder_name = account_holders_name
        self.Deposition_Amount = Deposition_Amount
        self.Balance = Balance
    def deposition(self,Deposition_Amount):    
        if Deposition_Amount <= 0:
            raise ValueError("CANNOT WITHDRAW NEGATIVE OR 0 INR")
        else:
            self.Balance = self.Balance + Deposition_Amount
    
    def withdraw(self,):
        ...
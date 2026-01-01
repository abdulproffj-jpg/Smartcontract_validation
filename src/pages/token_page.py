class TokenPage:
    def __init__(self, contract, web3):
        self.contract = contract
        self.web3 = web3

    def balance_of(self, account):
        return self.contract.functions.balanceOf(account).call()

    def transfer(self, sender, recipient, amount):
        tx = self.contract.functions.transfer(recipient, amount).transact({"from": sender})
        return self.web3.eth.wait_for_transaction_receipt(tx)

    def withdraw(self, sender, amount):
        tx = self.contract.functions.withdraw(amount).transact({"from": sender})
        return self.web3.eth.wait_for_transaction_receipt(tx)

    def approve(self, owner, spender, amount):
        tx = self.contract.functions.approve(spender, amount).transact({"from": owner})
        return self.web3.eth.wait_for_transaction_receipt(tx)

    def allowance(self, owner, spender):
        return self.contract.functions.allowance(owner, spender).call()

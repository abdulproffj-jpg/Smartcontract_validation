from pathlib import Path
import json
from web3 import Web3

class Deployer:
    def __init__(self, web3: Web3, contract_name="MyToken", contract_file="MyToken.sol"):
        self.web3 = web3
        build_path = Path(f"artifacts/contracts/{contract_file}/{contract_name}.json")
        contract_json = json.loads(build_path.read_text())
        self.abi = contract_json["abi"]
        self.bytecode = contract_json["bytecode"]

    def deploy(self, constructor_args=None, from_account=None):
        Contract = self.web3.eth.contract(abi=self.abi, bytecode=self.bytecode)
        tx_hash = Contract.constructor(*(constructor_args or [])).transact({"from": from_account})
        tx_receipt = self.web3.eth.wait_for_transaction_receipt(tx_hash)
        return self.web3.eth.contract(address=tx_receipt.contractAddress, abi=self.abi)

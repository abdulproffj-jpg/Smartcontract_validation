import allure
import pytest

@allure.feature("ERC20 Token")
@allure.story("Transfer functionality")
@allure.title("Negative Test Case: Transfer More Than Balance")
def testcase_transfer_negative(token, accounts):
    sender = accounts[0]
    recipient = accounts[1]
    transfer_amount = token.balance_of(sender) + 1000

    html_table = f"""
    <table border="1" style="border-collapse: collapse; width: 95%;">
      <tr><th>Sender</th><th>Receiver</th><th>Attempted Amount</th><th>Expected Result</th></tr>
      <tr><td>{sender}</td><td>{recipient}</td><td>{transfer_amount}</td><td>Failure</td></tr>
    </table>
    """
    allure.attach(html_table, name="Negative Transfer Details", attachment_type=allure.attachment_type.HTML)

    with pytest.raises(Exception):
        token.transfer(sender, recipient, transfer_amount)

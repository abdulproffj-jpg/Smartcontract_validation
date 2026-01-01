import allure

@allure.feature("ERC20 Token")
@allure.story("Transfer functionality")
@allure.title("Test Case 1: Transfer Tokens")
def testcase1_transfer(token, accounts):
    sender = accounts[0]
    recipient = accounts[1]
    transfer_amount = 100

    initial_sender_balance = token.balance_of(sender)
    initial_recipient_balance = token.balance_of(recipient)

    receipt = token.transfer(sender, recipient, transfer_amount)

    final_sender_balance = token.balance_of(sender)
    final_recipient_balance = token.balance_of(recipient)

    tx_status = receipt.status

    html_table = f"""
    <table border="1" style="border-collapse: collapse; width: 95%;">
      <tr>
        <th>Sender</th><th>Receiver</th><th>Sender Balance (Before)</th>
        <th>Transfer Amount</th><th>Receiver Balance (Before)</th>
        <th>Sender Balance (After)</th><th>Receiver Balance (After)</th>
        <th>Status</th><th>Tx Hash</th>
      </tr>
      <tr>
        <td>{sender}</td><td>{recipient}</td><td>{initial_sender_balance}</td>
        <td>{transfer_amount}</td><td>{initial_recipient_balance}</td>
        <td>{final_sender_balance}</td><td>{final_recipient_balance}</td>
        <td>{"Success" if tx_status == 1 else "Failed"}</td>
        <td>{receipt.transactionHash.hex()}</td>
      </tr>
    </table>
    """
    allure.attach(html_table, name="Transfer Details", attachment_type=allure.attachment_type.HTML)

    assert final_sender_balance == initial_sender_balance - transfer_amount
    assert final_recipient_balance == initial_recipient_balance + transfer_amount

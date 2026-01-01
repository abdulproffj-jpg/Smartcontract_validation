import allure

@allure.feature("ERC20 Token")
@allure.story("Withdrawal functionality")
@allure.title("Test Case 2: Withdrawal Tokens")
def testcase2_withdrawal(token, accounts):
    user = accounts[0]
    withdraw_amount = 50

    initial_balance = token.balance_of(user)
    receipt = token.withdraw(user, withdraw_amount)
    final_balance = token.balance_of(user)
    tx_status = receipt.status

    html_table = f"""
    <table border="1" style="border-collapse: collapse; width: 95%;">
      <tr>
        <th>User</th><th>Initial Balance</th><th>Withdraw Amount</th>
        <th>Final Balance</th><th>Status</th><th>Tx Hash</th>
      </tr>
      <tr>
        <td>{user}</td><td>{initial_balance}</td><td>{withdraw_amount}</td>
        <td>{final_balance}</td><td>{"Success" if tx_status == 1 else "Failed"}</td>
        <td>{receipt.transactionHash.hex()}</td>
      </tr>
    </table>
    """
    allure.attach(html_table, name="Withdrawal Details", attachment_type=allure.attachment_type.HTML)

    assert final_balance == initial_balance - withdraw_amount

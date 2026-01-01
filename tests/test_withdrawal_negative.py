import allure
import pytest

@allure.feature("ERC20 Token")
@allure.story("Withdrawal functionality")
@allure.title("Negative Test Case: Withdraw More Than Balance")
def testcase_withdraw_negative(token, accounts):
    user = accounts[0]
    withdraw_amount = token.balance_of(user) + 500

    html_table = f"""
    <table border="1" style="border-collapse: collapse; width: 95%;">
      <tr><th>User</th><th>Attempted Withdraw</th><th>Expected Result</th></tr>
      <tr><td>{user}</td><td>{withdraw_amount}</td><td>Failure</td></tr>
    </table>
    """
    allure.attach(html_table, name="Negative Withdraw Details", attachment_type=allure.attachment_type.HTML)

    with pytest.raises(Exception):
        token.withdraw(user, withdraw_amount)

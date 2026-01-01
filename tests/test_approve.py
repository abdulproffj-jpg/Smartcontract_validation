import allure

@allure.feature("ERC20 Token")
@allure.story("Approve functionality")
@allure.title("Test Case 3: Approve Tokens")
def testcase3_approve(token, accounts):
    owner = accounts[0]
    spender = accounts[1]
    approve_amount = 200

    initial_allowance = token.allowance(owner, spender)
    receipt = token.approve(owner, spender, approve_amount)
    final_allowance = token.allowance(owner, spender)
    tx_status = receipt.status

    html_table = f"""
    <table border="1" style="border-collapse: collapse; width: 95%;">
      <tr>
        <th>Owner</th><th>Spender</th><th>Initial Allowance</th>
        <th>Approved Amount</th><th>Final Allowance</th>
        <th>Status</th><th>Tx Hash</th>
      </tr>
      <tr>
        <td>{owner}</td><td>{spender}</td><td>{initial_allowance}</td>
        <td>{approve_amount}</td><td>{final_allowance}</td>
        <td>{"Success" if tx_status == 1 else "Failed"}</td>
        <td>{receipt.transactionHash.hex()}</td>
      </tr>
    </table>
    """
    allure.attach(html_table, name="Approve Details", attachment_type=allure.attachment_type.HTML)

    assert final_allowance == approve_amount

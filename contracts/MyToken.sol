// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import "@openzeppelin/contracts/token/ERC20/ERC20.sol";

contract MyToken is ERC20 {
    constructor(uint256 initialSupply) ERC20("MyToken", "MTK") {
        _mint(msg.sender, initialSupply);
    }

    // Withdraw = burn tokens from caller
    function withdraw(uint256 amount) public {
        require(balanceOf(msg.sender) >= amount, "Not enough balance");
        _burn(msg.sender, amount);
    }
}

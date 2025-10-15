const { ethers } = require("hardhat");

async function main() {
    console.log("🚀 Deploying AuraExecutor to Mumbai Testnet...");
    
    const AuraExecutor = await ethers.getContractFactory("AuraExecutor");
    const auraExecutor = await AuraExecutor.deploy(
        "0x88757f2f99175387aB4C6a4b3067c77A695b0349" // Aave LendingPoolAddressesProvider Mumbai
    );
    
    await auraExecutor.deployed();
    
    console.log("✅ AuraExecutor deployed to:", auraExecutor.address);
    console.log("📋 Update your .env file with:");
    console.log(`CONTRACT_ADDRESS=${auraExecutor.address}`);
}

main().catch((error) => {
    console.error(error);
    process.exitCode = 1;
});

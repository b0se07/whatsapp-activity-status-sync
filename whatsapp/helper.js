const { Client, LocalAuth } = require("whatsapp-web.js");
const qrcode = require("qrcode-terminal");

const { handleCommand } = require("./commands");

// Just A Message To Notify
console.log("Helper started...");

// Create Client Object
const path = require("path");

const client = new Client({
    authStrategy: new LocalAuth({
        dataPath: path.join(__dirname, "session"),
        clientId : "main"
    })
});

// Generate QR
client.on("qr", (qr) => {
    console.log("QR");
    qrcode.generate(qr, {small : true});
});

// Print Ready When Initialized
client.on("ready", () => {
    console.log("READY");
    // console.log(client.info);
});

client.initialize();

// Command Handler
process.stdin.on("data", async (data) => {

    const message = JSON.parse(data.toString());

    await handleCommand(client, message);
})

// Shut Down Node On Quitting
process.on("SIGINT", async () => {
    console.log("Shutting down...");

    await client.destroy();

    process.exit(0);
});
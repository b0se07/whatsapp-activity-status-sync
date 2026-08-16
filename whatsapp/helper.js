const { Client, LocalAuth } = require("whatsapp-web.js");
const qrcode = require("qrcode-terminal");

const { handleCommand } = require("./commands");

// Just A Message To Notify
console.log("Starting Server");

// Create Client Object
const path = require("path");
const { error } = require("console");
const { isMarkedAsUntransferable } = require("worker_threads");

const client = new Client({
    authStrategy: new LocalAuth({
        dataPath: path.join(__dirname, "session"),
        clientId : "main"
    }),
    puppeteer: {
        headless: true
    }
});

// Generate QR To Login
client.on("qr", (qr) => {
    console.log("QR");
    qrcode.generate(qr, {small : true});
});

// If Ready -- Runs After Init, Auth 
let isReady = false;
client.on("ready", () => {
    isReady = true;
    console.log("READY");
    // console.log(client.info);
});

// Authentication
client.on("authenticated", () => {
    console.log("AUTHENTICATED");

    setTimeout(() => {
        if (!isReady) {
            console.log("READY_TIMEOUT");
        }
    }, 5000);
})
// Failed Authentication
client.on("auth_failure", (message) => {
    console.log("AUTH_FAILED: ", message);
});

// Page Loading Data
// client.on("loading_screen", (percent, message) => {
//     console.log(`LOADING: ${percent}% - ${message}`);
// })

// Disconnected
client.on("disconnected", (reason) => {
    console.log("DISCONNECTED: ", reason);
});

// Start Initialize 
client.initialize()
    .then(() => {
        console.log("INIT_DONE");
    })
    .catch((error) => {
        console.log("INIT_FAILED: ", error.message);
    })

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
// For WhatsApp Web.js
const { Client, LocalAuth } = require("whatsapp-web.js");
const qrcode = require("qrcode-terminal");

// Other Modules
const fs = require('fs');

// For "./command" Modules
const { handleCommand } = require("./commands");

// Create Client Object
const path = require("path");
const { error } = require("console");
const { isMarkedAsUntransferable } = require("worker_threads");

// Data Path
const dataPath = "./client_data/session_data";

// Function To Create Client --headless : true/false
let client;
function createClient(headless = true) {
    client = new Client({
        authStrategy: new LocalAuth({
            dataPath: dataPath
        }),
        puppeteer: {
            headless: headless
        }
    });
}
// Start Client Funton --headless : true/false
// Restart Client --headless : true/false
async function restartClient(headless) {
    console.log("Restarting Client...");
    createClient(headless);   
}

// Just A Message To Notify
console.log("Starting Server...");

// Create Client Object
const sessionExists =  fs.existsSync(path.join(dataPath, 'session'));
createClient(sessionExists);

// Start Client, Initialize 

client.initialize()
    .then(() => {
        console.log("INIT_DONE");
    })
    .catch((error) => {
        console.log("INIT_FAILED: ", error.message);
    })

// Check If Logged In
client.on("qr", () => {
    // Restart Client With headless : false
    restartClient(false);
});

// Generate QR To Login
client.on("qr", (qr) => {
    console.log("LOGIN QR");
    qrcode.generate(qr, { small: true });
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
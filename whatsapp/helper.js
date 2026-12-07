/*
TO-DO : fix when login after new update, the pop up
*/

// For WhatsApp Web.js
const { Client, LocalAuth } = require("whatsapp-web.js");
const qrcode = require("qrcode-terminal");

// For Pupeeteer

// Other Modules
const fs = require('fs');

// For "./command" Modules
const { handleCommand } = require("./commands");

const path = require("path");
const { error } = require("console");
const { isMarkedAsUntransferable } = require("worker_threads");

// Data Path
const dataPath = "./client_data/session_data";

// Function To Create Client --headless : true/false
let client;
let currentlyHeadless;

function createClient(headless) {
    // Clear Previous Tabs --fixes about:blank and other tabs
    const sessionsDir = path.join(dataPath, "session", "Default", "Sessions");
    fs.rmSync(sessionsDir, { recursive: true, force: true });

    currentlyHeadless = headless;
    client = new Client({
        authStrategy: new LocalAuth({
            dataPath: dataPath
        }),
        puppeteer: {
            headless: headless,
            args: ['--no-first-run', '--disable-session-crashed-bubble', '--hide-crash-restore-bubble']
        }
    });
}

// Start Client Funton --headless : true/false
let isReady = false;
async function startClient(headless = true) {
    createClient(headless);

    // Start Client, Initialize 
    client.initialize()
        .then(() => {
            console.log("INIT_DONE");
        })
        .catch((error) => {
            console.log("INIT_FAILED: ", error.message);
        })

    // Check If Logged In
    client.on("qr", (qr) => {
        // Restart Client If Not --headless : false
        if (currentlyHeadless === true)
            restartClient();
        // Print QR
        console.log("LOGIN QR");
        qrcode.generate(qr, { small: true });
    });

    // Is Authenticated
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

    // If Ready --Runs After Init, Auth
    client.on("ready", () => {
        isReady = true;
        console.log("READY");
        // console.log(client.info);

        // runCommand({
        //     "action": "set_about",
        //     "text": "gaminggggg",
        //     "time": 3600
        // })
    });

    // Disconnected
    client.on("disconnected", (reason) => {
        isReady = false;
        console.log("DISCONNECTED: ", reason);
    });

}
// Restart Client --headless : false
async function restartClient() {
    console.log("Restarting Client...");
    isReady = false;
    await client.destroy();
    startClient(false);
}

// Just A Message To Notify
console.log("Starting Server...");

// Start Client
const sessionExists = fs.existsSync(path.join(dataPath, 'session'));
startClient(sessionExists);
// startClient(false);

// Shut Down Client On Quitting
process.on("SIGINT", async () => {
    console.log("Shutting down...");

    await client.destroy();

    process.exit(0);
});

if (isReady) {

}

// Command Handler
process.stdin.on("data", async (data) => {

    const message = JSON.parse(data.toString());

    if (isReady)
        try {
            await handleCommand(client, message);
        } catch (err) {
            console.log("COMMAND_PARSE_FAILED:", err.message);
        }
})

// IDK
async function runCommand(command) {
    if (!isReady) {
        console.log("Not ready, skipping:", command.action);
        return;
    }
    try {
        await handleCommand(client, command);
    } catch (err) {
        console.log("COMMAND_FAILED:", err.message);
    }
}


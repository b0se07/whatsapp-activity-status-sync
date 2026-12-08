const { MessageMedia } = require("whatsapp-web.js");
const { Client } = require("whatsapp-web.js");

/*
Proto-Function For WhatsAppWeb.js library
-- adds the latest About Section With Duration.
*/
Client.prototype.setAbout = async function (text, seconds) {
    return await this.pupPage.evaluate(async (text, seconds) => {
        return await window
            .require('WAWebUpdateTextStatusJob')
            .updateTextStatus(text, null, seconds);
    }, text, seconds);
}

async function handleCommand(client, message) {

    switch (message.action) {

        case "ping":
            // Just To Ping To Pong
            console.log("Pong !!");
            break;

        case "set_about":
            // To Set About --(text, time(in secs))
            try {
                // r = { result: 'SUCCESS' }
                const r = await client.setAbout(message.text, message.time); 
                console.log("ABOUT_UPDATED:", r["result"]);
            }
            catch (error) {
                console.log("ABOUT_FAILED:", error.message);
            }
            break;

        case "set_pfp":
            // To Set Pfp According To Activity
            try {
                const media = MessageMedia.fromFilePath(message.path);

                const result = await client.setProfilePicture(media);

                console.log("PFP_UPDATED:", result);

            }
            catch (error) {
                console.log("PFP_FAILED:", error.message);
            }
            break;


        default:
            console.log("Unknown Action:", message.action);
    }
}
module.exports = {
    handleCommand
};
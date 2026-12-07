const { MessageMedia } = require("whatsapp-web.js");
const { Client } = require("whatsapp-web.js");

Client.prototype.setAbout = async function(text, seconds) {
    await this.pupPage.evaluate(async (text, seconds) => {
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

        case "setAbout":
            // To Set Status/Bio -- Currently Unavailable Due To New WhatsApp Update
            try {
                await client.setAbout(message.text, 3600);
                console.log("Status Updated To :", message.text);
            }
            catch (error) {
                console.log("Failed To Update Status :", error.message);
            }
            break;

        case "set_pfp":
            // To Set Pfp According To Activity
            try {
                const media = MessageMedia.fromFilePath(message.path);

                const result = await client.setProfilePicture(media);

                console.log("PFP_UPDATED :", result);

            }
            catch (error) {
                console.log("PFP_FAILED :", error.message);
            }
            break;


        default:
            console.log("Unknown Action :", message.action);
    }
}
module.exports = {
    handleCommand
};
const { MessageMedia } = require("whatsapp-web.js");

async function handleCommand (client, message){

    switch (message.action){

        case "ping" :
            // Just To Ping To Pong
            console.log("Pong !!");
            break;

        case "set_status" :
            // To Set Status/Bio -- Currently Unavailable Due To New WhatsApp Update
            try {
                await client.setStatus(message.status);
                console.log("Status Updated To : ", message.status);
            }
            catch (error) {
                console.log("Failed To Update Status : ", error.message);
            }
            break;

        case "set_pfp" :
            // To Set Pfp According To Activity
            try {
                const media = MessageMedia.fromFilePath(message.path);

                const result = await client.setProfilePicture(media);

                console.log("PFP_UPDATED : ", result);

            }
            catch (error) {
                console.log("PFP_FAILED : ", error.message);
            }
            break;
            
        
        default :
            console.log("Unknown Action : ", message.action);
    }
}
module.exports = {
        handleCommand
    };
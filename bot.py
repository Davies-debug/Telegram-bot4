import asyncio
from telethon import TelegramClient
from telethon.sessions import StringSession
from telethon.tl import functions

API_ID = 37266230
API_HASH = "c9f95b37dd021863d56426d500cc7227"
SESSION_STRING = "1AZWarzsBu0mFBDhKggpsYCouLHVWwLQxsWIj9tzZlj8zW3EAg7Bs9q9eKRm_mZeo5ceSGWXwDDWbWJL9JpriBnx85aw4xSGZcLD-5QtGe15pPoYXMvSR9R6NFfMbyBL-SKFSTIOOnzhkIGWMvOT3-y-_23RWVfIWZki8CVEpFrygKGr4vlcamKJqO3Aj7znJzZ-fyTAtNQn8bb3BMoNc7bITPtnwsJklnsPmLPfO7GX8oiwaw3QQp_G0E2vBvO8vllBXm3ov_TIGlOXvM9p7gfnJoQ0Y77N_6sjIHbgJT6pGob_Z-bZOXMR25NusTDSWxlrANHWn1DpOs53ophJlkGYk83jifXQ="

CHAT_IDS = [
    "@ChezMendoza",
    "@avietalpacino_pub",
    "@quadblade",
    "@chezkanoe",
    "@chezyatsu",
    "@chezalpha",
    "@chezz9",
    "@chezphineasesimsfr",
    "@chezdsavv",
    "@chezrass",
    "@chezdh",
    "@ChezObsidianV2",
    "@chezqui",
    "@creditviro261",
    "@pedrofabiente",
    "@chezZurgkennedy",
    "@plans_sous92",
    "@Chez_DuckLand",
    "@ChezHouse",
    "@chezlasolucee",
    "@onpaiepaslatva",
    "@chezlenfoiree",
    "@in_heisenberg_house",
    "@CvbienspasserUHQ",
    "@paradisduscam",
    "@blackwolfgroupe",
    "@chezmyflunch",
    "@vagabod",
    "@commecheztoi",
    "@LaLoiDuTalion",
    "@chezlocalbusnessChat",
    "@Aidefinaciere",
    "@CHEZSMAKA",
    "@aidefinancieres",
    "@chezdalton",
    "@chezbenzema",
    "@cheznyzoo",
    "@chezmekoi",
    "@ChezYtem",
    "@xbetcoupon90",
    "@groupeinfopositive",
    "@argentgratuitparrainage",
    "@prronooos",
    "@LACRIZ_OMIC",
    "@chezelea",
    "@chezelproffesor75",
    "@chezkaisencard"
]

SOURCE_INVITE = "https://t.me/+_6do2VhtpYBhMjQ0"

async def send_messages(client):
    try:
        try:
            await client(functions.messages.ImportChatInviteRequest("_6do2VhtpYBhMjQ0"))
        except Exception:
            pass
        messages = await client.get_messages(SOURCE_INVITE, limit=1)
        if not messages:
            print("Aucun message trouve dans le canal source")
            return
        last_message = messages[0]
        for chat_id in CHAT_IDS:
            try:
                await client.forward_messages(chat_id, last_message)
                print(f"Message transfere a {chat_id}")
            except Exception as e:
                print(f"Erreur pour {chat_id}: {e}")
            await asyncio.sleep(10)
    except Exception as e:
        print(f"Erreur canal source: {e}")

async def main():
    async with TelegramClient(StringSession(SESSION_STRING), API_ID, API_HASH) as client:
        print("Bot demarre...")
        while True:
            print("Envoi des messages...")
            await send_messages(client)
            print("Attente de 15 minutes...")
            await asyncio.sleep(15 * 60)

asyncio.run(main())

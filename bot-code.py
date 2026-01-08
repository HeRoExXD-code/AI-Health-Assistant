import discord
import google.generativeai as genai

DISCORD_TOKEN = "-"
GEMINI_API_KEY = "-"

genai.configure(api_key=GEMINI_API_KEY)

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

model = genai.GenerativeModel(
    model_name="models/gemini-2.5-flash",
    system_instruction=(
        "You are a health assistant. "
        "Give general health advice only. "
        "Do not diagnose diseases. "
        "Recommend seeing a doctor if symptoms are serious."
    )
)

@client.event
async def on_ready():
    print(f"Logged in as {client.user}")

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.content.startswith("!health"):
        question = message.content.replace("!health", "").strip()

        response = model.generate_content(question)

        await message.channel.send(
            "🩺 **Health Assistant (AI ฟรี)**\n"
            + response.text
            + "\n\n⚠️ *ข้อมูลนี้ไม่ใช่คำวินิจฉัยจากแพทย์*"
        )

client.run(DISCORD_TOKEN)
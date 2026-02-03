import discord
import google.generativeai as genai

DISCORD_TOKEN = "YOUR_DISCORD_TOKEN"
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"

genai.configure(api_key=GEMINI_API_KEY)

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

# 🔹 เก็บประวัติแชต (ต่อคนๆ)
chat_history = {}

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

    if not message.content.startswith("!health"):
        return

    user_id = str(message.author.id)
    question = message.content.replace("!health", "").strip()

    if not question:
        await message.channel.send("❗ Please ask a health question.")
        return

    # 🧹 รีเซ็ตความจำต่อ user
    if question.lower() == "reset":
        chat_history.pop(user_id, None)
        await message.channel.send("🧹 Your health chat history has been cleared.")
        return

    # ถ้ายังไม่มี history
    if user_id not in chat_history:
        chat_history[user_id] = []

    # เพิ่มคำถามเข้า history
    chat_history[user_id].append(f"User: {question}")

    # จำกัดความจำแค่ 5 ข้อความล่าสุด
    context = "\n".join(chat_history[user_id][-5:])

    try:
        response = model.generate_content(context)
        answer = response.text
    except Exception as e:
        print("Gemini error:", e)
        answer = "❌ AI is temporarily unavailable. Please try again later."

    # เพิ่มคำตอบ AI เข้า history
    chat_history[user_id].append(f"AI: {answer}")

    await message.channel.send(
        "🩺 **Health Assistant (AI)**\n"
        + answer
        + "\n\n⚠️ *This is not a medical diagnosis*"
    )

client.run(DISCORD_TOKEN)

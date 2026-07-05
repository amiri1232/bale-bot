import requests
import random
import time
import json
import os


# تنظیمات ربات بله
TOKEN = "285571344:fsKOH3tEKqAlPo3SZF8AyZ63lzIALMDrhio"
BASE_URL = f"https://tapi.bale.ai/bot{TOKEN}"

# متغیرهای اصلی
last_update_id = None
users = {}
games = {}
quizzes = {}
rps_games = {}
registering = {}
user_names = {}
titles = {}
name_colors = {}
avatars = {}

# فایل ذخیره کاربران
DATA_FILE = "users.json"

# بارگذاری اطلاعات
def load_data():
    global users, user_names, titles, name_colors, avatars

    # مقدار پیش‌فرض
    users = {}
    user_names = {}
    titles = {}
    name_colors = {}
    avatars = {}

    # اگر فایل وجود داشت بخون
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)

            users = {int(k): v for k, v in data.get("users", {}).items()}
            user_names = {int(k): v for k, v in data.get("user_names", {}).items()}
            titles = data.get("titles", {})
            name_colors = data.get("name_colors", {})
            avatars = data.get("avatars", {})

        except Exception as e:
            print("Load Error:", e)

# ذخیره اطلاعات
def save_data():
    try:
        data = {
            "users": users,
            "user_names": user_names,
            "titles": titles,
            "name_colors": name_colors,
            "avatars": avatars
        }

        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

    except Exception as e:
        print("Save Error:", e)
# فال‌ها
fals = [
    "🌟 امروز روز خوبی برای شروع کارهای جدید است.",
    "🍀 یک اتفاق خوب در راه است.",
    "💪 به خودت اعتماد کن، موفق می‌شی.",
    "⭐ فرصت خوبی به زودی سر راهت قرار می‌گیرد.",
    "😊 امروز لبخند بزن، انرژی مثبت برمی‌گرده.",
    "🎯 روی هدف‌هات تمرکز کن، نتیجه می‌گیری.",
    "💎 یک موقعیت طلایی در انتظار توست.",
    "🔥 امروز انگیزه‌ات خیلی بالاست، استفاده کن."
]

# چیستان‌ها
quizzes_list = [
    {"q": "آن چیست که هرچه بیشتر از آن برداری بزرگ‌تر می‌شود؟", "a": ["چاله"]},
    {"q": "آن چیست که همیشه می‌آید ولی نمی‌رسد؟", "a": ["فردا"]},
    {"q": "آن چیست که بالا و پایین می‌رود ولی حرکت نمی‌کند؟", "a": ["پله"]}
]

# ارسال پیام
def send_message(chat_id, text, keyboard=None):
    data = {"chat_id": chat_id, "text": text}

    if keyboard:
        data["reply_markup"] = {
            "keyboard": keyboard,
            "resize_keyboard": True
        }

    try:
        requests.post(f"{BASE_URL}/sendMessage", json=data, timeout=5)
    except:
        pass


# سکه
def get_coins(chat_id):
    if chat_id not in users:
        users[chat_id] = 20
        save_data()

    return users[chat_id]

        

def add_coins(chat_id, amount):
    users[chat_id] = get_coins(chat_id) + amount
    save_data()
# منوها
main_menu = [
    ["🎮 بازی‌ها", "💰 سکه"],
    ["ثبت نام ✏📋", "🛒 فروشگاه", "👤 پروفایل"],["راهنما"]
]
games_menu = [
    ["🎲 تاس", "🧠 چیستان"],
    ["🎯 حدس عدد", "سنگ کاغذ قیچی📃"],
    ["فال روزانه🎁", "🔙 بازگشت"],["👥 لیست کاربران","🎡 چرخ شانس","اسلات💲"]
]


load_data()


# حلقه اصلی
while True:
    try:
        params = {"timeout": 10}
        if last_update_id:
            params["offset"] = last_update_id + 1

        res = requests.get(
            f"{BASE_URL}/getUpdates",
            params=params,
            timeout=15
        ).json()

        if not res.get("ok"):
            continue

        for update in res["result"]:
            last_update_id = update["update_id"]

            if "message" not in update:
                continue

            msg = update["message"]
            chat_id = msg["chat"]["id"]
            text = msg.get("text", "").strip()

            # شروع
            if text == "/start":
                send_message(chat_id, "🎮 خوش اومدی!", main_menu)

            # فال
            elif text == "فال روزانه🎁":
                send_message(chat_id,"✨🎆فال امروز"+"\n"+ random.choice(fals))


            elif text == "👥 لیست کاربران":
                if not users:
                    send_message(chat_id, "متاسفانه هیچ کاربری هنوز بازی نکرده")
                else:
                    msg = "👥 کاربران و سکه‌ها:\n\n"
                    for user_id, coins in users.items():
                        name = user_names.get(user_id, "ثبت نشده")
                        msg += f"👤 {name}\n🆔 {user_id}\n💰 {coins}\n\n"


                    send_message(chat_id, msg)
                    
            # سکه
            elif text == "💰 سکه":
                send_message(chat_id, f"💰 سکه: {get_coins(chat_id)}")
            
            #ثبت نام کاربر 
            elif text == "ثبت نام ✏📋":
                registering[chat_id] = True
                send_message(chat_id, "لطفا نام خود را وارد کنید:")

            elif chat_id in registering:

                user_names[chat_id] = text
                save_data()
                del registering[chat_id]

                send_message(
                    chat_id,
                    f"✅ ثبت نام انجام شد\nنام شما: {text}",
                    main_menu
                )


           # منو بازی
            elif text == "🎮 بازی‌ها":
                send_message(chat_id, "🎮 انتخاب کن:", games_menu)

            elif text == "🔙 بازگشت":
                send_message(chat_id, "🏠 منو:", main_menu)
            #فروشگاه
            elif text == "🛒 فروشگاه":
                send_message(
                    chat_id,
                    "🛒 فروشگاه حرفه‌ای\n\n"
                    "1️⃣ 🎨 رنگ آبی اسم - 50 سکه\n"
                    "2️⃣ 🎨 رنگ قرمز اسم - 50 سکه\n"
                    "3️⃣ 😎 لقب طلایی - 100 سکه\n"
                    "4️⃣ 🖼 آواتار ستاره ⭐ - 150 سکه\n\n"
                    " برای خرید عدد+ g را ارسال کن\n"
                    "مثلا برای خرید گزینه 1 عبارت : g1 رو وارد کن🎄🧶"
                )
            elif text == "g1":
                if get_coins(chat_id) >= 50:
                    users[chat_id] -= 50
                    name_colors[chat_id] = "🔵"
                    save_data()
                    send_message(chat_id, "✅ رنگ آبی فعال شد")
                else:
                    send_message(chat_id, "❌ سکه کافی نداری")

            elif text == "g2":
                if get_coins(chat_id) >= 50:
                    users[chat_id] -= 50
                    name_colors[chat_id] = "🔴"
                    save_data()
                    send_message(chat_id, "✅ رنگ قرمز فعال شد")
                else:
                    send_message(chat_id, "❌ سکه کافی نداری")

            elif text == "g3":
                if get_coins(chat_id) >= 100:
                    users[chat_id] -= 100
                    titles[chat_id] = "🏆 طلایی"
                    save_data()
                    send_message(chat_id, "✅ لقب طلایی فعال شد")
                else:
                    send_message(chat_id, "❌ سکه کافی نداری")

            elif text == "g4":
                if get_coins(chat_id) >= 150:
                    users[chat_id] -= 150
                    avatars[chat_id] = "⭐"
                    save_data()
                    send_message(chat_id, "✅ آواتار ستاره فعال شد")
                else:
                    send_message(chat_id, "❌ سکه کافی نداری")
            elif text == "👤 پروفایل":

                name = user_names.get(chat_id, "ثبت نشده")
                color = name_colors.get(chat_id, "")
                title = titles.get(chat_id, "")
                avatar = avatars.get(chat_id, "")

                send_message(
                    chat_id,
                    f"{avatar} 👤 {color}{name}\n"
                    f"🏅 لقب: {title}\n"
                    f"💰 سکه: {get_coins(chat_id)}"
                )
            #راهنما
            elif text == "راهنما":
               send_message(chat_id, "📖 راهنمای ربات سرگرمی\n\n🎮 بازی‌ها | 🎲 تاس | 🧠 چیستان | 🎯 حدس عدد | 🎰 اسلات | 🎡 چرخ شانس | 📃 سنگ کاغذ قیچی | 🎁 فال روزانه\n\n💰 با بازی کردن سکه جمع کن و از 🛒 فروشگاه آیتم بخر. 👤 پروفایل خودت را ببین و از بازی لذت ببر. ❤️")
            # تاس
            elif text == "🎲 تاس":
                roll = random.randint(1, 6)
                add_coins(chat_id, roll)
                send_message(chat_id, f"🎲 عدد: {roll}\n+{roll} سکه")
            #گردونه
            elif text == "🎡 چرخ شانس":

                rewards = [
                    0, 0, 0, 0,
                    5, 5, 5,
                    10, 10,
                    20,
                    50
                ]

                reward = random.choice(rewards)

                add_coins(chat_id, reward)


                # نمایش جایزه‌ها
                send_message(
                    chat_id,
                    "🎡 چرخ شانس\n\n"
                    "🟥 = 😢 هیچ چیز\n"
                    "🟧 = 💰 5 سکه\n"
                    "🟨 = 💰 10 سکه\n"
                    "🟩 = 💰 20 سکه\n"
                    "⭐ = 💎 50 سکه\n\n"
                    "🎲 در حال چرخاندن..."
                )
                
                #گردونه'ساده
                time.sleep(0.5)
                send_message(chat_id, "🟥 🟧 🟨 🟩 ⭐")
                time.sleep(0.5)
                send_message(chat_id, "🟧 🟨 🟩 ⭐ 🟥")
                time.sleep(0.5)
                send_message(chat_id, "🟨 🟩 ⭐ 🟥 🟧")
                time.sleep(0.5)

                emoji = {
                    0: "🟥",
                    5: "🟧",
                    10: "🟨",
                    20: "🟩",
                    50: "⭐"
                }

                if reward == 0:
                    send_message(
                        chat_id,
                        f"{emoji[reward]}\n\n😢 شانسی نیاوردی!"
                    )
                else:
                    send_message(
                        chat_id,
                        f"{emoji[reward]}\n\n🎉 تبریک!\n💰 {reward} سکه برنده شدی."
                    )

             #اسلات
            elif text=="اسلات💲" :
                
                if get_coins(chat_id) < 5:
                    send_message(chat_id, "❌ برای بازی حداقل ۵ سکه لازم داری.")
                else:

                    users[chat_id] -= 5
                    save_data()

                    شکل = ["🍒", "🍋", "⭐", "7️⃣"]

                    اول = random.choice(شکل)
                    دوم = random.choice(شکل)
                    سوم = random.choice(شکل)

                    send_message(chat_id, f"{اول} | {دوم} | {سوم}")

                    if اول == دوم == سوم:
                        add_coins(chat_id, 50)
                        send_message(chat_id, "🎉 جکپات! ۵۰ سکه گرفتی.")

                    elif اول == دوم or دوم == سوم or اول == سوم:
                        add_coins(chat_id, 15)
                        send_message(chat_id, "👏 دو تا یکی شد! ۱۵ سکه گرفتی.")

                    else:
                        send_message(chat_id, "😢 باختی.")




       



            # سنگ کاغذ قیچی
            elif text == "سنگ کاغذ قیچی📃":
                rps_games[chat_id] = {"wait": True}
                send_message(chat_id, "🎮 چند دور بازی کنیم؟")

            elif chat_id in rps_games and "wait" in rps_games[chat_id]:
                try:
                    rounds = int(text)

                    if rounds < 1:
                        send_message(chat_id, "❌ عدد باید بزرگ‌تر از صفر باشد")
                        continue

                    rps_games[chat_id] = {
                        "rounds": rounds,
                        "played": 0,
                        "user_score": 0,
                        "bot_score": 0
                    }

                    send_message(
                        chat_id,
                        "🪨 سنگ\n📄 کاغذ\n✂️ قیچی"
                    )

                except:
                    send_message(chat_id, "❌ فقط عدد بفرست")

            elif chat_id in rps_games:

                choices = ["سنگ", "کاغذ", "قیچی"]

                user = (
                    text.replace("🪨 ", "")
                        .replace("📄 ", "")
                        .replace("✂️ ", "")
                )

                if user not in choices:
                    send_message(
                        chat_id,
                        "🪨 سنگ\n📄 کاغذ\n✂️ قیچی"
                    )
                    continue

                bot = random.choice(choices)

                if (
                    (user == "سنگ" and bot == "قیچی") or
                    (user == "کاغذ" and bot == "سنگ") or
                    (user == "قیچی" and bot == "کاغذ")
                ):
                    rps_games[chat_id]["user_score"] += 1
                    result = "✅ بردی"

                elif user == bot:
                    result = "🤝 مساوی"

                else:
                    rps_games[chat_id]["bot_score"] += 1
                    result = "❌ باختی"

                rps_games[chat_id]["played"] += 1

                send_message(
                    chat_id,
                    f"🎮 دور {rps_games[chat_id]['played']}/{rps_games[chat_id]['rounds']}\n\n"
                    f"👤 تو: {user}\n"
                    f"🤖 ربات: {bot}\n"
                    f"{result}"
                )

                if rps_games[chat_id]["played"] >= rps_games[chat_id]["rounds"]:

                    user_score = rps_games[chat_id]["user_score"]
                    bot_score = rps_games[chat_id]["bot_score"]

                    reward = user_score * 5
                    add_coins(chat_id, reward)

                    if user_score > bot_score:
                        winner = "🏆 برنده نهایی: شما"
                    elif bot_score > user_score:
                        winner = "🤖 برنده نهایی: ربات"
                    else:
                        winner = "🤝 نتیجه نهایی مساوی شد"

                    send_message(
                        chat_id,
                        f"🏁 بازی تمام شد\n\n"
                        f"{winner}\n\n"
                        f"👤 امتیاز شما: {user_score}\n"
                        f"🤖 امتیاز ربات: {bot_score}\n"
                        f"🎁 جایزه: {reward} سکه",
                        games_menu
                    )

                    del rps_games[chat_id]            
            # چیستان
            elif text == "🧠 چیستان":
                q = random.choice(quizzes_list)
                quizzes[chat_id] = {
                    "answers": [a.lower() for a in q["a"]],
                    "chance": 1
                }
                send_message(chat_id, "🧠 " + q["q"])

            elif chat_id in quizzes:
                ans = text.lower()
                qd = quizzes[chat_id]

                if ans in qd["answers"]:
                    add_coins(chat_id, 10)
                    send_message(chat_id, "✅ درسته! +10 سکه", games_menu)
                    del quizzes[chat_id]
                else:
                    if qd["chance"] > 0:
                        qd["chance"] -= 1
                        send_message(chat_id, "❌ غلطه، یه بار دیگه تلاش کن")
                    else:
                        send_message(chat_id, f"❌  جواب درست: {qd['answers'][0]}", games_menu)
                        del quizzes[chat_id]

            # حدس عدد
            elif text == "🎯 حدس عدد":
                games[chat_id] = random.randint(1, 10)
                send_message(chat_id, "🎯  یک عدد بین 1 تا 10 حدس بزن ")

            elif chat_id in games:
                try:
                    g = int(text)
                    a = games[chat_id]

                    if g == a:
                        add_coins(chat_id, 15)
                        send_message(chat_id, "🎉   آفرین!!درسته", games_menu)
                        del games[chat_id]
                    elif g < a:
                        send_message(chat_id, "🔼عدد بزرگ‌تره")
                    else:
                        send_message(chat_id, "🔽عدد کوچیک‌تره")

                except:
                    send_message(chat_id, "لطفا یک عدد بفرست")

        time.sleep(0.5)

    except Exception as e:
        print("ERROR:", e)
        time.sleep(2)
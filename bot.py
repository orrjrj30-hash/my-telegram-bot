import telebot, json, random, time, os

TOKEN = "7625405047:AAESKz2RKK_Nsjv17gGL7w3uXBOkvIXY47I"
bot = telebot.TeleBot(TOKEN)

DB_FILE = "users.json"
OWNER_ID = 7645519988  # ضع هنا الايدي مالك البوت

# ===== بيانات البوت =====
BILLIARD_SHOPS = {
    5000: [
        {"email":"discojunky97@gmail.com","pass":"globaltouch02","name":"Disco","tier":"Silver"},
        {"email":"amrfathy1010@gmail.com","pass":"noor328494","name":"Fluxx1ve","tier":"Gold"}
    ],
    9000: [
        {"email":"liviub569@gmail.com","pass":"star1445","name":"kzeq","tier":"Silver"},
        {"email":"shaiene_11@hotmail.com","pass":"Selina@123","name":"Shay","tier":"Gold"},
        {"email":"mdquamrulhassan661@gmail.com","pass":"Lalbagh5/1","name":"MD Hossain","tier":"Emerald"}
    ]
}

ASIA_SHOPS = {
    70000: "✅ شكراً لأنك اشتريت 1 آسيا.\nراسل المالك @D_HD0",
    350000: "✅ شكراً لأنك اشتريت 5 آسيا.\nراسل المالك @D_HD0",
    800000: "✅ شكراً لأنك اشتريت 10 آسيا.\nراسل المالك @D_HD0"
}


if os.path.exists(DB_FILE):
    with open(DB_FILE, "r") as f:
        users = json.load(f)
else:
    users = {}

def save_data():
    with open(DB_FILE, "w") as f:
        json.dump(users, f)

def get_user(user_id):
    user_id = str(user_id)
    if user_id not in users:
        users[user_id] = {
            "balance": 0,
            "daily": 0,
            "level": 1,
            "asia": 0,
            "dollar": 0,
            "tools": {"sword": False, "pickaxe": False, "axe": False, "hammer": False},
            "last_pickaxe": 0
        }
        save_data()
    return users[user_id]

# ===== /start =====
@bot.message_handler(commands=["start"])
def start(message):
    user = get_user(message.from_user.id)
    markup = telebot.types.InlineKeyboardMarkup()
    markup.add(telebot.types.InlineKeyboardButton("💰 تجميع الرصيد", callback_data="collect_menu"))
    markup.add(telebot.types.InlineKeyboardButton("🛠 أدوات المساعدة", callback_data="tools"))
    markup.add(telebot.types.InlineKeyboardButton("📈 شراء المستويات", callback_data="levels"))
    markup.add(telebot.types.InlineKeyboardButton("⏱ استخدام بكاكس", callback_data="use_pickaxe"))
    markup.add(telebot.types.InlineKeyboardButton("🔨 استخدام الهمر", callback_data="use_hammer"))
    markup.add(telebot.types.InlineKeyboardButton("💵 شراء الدولار", callback_data="buy_dollar"))
    markup.add(telebot.types.InlineKeyboardButton("🛍 المتجر", callback_data="shop"))

    text = f"""
أهلاً بك عزيزي {message.from_user.first_name} ❤️
في بوت ربح من المنزل 🏠

المالك: @D_HD0
القناة: https://t.me/hs_jks

📌 تعليمات:
- اضغط على 💰 تجميع الرصيد → كسر! لجمع سنتات.
- استخدم 🛠 أدوات المساعدة لزيادة أرباحك.
- افتح 📈 مستويات جديدة لزيادة الربح.
- استخدم ⏱ بكاكس كل 5 ساعات للحصول على دولار عشوائي.
- استخدم 🔨 الهمر لتحويل السنتات إلى دولار.
- شراء الدولار بأسيا لتحويل أرباحك لفلوس حقيقية.
- شراء الحسابات من 🛍 المتجر للحصول على الحسابات مباشرة.
"""
    bot.send_message(message.chat.id, text, reply_markup=markup)

# ===== أزرار الكولباك =====
@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    user = get_user(call.from_user.id)

    # ---- قائمة تجميع ----
    if call.data == "collect_menu":
        markup = telebot.types.InlineKeyboardMarkup()
        markup.add(telebot.types.InlineKeyboardButton("🔨 كسر!", callback_data="collect"))
        bot.edit_message_text("💰 اضغط على زر (كسر!) لجمع الرصيد:", 
                              call.message.chat.id, call.message.message_id,
                              reply_markup=markup)

    elif call.data == "collect":
        if user["daily"] >= 2000:
            bot.answer_callback_query(call.id, "🚫 وصلت للحد اليومي (2000 سنت)", show_alert=True)
        else:
            levels = {1: 1, 2: 5, 3: 10, 4: 15, 5: 30, 6: 50}
            gain = levels[user["level"]]
            if user["tools"]["sword"]:
                gain += 3
            if user["tools"]["axe"]:
                gain *= 2
            user["balance"] += gain
            user["daily"] += gain
            save_data()
            bot.answer_callback_query(call.id, f"✅ جمعت {gain} سنت")
            bot.edit_message_text(
                f"رصيدك: {user['balance']} سنت\n"
                f"اليومي: {user['daily']} / 2000\n"
                f"المستوى الحالي: {user['level']}",
                chat_id=call.message.chat.id,
                message_id=call.message.message_id,
                reply_markup=telebot.types.InlineKeyboardMarkup().add(
                    telebot.types.InlineKeyboardButton("🔨 كسر!", callback_data="collect")
                )
            )

    # ---- أدوات المساعدة ----
    elif call.data == "tools":
        markup = telebot.types.InlineKeyboardMarkup()
        markup.add(telebot.types.InlineKeyboardButton("⚔️ شراء سيف (50 سنت)", callback_data="buy_sword"))
        markup.add(telebot.types.InlineKeyboardButton("⛏️ شراء بكاكس (400 سنت)", callback_data="buy_pickaxe"))
        markup.add(telebot.types.InlineKeyboardButton("🪓 شراء أكس (800 سنت)", callback_data="buy_axe"))
        markup.add(telebot.types.InlineKeyboardButton("🔨 شراء همر (2000 سنت)", callback_data="buy_hammer"))
        bot.edit_message_text("🛠 اختر أداة للشراء أو التعرف على خصائصها:", call.message.chat.id, call.message.message_id, reply_markup=markup)

    # ---- شراء المستويات ----
    elif call.data == "levels":
        text = """
📈 أسعار فتح المستويات:
- المستوى 2 (حديد) = 50 سنت
- المستوى 3 (ذهب) = 100 سنت
- المستوى 4 (نحاس) = 200 سنت
- المستوى 5 (دايموند) = 300 سنت
- المستوى 6 (إميرلد) = 500 سنت
"""
        markup = telebot.types.InlineKeyboardMarkup()
        for i in range(2,7):
            markup.add(telebot.types.InlineKeyboardButton(f"فتح مستوى {i}", callback_data=f"buy_level_{i}"))
        bot.edit_message_text(text, call.message.chat.id, call.message.message_id, reply_markup=markup)

    elif call.data.startswith("buy_level_"):
        lvl = int(call.data.split("_")[2])
        costs = {2:50, 3:100, 4:200, 5:300, 6:500}
        cost = costs[lvl]
        if user["level"] >= lvl:
            bot.answer_callback_query(call.id, "✅ المستوى مفتوح مسبقاً", show_alert=True)
        elif user["balance"] >= cost:
            user["balance"] -= cost
            user["level"] = lvl
            save_data()
            bot.answer_callback_query(call.id, f"✅ فتحت المستوى {lvl}!")
        else:
            bot.answer_callback_query(call.id, "❌ رصيدك غير كافي", show_alert=True)

    # ---- شراء أدوات ----
    elif call.data == "buy_sword":
        if not user["tools"]["sword"] and user["balance"] >= 50:
            user["balance"] -= 50
            user["tools"]["sword"] = True
            save_data()
            bot.answer_callback_query(call.id, "✅ اشتريت السيف")
        else:
            bot.answer_callback_query(call.id, "❌ لا تملك رصيد كافي أو الأداة عندك", show_alert=True)

    elif call.data == "buy_pickaxe":
        if not user["tools"]["pickaxe"] and user["balance"] >= 400:
            user["balance"] -= 400
            user["tools"]["pickaxe"] = True
            user["last_pickaxe"] = 0
            save_data()
            bot.answer_callback_query(call.id, "✅ اشتريت البكاكس")
        else:
            bot.answer_callback_query(call.id, "❌ لا تملك رصيد كافي أو الأداة عندك", show_alert=True)

    elif call.data == "buy_axe":
        if not user["tools"]["axe"] and user["balance"] >= 800:
            user["balance"] -= 800
            user["tools"]["axe"] = True
            save_data()
            bot.answer_callback_query(call.id, "✅ اشتريت الأكس")
        else:
            bot.answer_callback_query(call.id, "❌ لا تملك رصيد كافي أو الأداة عندك", show_alert=True)

    elif call.data == "buy_hammer":
        if not user["tools"]["hammer"] and user["balance"] >= 2000:
            user["balance"] -= 2000
            user["tools"]["hammer"] = True
            save_data()
            bot.answer_callback_query(call.id, "✅ اشتريت الهمر")
        else:
            bot.answer_callback_query(call.id, "❌ لا تملك رصيد كافي أو الأداة عندك", show_alert=True)

    # ---- استخدام بكاكس ----
    elif call.data == "use_pickaxe":
        now = time.time()
        if not user["tools"]["pickaxe"]:
            bot.answer_callback_query(call.id, "❌ لا تملك البكاكس", show_alert=True)
            return
        if now - user["last_pickaxe"] < 18000:
            remaining = int((18000 - (now - user["last_pickaxe"])) / 60)
            bot.answer_callback_query(call.id, f"⏳ البكاكس متاح بعد {remaining} دقيقة", show_alert=True)
        else:
            reward = random.randint(1,100)
            user["dollar"] += reward
            user["last_pickaxe"] = now
            save_data()
            bot.answer_callback_query(call.id, f"🎉 حصلت على {reward} دولار!", show_alert=True)

    # ---- استخدام الهمر ----
    elif call.data == "use_hammer":
        if not user["tools"]["hammer"]:
            bot.answer_callback_query(call.id, "❌ لا تملك الهمر", show_alert=True)
            return
        if user["balance"] < 250:
            bot.answer_callback_query(call.id, "❌ رصيدك أقل من 250 سنت", show_alert=True)
            return
        dollars = (user["balance"] // 250) * 0.5
        user["balance"] -= (user["balance"] // 250) * 250
        user["dollar"] += dollars
        save_data()
        bot.answer_callback_query(call.id, f"💵 حولت {dollars} دولار!", show_alert=True)

    # ---- شراء الدولار بأسيا ----
    elif call.data == "buy_dollar":
        text = """
💵 شراء الدولار بأسيا:

- زيادة الحد اليومي = 10 أسيا
- 1000 دولار = 1 أسيا
- 5000 دولار = 5 أسيا

لشراء أسيا راسل المالك: @D_HD0
"""
        bot.edit_message_text(text, call.message.chat.id, call.message.message_id)

    # ---- المتجر وحسابات البلياردو ----
    elif call.data == "shop":
        markup = telebot.types.InlineKeyboardMarkup()
        for price in BILLIARD_SHOPS.keys():
            markup.add(telebot.types.InlineKeyboardButton(f"🎱 شراء حسابات بلياردو ({price}$)", callback_data=f"buy_billiard_{price}"))
        for price in ASIA_SHOPS.keys():
            markup.add(telebot.types.InlineKeyboardButton(f"💵 تحويل الدولار الى آسيا ({price}$)", callback_data=f"buy_asia_{price}"))
        bot.edit_message_text("🛍 اختر من المتجر:", call.message.chat.id, call.message.message_id, reply_markup=markup)

    elif call.data.startswith("buy_billiard_"):
        cost = int(call.data.split("_")[2])
        if user["dollar"] >= cost:
            user["dollar"] -= cost
            save_data()
            accounts = BILLIARD_SHOPS[cost]
            msg = "✅ شكراً لشرائك، الحسابات:\n\n"
            for acc in accounts:
                msg += f"📧 {acc['email']} : {acc['pass']}\nName: {acc['name']}\nTier: {acc['tier']}\n\n"
            bot.send_message(call.message.chat.id, msg)
        else:
            bot.answer_callback_query(call.id, "❌ دولارك غير كافي", show_alert=True)

    elif call.data.startswith("buy_asia_"):
        cost = int(call.data.split("_")[2])
        if user["dollar"] >= cost:
            user["dollar"] -= cost
            save_data()
            bot.send_message(call.message.chat.id, ASIA_SHOPS[cost])
        else:
            bot.answer_callback_query(call.id, "❌ دولارك غير كافي", show_alert=True)

# ===== أوامر إدارية =====@bot.message_handler(commands=["زيادة_اليومي"])
def increase_daily(message):
    if message.from_user.id != OWNER_ID:
        bot.reply_to(message, "❌ الأمر للمالك فقط.")
        return
    try:
        parts = message.text.split()
        username = parts[1].replace("@","").strip()
        target_id = None
        for uid, data in users.items():
            if data.get("username") == username:
                target_id = uid
                break
        if not target_id:
            bot.reply_to(message, f"❌ ما لكيت @{username}")
            return
        u = users[target_id]
        u["daily_limit"] = int(u.get("daily_limit",2000)) + 1000
        save_data()
        bot.reply_to(message, f"✅ تم زيادة الحد اليومي @{username} إلى {u['daily_limit']}")
    except:
        bot.reply_to(message, "❌ الاستخدام: /زيادة_اليومي @username")


@bot.message_handler(commands=["زيادة_دولار"])
def add_dollar(message):
    if message.from_user.id != OWNER_ID:
        bot.reply_to(message, "❌ الأمر للمالك فقط.")
        return
    try:
        parts = message.text.split()
        username = parts[1].replace("@","").strip()
        amount = int(parts[2])
        target_id = None
        for uid, data in users.items():
            if data.get("username") == username:
                target_id = uid
                break
        if not target_id:
            bot.reply_to(message, f"❌ ما لكيت @{username}")
            return
        users[target_id]["dollar"] += amount
        save_data()
        bot.reply_to(message, f"✅ تمت إضافة {amount}$ إلى @{username}\nالرصيد الجديد: {users[target_id]['dollar']}$")
    except:
        bot.reply_to(message, "❌ الاستخدام: /زيادة_دولار @username المبلغ")

@bot.message_handler(commands=["زيادة_سنت"])
def add_cent(message):
    if message.from_user.id != OWNER_ID:
        bot.reply_to(message, "❌ الأمر للمالك فقط.")
        return
    try:
        parts = message.text.split()
        username = parts[1].replace("@","").strip()
        amount = int(parts[2])
        target_id = None
        for uid, data in users.items():
            if data.get("username") == username:
                target_id = uid
                break
        if not target_id:
            bot.reply_to(message, f"❌ ما لكيت @{username}")
            return
        users[target_id]["balance"] += amount
        save_data()
        bot.reply_to(message, f"✅ تمت إضافة {amount} سنت إلى @{username}\nالرصيد الجديد: {users[target_id]['balance']} سنت")
    except:
        bot.reply_to(message, "❌ الاستخدام: /زيادة_سنت @username المبلغ")

@bot.message_handler(commands=["تصفير_يومي"])
def reset_daily(message):
    if message.from_user.id != OWNER_ID:
        bot.reply_to(message, "❌ الأمر للمالك فقط.")
        return
    try:
        parts = message.text.split()
        username = parts[1].replace("@","").strip()
        target_id = None
        for uid, data in users.items():
            if data.get("username") == username:
                target_id = uid
                break
        if not target_id:
            bot.reply_to(message, f"❌ ما لكيت @{username}")
            return
        users[target_id]["daily"] = 0
        save_data()
        bot.reply_to(message, f"✅ تم تصفير اليومي @{username}")
    except:
        bot.reply_to(message, "❌ الاستخدام: /تصفير_يومي @username")
print("✅ البوت يشتغل ...")
bot.infinity_polling()
import telebot
from telebot import types

# BotFather'dan olingan token
TOKEN = "8956646633:AAG_kpro0YXrMZXUo4TfEjfh7u9oL_03xNY"

bot = telebot.TeleBot(TOKEN)

# /start buyrug'i kelganda
@bot.message_handler(commands=['start'])
def start_message(message):
    keyboard = types.InlineKeyboardMarkup(row_width=1)
    
    btn1 = types.InlineKeyboardButton(text="💌 Maxsus Xatni O'qish", callback_data="read_letter")
    btn2 = types.InlineKeyboardButton(text="☕ Uchrashuv Taklifi", callback_data="date_invite")
    
    keyboard.add(btn1, btn2)
    
    welcome_text = (
        "Salom! 🌸\n\n"
        "Bu bot faqat va faqat sen uchun maxsus yaratildi. "
        "Quyidagi tugmalardan birini tanla:"
    )
    
    bot.send_message(message.chat.id, welcome_text, reply_markup=keyboard)

# Tugmalar bosilganda ishlaydigan qism
@bot.callback_query_handler(func=lambda call: True)
def callback_inline(call):
    if call.data == "read_letter":
        letter_text = (
            "💖 **Mening eng qadrli insonimga:**\n\n"
            "Shu 2-3 oy ichida seni va birga o'tkazgan har bir damimizni qanchalik "
            "sog'inganimni anglab yetdim. Qancha vaqt o'tmasin, xayolim hamon senda.\n\n"
            "Sensiz o'tgan kunlarimda nimadir kamdek... Sen bilan yana to'yib suhbatlashishni "
            "va tabassumingni ko'rishni juda-juda xohlayman. ✨"
        )
        
        kb = types.InlineKeyboardMarkup()
        kb.add(types.InlineKeyboardButton(text="☕ Uchrashuv Taklifini Ko'rish", callback_data="date_invite"))
        
        bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.message_id, 
                              text=letter_text, parse_mode="Markdown", reply_markup=kb)

    elif call.data == "date_invite":
        invite_text = (
            "🌹 **Seni chiroyli uchrashuvga taklif qilaman!**\n\n"
            "Kel, biror kuni birga kofe ichib, maza qilib suhbatlashaylik. "
            "Oradagi tanaffusni chiroyli xotiralar bilan yakunlaylik.\n\n"
            "✨ *Qaysi kuni vaqting bo'ladi? Menga shaxsiyga yozib yubor!*"
        )
        bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.message_id, 
                              text=invite_text, parse_mode="Markdown")

if __name__ == '__main__':
    print("Bot ishga tushdi...")
    bot.polling(none_stop=True)

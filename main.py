import telebot
import os
from dotenv import load_dotenv
from telebot import types

# ምስጢራዊ መረጃዎችን ለመጫን
load_dotenv()

TOKEN = os.getenv('BOT_TOKEN')
MY_ID = os.getenv('ADMIN_ID')

bot = telebot.TeleBot(TOKEN)

# የቁልፎች ዝግጅት - አዲሱን '❓ ጥያቄ ለመጠየቅ' ቁልፍ ጨምሬበታለሁ
def main_menu():
    markup = types.ReplyKeyboardMarkup(row_width=2, resize_keyboard=True)
    itembtn1 = types.KeyboardButton('✍️ አስተያየት ለመስጠት')
    itembtn2 = types.KeyboardButton('❓ ጥያቄ ለመጠየቅ') # አዲስ
    itembtn3 = types.KeyboardButton('ℹ️ ስለ ቦቱ')
    itembtn4 = types.KeyboardButton('📞 አድራሻ')
    markup.add(itembtn1, itembtn2, itembtn3, itembtn4)
    return markup

@bot.message_handler(commands=['start', 'ask']) # /ask ትዕዛዝ እዚህም እንዲሰራ
def welcome(message):
    if message.text == '/ask':
        ask_question_start(message)
    else:
        bot.send_message(message.chat.id, "እንኳን ደህና መጡ! ምን ላድርግልዎ?", reply_markup=main_menu())

# ጥያቄ ለመቀበል መጀመሪያ ተጠቃሚውን የሚጠይቅ ተግባር
def ask_question_start(message):
    msg = bot.reply_to(message, "እባክዎ የሚጠይቁትን ጥያቄ አሁን ይጻፉልኝ። በቀጥታ ለባለቤቱ እናደርሳለን!")
    bot.register_next_step_handler(msg, process_admin_question)

@bot.message_handler(func=lambda m: True)
def handle_messages(message):
    if message.text == '✍️ አስተያየት ለመስጠት':
        msg = bot.reply_to(message, "እሺ፣ አስተያየትዎን አሁን ይጻፉልኝ።")
        bot.register_next_step_handler(msg, process_feedback)
    
    elif message.text == '❓ ጥያቄ ለመጠየቅ': # አዲስ ቁልፍ ሲጫን
        ask_question_start(message)
        
    elif message.text == 'ℹ️ ስለ ቦቱ':
        bot.reply_to(message, "ይህ ቦት የተጠቃሚዎችን አስተያየት ለመቀበል በ Python የተሰራ ነው።")
        
    elif message.text == '📞 አድራሻ':
        bot.reply_to(message, "በኢሜል test@example.com ያገኙናል ወይም @username ያናግሩን።")
        
    else:
        bot.reply_to(message, "እባክዎ ከታች ካሉት አማራጮች አንዱን ይምረጡ።", reply_markup=main_menu())

# አስተያየቱን ተቀብሎ ላንተ የሚልክ function
def process_feedback(message):
    if message.text in ['✍️ አስተያየት ለመስጠት', '❓ ጥያቄ ለመጠየቅ', 'ℹ️ ስለ ቦቱ', '📞 አድራሻ']:
        bot.reply_to(message, "አስተያየት አልጻፉም። እባክዎ እንደገና ይሞክሩ።", reply_markup=main_menu())
        return
    
    user_info = f"📝 **አዲስ አስተያየት** ከ {message.from_user.first_name} (@{message.from_user.username}):"
    bot.send_message(MY_ID, f"{user_info}\n\n{message.text}")
    bot.reply_to(message, "አመሰግናለሁ! አስተያየትዎ ደርሶኛል።", reply_markup=main_menu())

# ጥያቄውን ተቀብሎ ላንተ የሚልክ አዲስ function
def process_admin_question(message):
    if message.text in ['✍️ አስተያየት ለመስጠት', '❓ ጥያቄ ለመጠየቅ', 'ℹ️ ስለ ቦቱ', '📞 አድራሻ']:
        bot.reply_to(message, "ጥያቄ አልጻፉም። እባክዎ እንደገና ይሞክሩ።", reply_markup=main_menu())
        return

    user_info = f"❓ **አዲስ ጥያቄ** ከ {message.from_user.first_name} (@{message.from_user.username}):"
    bot.send_message(MY_ID, f"{user_info}\n\n{message.text}")
    bot.reply_to(message, "ጥያቄዎ ደርሷል! በቅርቡ መልስ እንሰጥዎታለን።", reply_markup=main_menu())

print("ቦቱ በስኬት ስራ ጀምሯል...")
bot.infinity_polling(timeout=10, long_polling_timeout=5)
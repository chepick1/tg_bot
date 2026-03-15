import telebot
#создание экземпляра бота
bot = telebot.TeleBot(token='8677955634:AAHXiOz0KZv9jeZZFKSBbug6AaAyJRLcYvk')
#обработчик команды старт
@bot.message_handler(commands=['start'])
def start_command(message):
    bot.reply_to(message,"Привет!Чем могу помочь?")

#обработчик команды хелп
@bot.message_handler(commands=['help'])
def help_command(message):
    bot.reply_to(message,"Раздел помощи.Информации о боте")
#обработка функции текста который написал пользавотель
@bot.message_handler(content_types=['text'])
def handle_text(message):
    response = f"Вы написали: {message.text}"
    bot.send_message(message.chat.id,response)
#обработка фото
@bot.message_handler(content_types=['photo'])
def handle_photo(message):
    file_info = bot.get_file(message.photo[-1].file_id)
    downloaded_file = bot.download_file(file_info.file_path)

    with open("recelied_image.png", "wb") as file:
        file.write(downloaded_file)

    bot.reply_to(message,"Изображение получено и сохранено")
#Щбработка отправки фото
@bot.message_handler(commands=['sendphoto'])
def send_photo(message):
    photo = open('path_to_your_image.jpg', 'rb')
    bot.send_photo(message.chat.id,photo)
#Oбработка видео
@bot.message_handler(content_types=['video'])
def handle_video(message):
    file_info = bot.get_file(message.video.file_id)
    downloaded_file = bot.download_file(file_info.file_path)
    with open("recelied_video.mp4", "wb") as file:
        file.write(downloaded_file)
    bot.reply_to(message,"Видео получено и сохранено")
#отправка видео
@bot.message_handler(content_types=['sendvideo'])
def send_video(message):
    video = open('path_to_your_video.mp4', 'rb')
    bot.send_video(message.chat.id,video)
#запуск бота
bot.polling()
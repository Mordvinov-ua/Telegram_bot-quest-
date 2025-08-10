from aiogram import Bot, Dispatcher, types
import asyncio
from aiogram.filters import CommandStart
from aiogram.types import FSInputFile

#klass bota, peredaem sekretniy klyu4 ot botFather
bot = Bot(token="8088155380:AAFQLQ_Y4H4twhlHl-5CYW1yPvVgdiUZQEk")

#otve4aet za filtraciyu soobssheniy ot tregram
dp = Dispatcher()

#funk obrabot4ik soobsheniya ot usera, nujno zadekorirovat, nujno dobavlyat filtri
@dp.message(CommandStart())
async def start_cmd(message: types.Message):
    await message.answer("Hello")

@dp.message()
async def video_shiker(message: types.Message):
    text = message.text

    if text == "1":
        video = FSInputFile("/home/armodua/python/tg_bot/Professor-1.mp4")
        await message.answer_video(video=video, caption="Привет, дети! У меня случилась беда — сбежал мой динозавр! Он очень умный и опасный. Только вы можете мне помочь! Последний раз его видели у реки. Я высылаю координаты. Ваша задача — найти пять следов динозавра и прислать мне фотографии. Удачи, охотники!")
        await message.answer("https://www.google.com/maps?q=48.7104177,9.4612532")
    elif text == "2":
        video = FSInputFile("/home/armodua/python/tg_bot/Professor-2.mp4")
        await message.answer_video(video=video, caption="Молодцы! Вы отлично справились и нашли следы. Благодаря вам я понял, куда он направился. Видимо, он проголодался и пошёл искать еду. Думаю, он направился в сторону реки, туда, где пасутся животные. Я высылаю вам новые координаты!")
        await message.answer("https://www.google.com/maps?q=48.7094144,9.4610300")
    elif text == "3":
        video = FSInputFile("/home/armodua/python/tg_bot/Professor-3.mp4")
        await message.answer_video(video=video, caption="Похоже, динозавр перепрыгнул через реку. Как же вы туда доберётесь?.. Возможно, вам удастся построить мост. Я верю в вас — вы смелые и умные! Без вас мне не справиться.")
        photo = FSInputFile("/home/armodua/python/tg_bot/kusti.jpg")
        await message.answer_photo(photo=photo)
    elif text == "4":
        video = FSInputFile("/home/armodua/python/tg_bot/Professor-4.mp4")
        await message.answer_video(video=video, caption="Невероятно! Вы перебрались! Но динозавр становится всё опаснее. Я спрятал для вас оружие неподалёку — оно может пригодиться. Я отправлю координаты. Только будьте осторожны!")
        photo = FSInputFile("/home/armodua/python/tg_bot/most.jpg")
        await message.answer_photo(photo=photo)
    elif text == "5":
        video = FSInputFile("/home/armodua/python/tg_bot/Professor-5.mp4")
        await message.answer_video(video=video, caption="Отлично, вы нашли оружие. Но оно без патронов. Чтобы получить их, вам придётся выполнить важное задание. Слушайте внимательно — это будет непросто!")
    elif text == "6":
        video = FSInputFile("/home/armodua/python/tg_bot/Professor-6.mp4")
        await message.answer_video(video=video, caption="Прекрасно, вы справились! Теперь вы готовы к финальной миссии. Я подключился к GPS-спутнику над Ройхенбахом и обнаружил последнее местоположение динозавра. Срочно направляйтесь туда! Это наш шанс остановить его!")
        await message.answer("https://www.google.com/maps?q=48.7120690,9.4598387")
    elif text == "7":
        video = FSInputFile("/home/armodua/python/tg_bot/Professor-7.mp4")
        await message.answer_video(video=video, caption="Ура! Вы нашли и победили моего динозавра! Спасибо вам, храбрые охотники! Вы настоящие герои, я горжусь вами! Миссия завершена, а я наконец-то могу выдохнуть. До новых встреч!")

#zapuskaet bota, proveryaet nali4ie obnovleniy, peredaem syuda bot, doljen bit asinhronnim
async def main():
    await dp.start_polling(bot) 

#zapusk funk 4erez asycio nujen
asyncio.run(main())
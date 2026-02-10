import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

TOKEN = "8065395810:AAGu-z80uRXStu26X-b-AqqI7TTqS-JTsrk"

bot = Bot(token=TOKEN)
dp = Dispatcher()

# ---------- КНОПКИ ----------

TASK_ORDER = [
    "1", "2", "3", "4", "5", "6",
    "7", "8", "9", "10", "11", "12",
    "13.1", "13.2", "14", "15", "16"
]

def main_menu():
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text=f"Задание {t}")] for t in TASK_ORDER],
        resize_keyboard=True
    )

def task_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Тренироваться по этому заданию")],
            [KeyboardButton(text="Главное меню")]
        ],
        resize_keyboard=True
    )
def training_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Показать ответ")],
            [KeyboardButton(text="Следующее задание")],
            [KeyboardButton(text="Главное меню")]
        ],
        resize_keyboard=True
    )

# ---------- ВИДЕО (file_id) ----------

VIDEOS = {
    "1": "BAACAgIAAxkBAAIBuml3uZpRvlJYdYmurvS16xNHMGGVAALOkgACw3XBS7ftJOtzwGdGOAQ",
    "2": "BAACAgIAAxkBAAIC02l5JJao6kTWpp5CSwEY7smHJ5beAAJXnQACvGfIS6qv9PGGXsi9OAQ",
    "3": "BAACAgIAAxkBAAIC1Wl5L4EWCUTX_ZoQf6kE53XR9oGNAAKjnQACvGfIS_5dVYrZe6CpOAQ",
    "4": "BAACAgIAAxkBAAIC12l6K5TsmNWyFzhpJDRxttyrZMPsAAIZlQACaVDRS22qD2QKYVQ-OAQ",
    "5": "BAACAgIAAxkBAAIC2Wl6N9rp1RUnNmSken5Fq3bnTKO1AAJTlgACaVDRSxd9ya7haAHqOAQ",
    "6": "BAACAgIAAxkBAAIC22l6T7HFo1IJ8J5friTJHXVGnN05AALpmAACaVDRSz93uxYIAaT_OAQ",
    "7": "BAACAgIAAxkBAAIC32l6Y0A6bVvCAr5C4e4FL9z2Man3AAL_mQACaVDRS42Iz6HDXrvlOAQ",
    "8": "BAACAgIAAxkBAAIC4Wl6dIXcTLfGmds1pRco8wEWgtonAAKQmgACaVDRS-eP2c7pSiTtOAQ",
    "9": "BAACAgIAAxkBAAIDQ2l6i2YtIrgAAVGcLKWqPR56ceP4RgACQJsAAmlQ0UsGtc5-gkwlPjgE",
    "10": "BAACAgIAAxkBAAIC3Wl6XLlDpTxUmuU18joK8r_skfTPAAKrmQACaVDRSy3UinnDJzoTOAQ",
    "11": "BAACAgIAAxkBAAIDRWl6lZaDBm_PYCRAUcuN96W42L5GAAKSmwACaVDRS9h9XvyyL7e6OAQ",
    "12": "BAACAgIAAxkBAAIDRWl6lZaDBm_PYCRAUcuN96W42L5GAAKSmwACaVDRS9h9XvyyL7e6OAQ",
    "13.1": "BAACAgIAAxkBAAIDR2l6mX6VHGaxk6R4tIz5JpHxLtUnAAK_mwACaVDRS_zHZOBT8T66OAQ",
    "13.2": "BAACAgIAAxkBAAIDSWl6nVulWsNxmlPfKn1cRzOexcmVAALNmwACaVDRSyfvwDp76T3dOAQ",
    "14": "BAACAgIAAxkBAAIDS2l6pJIpV6V_s6X5HYIcW3XJo0isAALjmwACaVDRSy5EdIFR98rqOAQ",
    "15": "BAACAgIAAxkBAAIDTWl6rF3m31T27Ax1QEaGIbwoaxGcAALtmwACaVDRSxPPEm3LLSRHOAQ",
    "16": "BAACAgIAAxkBAAIDT2l6uGytIxe5WB5jG4XV-QAB577zPAAC_psAAmlQ0UtgaaTgGzCoLDgE",
}

# ---------- ВОПРОСЫ ----------

TASKS = {
    "1": [
        {"q": "В одной из кодировок UTF-16 каждый символ кодируется 16 битами. Гриша написал текст (в нем нет лишних пробелов):\n«Лось, хомяк, косуля, кенгуру, капибара, бинтуронг, гиппопотам— животные».\nУченик вычеркнул из списка название одного из животных. Заодно он вычеркнул ставшие лишними запятые и пробелы— два пробела не должны идти подряд.\nПри этом размер нового предложения в данной кодировке оказался на 22 байта меньше, чем размер исходного предложения. Напишите в ответе вычеркнутое название животного.", "a": ["Бинтуронг"]},
        {"q": "В одной из кодировок Unicode каждый символ кодируется 16 битами. Вова написал текст (в нем нет лишних пробелов):\n«Алый, синий, фуксия, красный, янтарный, оранжевый, фиолетовый, канареечный, баклажановый— цвета».\nУченик вычеркнул из списка название одного цвета. Заодно он вычеркнул ставшие лишними запятые и пробелы — два пробела не должны идти подряд.\nПри этом размер нового предложения в данной кодировке оказался на 12 байт меньше, чем размер исходного предложения. Напишите в ответе вычеркнутое название цвета.", "a": ["алый","Алый"]},
        {"q": "В кодировке КОИ-8 каждый символ кодируется 8 битами. Андрей написал текст (в нем нет лишних пробелов):\n«Чад, Куба, Катар, Швеция, Эстония, Танзания, Сальвадор — страны».\nУченик вычеркнул из списка название одной из стран. Заодно он вычеркнул ставшие лишними запятые и пробелы — два пробела не должны идти подряд.\nПри этом размер нового предложения в данной кодировке оказался на 11 байтов меньше, чем размер исходного предложения. Напишите в ответе вычеркнутое название страны.", "a": ["Сальвадор"]},
        {"q": "В кодировке КОИ-8 каждый символ кодируется 8 битами. Паша написал текст (в нем нет лишних пробелов):\n«Аки, Бали, Банда, Сибуян, Камотес, Лабрадор, Линкольна — моря».\nУченик вычеркнул из списка название одного из морей. Заодно он вычеркнул ставшие лишними запятые и пробелы — два пробела не должны идти подряд.\nПри этом размер нового предложения в данной кодировке оказался на 7 байтов меньше, чем размер исходного предложения. Напишите в ответе вычеркнутое название моря.", "a": ["Банда","банда"]},
        {"q": "В кодировке КОИ-8 каждый символ кодируется 8 битами. Лена написала текст (в нем нет лишних пробелов):\n«Ява, Куба, Лусон, Маражо, Суматра, Сулавеси, Эспаньола — острова».\nУченица вычеркнула из списка название одного из островов. Заодно она вычеркнула ставшие лишними запятые и пробелы — два пробела не должны идти подряд.\nПри этом размер нового предложения в данной кодировке оказался на 9 байтов меньше, чем размер исходного предложения. Напишите в ответе вычеркнутое название острова.", "a": ["Суматра","суматра"]}
    ],
    "2": [
        {"q": "Напиши ответ.", "a": ["бить","БИТЬ"],"image":"AgACAgIAAxkBAAIC42l6dl49GHWOAAGsO77drYnLpRVGXwAC3RFrGwo_0Ev7a-ZIej1WXgEAAwIAA3kAAzgE"},
        {"q": "Напиши ответ.", "a": ["дата","ДАТА"],"image":"AgACAgIAAxkBAAIC5Wl6dnLPcBp0QKIhEcSPMf7WQO_hAAKHEmsbaVDRSxjeZ7mc1aMbAQADAgADeQADOAQ"},
        {"q": "Напиши ответ.", "a": ["АДЛТДДТАТ","адлтддтат"],"image":"AgACAgIAAxkBAAIC52l6doGxXSP9yPyw8ZPGyBOsjbu7AAKIEmsbaVDRS9sDOs8o8CBaAQADAgADeQADOAQ"},
        {"q": "Напиши ответ.", "a": ["НОС","нос"],"image":"AgACAgIAAxkBAAIC6Wl6dpwOLBUNg3lLTfmVxCp_TZV1AAKJEmsbaVDRS2k9l6VJ59Z6AQADAgADeQADOAQ"},
        {"q": "Напиши ответ.", "a": ["мннрл","МННРЛ"],"image":"AgACAgIAAxkBAAIC62l6dqpAwAwvsIxlWRlb_DIF2IYiAAKKEmsbaVDRS-WZYQZF0aeZAQADAgADeQADOAQ"},
    ],
    "3": [
        {"q": "Напишите наибольшее целое число x, для которого истинно высказывание:\n\nНЕ (X <= 15) И (X < 20).", "a": ["19"]},
        {"q": "Напишите наибольшее целое число x, для которого истинно высказывание:\n\nНЕ (X <= 10) И НЕ (X > 16)", "a": ["16"]},
        {"q": "Напишите наибольшее целое число x, для которого истинно высказывание:\n\nНЕ (X четное) И НЕ (X >= 7).", "a": ["5"]},
        {"q": "Напишите наибольшее трехзначное число x, для которого истинно высказывание:\n\nНЕ (первая цифра нечетная) И НЕ (x делится на 3).", "a": ["899"]},
        {"q": "Напишите наибольшее целое число x, для которого истинно высказывание:\n\nНЕ (X <= 11) И НЕ (X >= 17) И (X нечетное).", "a": ["15"]},
        {"q": "Дано четыре числа: 638, 442, 357, 123. Для какого из приведенных чисел истинно высказывание:\n\nНЕ (Первая цифра четная) И (Сумма цифр четная).", "a": ["123"]},
    ],
    "4": [
        {"q": "Напиши ответ.", "a": ["6"],"image":"AgACAgIAAxkBAAIGV2mJ_m7Ju5awvVM4021CV7Lrktx4AALkE2sbHtdRSBI1cYeCkLDKAQADAgADeQADOgQ"},
        {"q": "Напиши ответ.", "a": ["9"],"image":"AgACAgIAAxkBAAIGWWmJ_n2RlIAuwsnE78ljlVwnrM74AALlE2sbHtdRSL5FZUB2GaEkAQADAgADeQADOgQ"},
        {"q": "Напиши ответ.", "a": ["10"],"image":"AgACAgIAAxkBAAIGW2mJ_omoE0FLO1bezIFItAzGeKxaAALmE2sbHtdRSAABryd4fqitAAEBAAMCAAN5AAM6BA"},
        {"q": "Напиши ответ.", "a": ["6"],"image":"AgACAgIAAxkBAAIGXWmJ_qJ1uaFJK1fhBU8PVKpEkbqXAALnE2sbHtdRSI6MX7_uPYYiAQADAgADeQADOgQ"},
        {"q": "Напиши ответ.", "a": ["6"],"image":"AgACAgIAAxkBAAIGX2mJ_rKSpkubtt81z9SoRHYW9txOAALpE2sbHtdRSOmiMdnJe7mqAQADAgADeQADOgQ"},
    ],
    "5": [
        {"q": "Напиши ответ.", "a": ["10"],"image":"AgACAgIAAxkBAAIGYWmKAAEYYI_9alLizBXHwc3NZZYHOgAC9hNrGx7XUUgklxaJ96l07AEAAwIAA3kAAzoE"},
        {"q": "Напиши ответ.", "a": ["5"],"image":"AgACAgIAAxkBAAIGY2mKAAFkcIJ_vBAaKxSUhalqw0F56QAC-BNrGx7XUUhjf0-dbE_X-AEAAwIAA3kAAzoE"},
        {"q": "Напиши ответ.", "a": ["13"],"image":"AgACAgIAAxkBAAIGZWmKAAGAR_owGvxTryz7Y03M26IOlgAC-hNrGx7XUUhtawKdWkmNlgEAAwIAA3kAAzoE"},
        {"q": "Напиши ответ.", "a": ["6"],"image":"AgACAgIAAxkBAAIGZ2mKAAGVZkxqKqvLyDzMxstt4GQ0qAAC_BNrGx7XUUgkbVHQcsx59QEAAwIAA3kAAzoE"},
        {"q": "Напиши ответ.", "a": ["5"],"image":"AgACAgIAAxkBAAIGaWmKAAGh4v6r-txvOng06eZoIE31wQAC_RNrGx7XUUgphO9mw1EJzgEAAwIAA3kAAzoE"},
    ],
    "6": [
        {"q": "Напиши ответ.", "a": ["5"],"image":"AgACAgIAAxkBAAIGbWmKArnCvSVx6i2cUT_YBTWVMpB8AAIKFGsbHtdRSDDzNQ-fyDkhAQADAgADeAADOgQ"},
        {"q": "Напиши ответ.", "a": ["7"],"image":"AgACAgIAAxkBAAIGcWmKAtmFiXjruQLGt1rJdg_z1aFcAAINFGsbHtdRSNc2PX0X6Yq7AQADAgADeAADOgQ"},
        {"q": "Напиши ответ.", "a": ["4"],"image":"AgACAgIAAxkBAAIGc2mKAucb5dkw6AX6KBXu-OCbqeUzAAIPFGsbHtdRSFSQLD5z2iFdAQADAgADeAADOgQ"},
        {"q": "Напиши ответ.", "a": ["8"],"image":"AgACAgIAAxkBAAIGdWmKAv3Lt5UJ5Kgeob6f33uYbz1lAAIQFGsbHtdRSHb44dVof8nNAQADAgADeAADOgQ"},
        {"q": "Напиши ответ.", "a": ["3"],"image":"AgACAgIAAxkBAAIGd2mKAwvAw286bi30eCEs3DskvvhVAAIRFGsbHtdRSMZR4-GeMp-WAQADAgADeAADOgQ"},
    ],
    "7": [
        {"q": "Напиши ответ.", "a": ["ВБГЕДЖА"], "image": "AgACAgIAAxkBAAIGeWmKNN4N0UfriYj_mNx1bxQHfe9pAAIoFmsbHtdRSHxWsfXbX1rkAQADAgADeAADOgQ"},
        {"q": "Напиши ответ.", "a": ["ЖГБЕВДА"], "image": "AgACAgIAAxkBAAIGe2mKNOnvBkWhw1lCPCqMEGDbzf0QAAIpFmsbHtdRSKLueSLuKEH6AQADAgADeAADOgQ"},
        {"q": "Напиши ответ.", "a": ["БАГВ"], "image": "AgACAgIAAxkBAAIGfWmKNPhfdHoXQV2vStaduGS3M8MEAAIqFmsbHtdRSPCBzetJLp8aAQADAgADeAADOgQ"},
        {"q": "Напиши ответ.", "a": ["ЖБАЕГВД"], "image": "AgACAgIAAxkBAAIGf2mKNQiO5OgGblqpOhk78P-ke7r8AAIrFmsbHtdRSCeSTMEZqAABJwEAAwIAA3gAAzoE"},
        {"q": "Напиши ответ.", "a": ["БДВАГЖЕ"], "image": "AgACAgIAAxkBAAIGgWmKNRj3r94AAe04PwoLNA-r9UAKzAACLBZrGx7XUUiSr0I8z8_s5AEAAwIAA3gAAzoE"},
    ],
    "8": [
        {"q": "Напиши ответ.", "a": ["20"], "image": "AgACAgIAAxkBAAIGg2mKNZD53qTpQzchn8X3HvxXSduzAAIxFmsbHtdRSOJOpqkNWOWsAQADAgADeAADOgQ"},
        {"q": "Напиши ответ.", "a": ["5400"], "image": "AgACAgIAAxkBAAIGhWmKNZX2HwUgty8V43mRfxMzTFCoAAIyFmsbHtdRSHEMQIdwjb-2AQADAgADeAADOgQ"},
        {"q": "Напиши ответ.", "a": ["100"], "image": "AgACAgIAAxkBAAIGh2mKNar4GZLhf1I5hrmr0e6dWEgLAAI0FmsbHtdRSIdd39rmaXelAQADAgADeQADOgQ"},
        {"q": "Напиши ответ.", "a": ["4000"], "image": "AgACAgIAAxkBAAIGiWmKNa9hKsVqnYocydf3tglZpGokAAI1FmsbHtdRSKr4IL8L1sPJAQADAgADeAADOgQ"},
        {"q": "Напиши ответ.", "a": ["2300"], "image": "AgACAgIAAxkBAAIGi2mKNcMYQSBedeaBKqdWrscp0aFIAAI2FmsbHtdRSBKJDR2meKgsAQADAgADeAADOgQ"},
    ],
    "9": [
        {"q": "Напиши ответ.", "a": ["22"], "image": "AgACAgIAAxkBAAIGjWmKNpZzSnIalkGXYU7UFKKUuSYlAAI9FmsbHtdRSAc0dOj8PwLgAQADAgADeAADOgQ"},
        {"q": "Напиши ответ.", "a": ["6"], "image": "AgACAgIAAxkBAAIGjmmKNpuvxQ3jfybu0i8qlQkTQIg6AAI_FmsbHtdRSBWpxiADtDB3AQADAgADeAADOgQ"},
        {"q": "Напиши ответ.", "a": ["19"], "image": "AgACAgIAAxkBAAIGlWmKNsUTipY8wix0eeh2qeUAASWXiwACQRZrGx7XUUiG8eHbYda02QEAAwIAA3gAAzoE"},
        {"q": "Напиши ответ.", "a": ["26"], "image": "AgACAgIAAxkBAAIGl2mKNtP0zktlY6DAz-F2vpIBmzhxAAJCFmsbHtdRSP-fwu4EvC0CAQADAgADeAADOgQ"},
        {"q": "Напиши ответ.", "a": ["14"], "image": "AgACAgIAAxkBAAIGmWmKNuC_gujXeEmLnYXNWm7IfJY-AAJDFmsbHtdRSB2T73Aruh5HAQADAgADeAADOgQ"},
    ],
    "10": [
        {"q": "Переведите число 100 из десятичной системы счисления в двоичную систему счисления. Сколько единиц содержит полученное число? В ответе укажите одно число— количество единиц.", "a": ["3"], "image": ""},
        {"q": "Напиши ответ.", "a": ["6"], "image": "AgACAgIAAxkBAAIGm2mKN8CvZyjX1D3IVhh23TsY7ruoAAJKFmsbHtdRSJ07nNJr9XRRAQADAgADeAADOgQ"},
        {"q": "Напиши ответ.", "a": ["7"], "image": "AgACAgIAAxkBAAIGnWmKN8z1_UjGQWzhvrvomlhGXQafAAJLFmsbHtdRSEsOr2EGJQ_ZAQADAgADeAADOgQ"},
        {"q": "Напиши ответ.", "a": ["3"], "image": "AgACAgIAAxkBAAIGn2mKN91jA8gB211OLjyW_7KRI5PMAAJMFmsbHtdRSNlKxhodsNZlAQADAgADeAADOgQ"},
        {"q": "Напиши ответ.", "a": ["2"], "image": "AgACAgIAAxkBAAIGoWmKN-hw7taHB_QDA6OMXq8QtsN4AAJNFmsbHtdRSHlMA_4hRoPrAQADAgADeAADOgQ"},
    ],
    "11": [
        {"q": "Для тренировки по этому заданию лучше перейти на сайт по ссылке https://inf-oge.sdamgia.ru/", "a": ["ок"], "image": "AgACAgIAAxkBAAIGz2mKQA9fZvynX9uhKlXljNTOQ3IOAAK5FmsbHtdRSOB9jrd39JGhAQADAgADeQADOgQ"},
    ],
    "12": [
        {"q": "Для тренировки по этому заданию лучше перейти на сайт по ссылке https://inf-oge.sdamgia.ru/", "a": ["ок"],"image": "AgACAgIAAxkBAAIGz2mKQA9fZvynX9uhKlXljNTOQ3IOAAK5FmsbHtdRSOB9jrd39JGhAQADAgADeQADOgQ"},
    ],
    "13.1": [
        {"q": "Для тренировки по этому заданию лучше перейти на сайт по ссылке https://inf-oge.sdamgia.ru/", "a": ["ок"],"image": "AgACAgIAAxkBAAIGz2mKQA9fZvynX9uhKlXljNTOQ3IOAAK5FmsbHtdRSOB9jrd39JGhAQADAgADeQADOgQ"},
    ],
    "13.2": [
        {"q": "Для тренировки по этому заданию лучше перейти на сайт по ссылке https://inf-oge.sdamgia.ru/", "a": ["ок"],"image": "AgACAgIAAxkBAAIGz2mKQA9fZvynX9uhKlXljNTOQ3IOAAK5FmsbHtdRSOB9jrd39JGhAQADAgADeQADOgQ"},
    ],
    "14": [
        {"q": "Для тренировки по этому заданию лучше перейти на сайт по ссылке https://inf-oge.sdamgia.ru/", "a": ["ок"],"image": "AgACAgIAAxkBAAIGz2mKQA9fZvynX9uhKlXljNTOQ3IOAAK5FmsbHtdRSOB9jrd39JGhAQADAgADeQADOgQ"},
    ],
    "15": [
        {"q": "Для тренировки по этому заданию лучше перейти на сайт по ссылке https://inf-oge.sdamgia.ru/", "a": ["ок"],"image": "AgACAgIAAxkBAAIGz2mKQA9fZvynX9uhKlXljNTOQ3IOAAK5FmsbHtdRSOB9jrd39JGhAQADAgADeQADOgQ"},
    ],
    "16": [
        {"q": "Для тренировки по этому заданию лучше перейти на сайт по ссылке https://inf-oge.sdamgia.ru/", "a": ["ок"],"image": "AgACAgIAAxkBAAIGz2mKQA9fZvynX9uhKlXljNTOQ3IOAAK5FmsbHtdRSOB9jrd39JGhAQADAgADeQADOgQ"},
    ],
}

# ---------- СОСТОЯНИЯ ----------

user_selected_task = {}
user_training = {}
user_task_index = {}

# ---------- ХЭНДЛЕРЫ ----------

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer(
        "👋Привет!\nЯ бот для подготовки к ОГЭ по информатике.\n✨Моя главная задача - помочь тебе,чтоб ты потренировался здесь и в дальнейшем сам мог готовиться к экзамену, дать тебе первоначальные знания по теме.\n✅Под твоей клавиатурой появились кнопки ,ты можешь выбрать интересующее тебя задание и увидеть видео-обьяснение, как его делать(также вариации этих заданий) от опытных преподователей.",
        reply_markup=main_menu()
    )

@dp.message()
async def handler(message: types.Message):
    user_id = message.from_user.id
    text = message.text

    # --- Главное меню ---
    if text == "Показать ответ" and user_training.get(user_id):
        task_key = user_selected_task[user_id]
        idx = user_task_index[user_id]
        correct = TASKS[task_key][idx]["a"]


        if isinstance(correct, list):
            answer_text = ", ".join(correct)
        else:
            answer_text = correct

        await message.answer(
            f"📌 Правильный ответ:\n{answer_text}"
        )
        return

        # --- Следующее задание ---
    if text == "Следующее задание" and user_training.get(user_id):
        task_key = user_selected_task[user_id]
        idx = user_task_index[user_id] + 1

        if idx >= len(TASKS[task_key]):
            await message.answer(
                "✅ Тренировка завершена!,https://inf-oge.sdamgia.ru/   <---Это место, где ты можешь продолжить тренироваться!",
                reply_markup=main_menu()
            )
            user_selected_task.pop(user_id)
            user_training.pop(user_id)
            user_task_index.pop(user_id)
        else:
            user_task_index[user_id] = idx
            await send_question(message, user_id)
        return

    if text == "Главное меню":
        user_selected_task.pop(user_id, None)
        user_training.pop(user_id, None)
        user_task_index.pop(user_id, None)
        await message.answer("🏠 Главное меню,выбери задание под клавиатурой", reply_markup=main_menu())
        return

    # --- Выбор задания ---
    if text and text.startswith("Задание "):
        task_key = text.replace("Задание ", "")

        if task_key not in VIDEOS:
            return

        user_selected_task[user_id] = task_key
        user_training[user_id] = False

        await message.answer_video(
            video=VIDEOS[task_key],
            caption=f"📘 Объяснение задания {task_key}",
            reply_markup=task_menu()
        )
        return

    # --- Начало тренировки ---
    if text == "Тренироваться по этому заданию" and user_id in user_selected_task:
        user_training[user_id] = True
        user_task_index[user_id] = 0
        await send_question(message, user_id)
        return

    # --- Проверка ответа ---
    if user_training.get(user_id):
        task_key = user_selected_task[user_id]
        idx = user_task_index[user_id]
        correct = TASKS[task_key][idx]["a"]

        user_answer = text.strip().lower()
        correct_answers = [a.lower() for a in correct]

        if user_answer in correct_answers:
            await message.answer("🎉Правильный ответ!🔥")

            idx += 1
            if idx >= len(TASKS[task_key]):
                await message.answer(
                    "✅ Тренировка завершена!,https://inf-oge.sdamgia.ru/   <---Это место, где ты можешь продолжить тренироваться!",
                    reply_markup=main_menu()
                )
                user_selected_task.pop(user_id)
                user_training.pop(user_id)
                user_task_index.pop(user_id)
            else:
                user_task_index[user_id] = idx
                await send_question(message, user_id)
        else:
            await message.answer("❌ Неправильно. Попробуй ещё раз 🙂")




# ---------- ВОПРОС ----------

async def send_question(message, user_id):
    task_key = user_selected_task[user_id]
    idx = user_task_index[user_id]
    task = TASKS[task_key][idx]

    # если в задании есть картинка
    if "image" in task:
        await message.answer_photo(
            photo=task["image"],
            caption=f"🧠Следующее задание:\n{task['q']}",
            reply_markup=training_menu()
        )
    else:
        await message.answer(
            f"🧠Следующее задание:\n{task['q']}",
            reply_markup=training_menu()
        )

# ---------- ЗАПУСК ----------

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
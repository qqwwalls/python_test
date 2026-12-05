UNESCO_URL = 'https://whc.unesco.org/en/list/1703/'
ADMINISTRATION_URL = (
    'https://oda.od.gov.ua/ua/news/'
    'v-odesi-predstavili-sergiya-lisaka-nachalnika-novoutvorenoyi-miskoyi-vijskovoyi-administracziyi'
)

NEWS = [
    {
        'date': '16 жовтня 2025',
        'datetime': '2025-10-16',
        'category': 'Місто',
        'title': 'В Одесі представили очільника міської військової адміністрації',
        'text': 'Сергія Лисака представили на посаді начальника новоутвореної Одеської міської військової адміністрації.',
        'source': ADMINISTRATION_URL,
        'source_name': 'Одеська ОДА',
    },
    {
        'date': '25 січня 2023',
        'datetime': '2023-01-25',
        'category': 'Спадщина',
        'title': 'Історичний центр Одеси включили до списку ЮНЕСКО',
        'text': 'Історичний центр міста отримав статус об’єкта Світової спадщини. До нього належать вулиці, площі та архітектурні ансамблі біля моря.',
        'source': UNESCO_URL,
        'source_name': 'ЮНЕСКО',
    },
]

MANAGEMENT = [
    {
        'name': 'Сергій Лисак',
        'role': 'Начальник міської військової адміністрації',
        'text': 'Офіційне представлення на посаді відбулося 16 жовтня 2025 року.',
        'source': ADMINISTRATION_URL,
    },
    {
        'name': 'Ігор Коваль',
        'role': 'Секретар Одеської міської ради',
        'text': 'Представник міської ради. Відомості наведено за повідомленням Одеської ОДА від 16 жовтня 2025 року.',
        'source': ADMINISTRATION_URL,
    },
]

FACTS = [
    {'value': 'Чорне море', 'title': 'Місто біля води', 'text': 'Одеса розташована на українському узбережжі Чорного моря.'},
    {'value': '2023', 'title': 'Світова спадщина', 'text': 'Рік включення історичного центру до списку ЮНЕСКО.'},
    {'value': '618,54 га', 'title': 'Історичний центр', 'text': 'Площа об’єкта Світової спадщини за даними ЮНЕСКО.'},
    {'value': 'XIX століття', 'title': 'Порт і культура', 'text': 'Торгівля сприяла розвитку міста та взаємодії багатьох культур.'},
]

CONTACTS = [
    {'number': '15-35', 'phone': '1535', 'name': 'Міський контакт-центр', 'text': 'Звернення щодо роботи міських служб.'},
    {'number': '112', 'phone': '112', 'name': 'Єдина екстрена служба', 'text': 'Допомога у надзвичайних ситуаціях.'},
    {'number': '101', 'phone': '101', 'name': 'Рятувальники', 'text': 'Пожежі та рятувальні роботи.'},
    {'number': '102', 'phone': '102', 'name': 'Поліція', 'text': 'Загрози безпеці та правопорушення.'},
    {'number': '103', 'phone': '103', 'name': 'Екстрена медична допомога', 'text': 'Невідкладна допомога при загрозі життю.'},
    {'number': '104', 'phone': '104', 'name': 'Аварійна газова служба', 'text': 'Витік газу та аварійні ситуації.'},
]

PEOPLE = [
    {
        'name': 'Ілля Мечников',
        'profession': 'Наука',
        'text': 'Біолог та один із засновників імунології, лауреат Нобелівської премії 1908 року. Працював професором університету в Одесі.',
        'source': 'https://www.nas.gov.ua/en/about-nas/awards-nas/premiyi/premiya-imeni-mecnikova-illi-illica',
    },
    {
        'name': 'Кіра Муратова',
        'profession': 'Кіно',
        'text': 'Режисерка, яка розпочала роботу на Одеській кіностудії у 1961 році. Її фільм «Короткі зустрічі» вийшов у 1967 році.',
        'source': 'https://www.odesafilmstudio.com.ua/uk/news/archive/rezhiser-odeskoji-kinostudiji-uvijshla-v-top-100-najvplivovishikh-zhinok-ukrajini',
    },
]

PHOTOS = [
    {
        'image': 'city/images/arcadia.jpg',
        'title': 'Аркадія',
        'date': '1900-ті роки',
        'credit': 'Автор не зазначений',
        'source': 'https://commons.wikimedia.org/wiki/File:CP_Odessa_Arcadia_C1900_1.JPG',
    },
    {
        'image': 'city/images/lighthouse.jpg',
        'title': 'Воронцовський маяк',
        'date': 'Кінець XIX — початок XX століття',
        'credit': 'Автор не зазначений; скан Odessaukrain',
        'source': 'https://commons.wikimedia.org/wiki/File:Odessa_Lighthouse2.jpg',
    },
    {
        'image': 'city/images/cathedral.jpg',
        'title': 'Спасо-Преображенський собор',
        'date': 'Близько 1900 року',
        'credit': 'Stengel & Co, Dresden',
        'source': 'https://commons.wikimedia.org/wiki/File:Odessa_old_CP_Dome_Cathedrale.jpg',
    },
]

"""Генерация презентации по физике для 7 класса на тему "Космос".

Запуск:
    python3 build_presentation.py

Результат: файл `Физика_7_класс_Космос.pptx` рядом со скриптом.
"""

from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.util import Emu, Pt

# --- Палитра в космической тематике ---
COLOR_BG_DARK = RGBColor(0x0B, 0x1E, 0x3F)       # глубокий тёмно-синий
COLOR_BG_DEEP = RGBColor(0x05, 0x10, 0x25)       # почти чёрный
COLOR_ACCENT = RGBColor(0xFF, 0xD7, 0x00)        # жёлтый (звезда)
COLOR_ACCENT2 = RGBColor(0x4F, 0xC3, 0xF7)       # светло-голубой
COLOR_TEXT = RGBColor(0xFF, 0xFF, 0xFF)
COLOR_TEXT_MUTED = RGBColor(0xCF, 0xD8, 0xDC)

SLIDE_W = Emu(12192000)   # 13.333"
SLIDE_H = Emu(6858000)    # 7.5"


def add_background(slide, top_color=COLOR_BG_DARK, bottom_color=COLOR_BG_DEEP):
    """Тёмный фон с эффектом градиента (две перекрывающиеся прямоугольные плашки)
    и декоративные звёзды по углам."""
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SLIDE_W, SLIDE_H)
    bg.line.fill.background()
    bg.fill.solid()
    bg.fill.fore_color.rgb = top_color

    # Имитируем градиент: внизу слайда более тёмная плашка.
    bottom = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE,
                                    0, Emu(3500000), SLIDE_W, Emu(3500000))
    bottom.line.fill.background()
    bottom.fill.solid()
    bottom.fill.fore_color.rgb = bottom_color

    # Декоративные «звёзды» — небольшие белые овалы в углу.
    star_positions = [
        (Emu(800000), Emu(400000), Emu(60000)),
        (Emu(1500000), Emu(900000), Emu(40000)),
        (Emu(2300000), Emu(500000), Emu(50000)),
        (Emu(11200000), Emu(700000), Emu(70000)),
        (Emu(10500000), Emu(1200000), Emu(40000)),
        (Emu(11700000), Emu(1500000), Emu(50000)),
        (Emu(600000), Emu(6200000), Emu(50000)),
        (Emu(1700000), Emu(6400000), Emu(40000)),
        (Emu(11400000), Emu(6300000), Emu(60000)),
    ]
    for x, y, s in star_positions:
        star = slide.shapes.add_shape(MSO_SHAPE.OVAL, x, y, s, s)
        star.line.fill.background()
        star.fill.solid()
        star.fill.fore_color.rgb = RGBColor(0xFF, 0xFF, 0xFF)


def add_title(slide, text, *, size=40, color=COLOR_TEXT, top=Emu(350000),
              left=Emu(700000), width=Emu(10800000), height=Emu(900000)):
    box = slide.shapes.add_textbox(left, top, width, height)
    tf = box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.LEFT
    run = p.add_run()
    run.text = text
    run.font.size = Pt(size)
    run.font.bold = True
    run.font.color.rgb = color
    return box


def add_accent_bar(slide, top=Emu(1250000), left=Emu(700000),
                   width=Emu(900000), height=Emu(70000),
                   color=COLOR_ACCENT):
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    bar.line.fill.background()
    bar.fill.solid()
    bar.fill.fore_color.rgb = color


def add_bullets(slide, items, *, top=Emu(1500000), left=Emu(700000),
                width=Emu(10800000), height=Emu(4800000),
                size=22, color=COLOR_TEXT, line_spacing=1.25):
    box = slide.shapes.add_textbox(left, top, width, height)
    tf = box.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = PP_ALIGN.LEFT
        p.line_spacing = line_spacing
        run = p.add_run()
        run.text = f"•  {item}"
        run.font.size = Pt(size)
        run.font.color.rgb = color


def add_footer(slide, text):
    box = slide.shapes.add_textbox(Emu(700000), Emu(6450000),
                                   Emu(10800000), Emu(300000))
    tf = box.text_frame
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.RIGHT
    run = p.add_run()
    run.text = text
    run.font.size = Pt(11)
    run.font.italic = True
    run.font.color.rgb = COLOR_TEXT_MUTED


def title_slide(prs, title, subtitle):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background(slide)

    # Жёлтая «планета» в правом нижнем углу.
    planet = slide.shapes.add_shape(MSO_SHAPE.OVAL,
                                    Emu(9700000), Emu(4400000),
                                    Emu(2400000), Emu(2400000))
    planet.line.fill.background()
    planet.fill.solid()
    planet.fill.fore_color.rgb = COLOR_ACCENT

    # Кольцо вокруг планеты.
    ring = slide.shapes.add_shape(MSO_SHAPE.OVAL,
                                  Emu(9300000), Emu(5100000),
                                  Emu(3200000), Emu(900000))
    ring.fill.background()
    ring.line.color.rgb = COLOR_ACCENT2
    ring.line.width = Pt(2)

    # Заголовок.
    box = slide.shapes.add_textbox(Emu(700000), Emu(2100000),
                                   Emu(8500000), Emu(2200000))
    tf = box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.LEFT
    run = p.add_run()
    run.text = title
    run.font.size = Pt(54)
    run.font.bold = True
    run.font.color.rgb = COLOR_TEXT

    # Подзаголовок.
    sub = slide.shapes.add_textbox(Emu(700000), Emu(3700000),
                                   Emu(8500000), Emu(900000))
    tfp = sub.text_frame
    tfp.word_wrap = True
    sp = tfp.paragraphs[0]
    sp.alignment = PP_ALIGN.LEFT
    srun = sp.add_run()
    srun.text = subtitle
    srun.font.size = Pt(22)
    srun.font.color.rgb = COLOR_ACCENT2

    # Полоса-акцент.
    add_accent_bar(slide, top=Emu(2000000), left=Emu(700000),
                   width=Emu(900000), height=Emu(70000))

    add_footer(slide, "Урок физики · 7 класс")


def content_slide(prs, title, bullets, footer="Физика · 7 класс · Космос"):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background(slide)
    add_title(slide, title)
    add_accent_bar(slide)
    add_bullets(slide, bullets)
    add_footer(slide, footer)
    return slide


def two_column_slide(prs, title, left_title, left_items, right_title, right_items,
                     footer="Физика · 7 класс · Космос"):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background(slide)
    add_title(slide, title)
    add_accent_bar(slide)

    def column(left_emu, header, items, header_color):
        # Заголовок колонки.
        box = slide.shapes.add_textbox(left_emu, Emu(1500000),
                                       Emu(5200000), Emu(600000))
        tf = box.text_frame
        p = tf.paragraphs[0]
        run = p.add_run()
        run.text = header
        run.font.size = Pt(24)
        run.font.bold = True
        run.font.color.rgb = header_color

        body = slide.shapes.add_textbox(left_emu, Emu(2100000),
                                        Emu(5200000), Emu(4200000))
        btf = body.text_frame
        btf.word_wrap = True
        for i, item in enumerate(items):
            p = btf.paragraphs[0] if i == 0 else btf.add_paragraph()
            p.line_spacing = 1.25
            run = p.add_run()
            run.text = f"•  {item}"
            run.font.size = Pt(20)
            run.font.color.rgb = COLOR_TEXT

    column(Emu(700000), left_title, left_items, COLOR_ACCENT)
    column(Emu(6400000), right_title, right_items, COLOR_ACCENT2)

    add_footer(slide, footer)
    return slide


def quote_slide(prs, quote, author, footer="Физика · 7 класс · Космос"):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background(slide, top_color=RGBColor(0x10, 0x2A, 0x55),
                  bottom_color=COLOR_BG_DEEP)

    box = slide.shapes.add_textbox(Emu(900000), Emu(2200000),
                                   Emu(10300000), Emu(2400000))
    tf = box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    run = p.add_run()
    run.text = f"«{quote}»"
    run.font.size = Pt(34)
    run.font.italic = True
    run.font.color.rgb = COLOR_TEXT

    auth = slide.shapes.add_textbox(Emu(900000), Emu(4700000),
                                    Emu(10300000), Emu(600000))
    atf = auth.text_frame
    ap = atf.paragraphs[0]
    ap.alignment = PP_ALIGN.CENTER
    arun = ap.add_run()
    arun.text = f"— {author}"
    arun.font.size = Pt(20)
    arun.font.color.rgb = COLOR_ACCENT

    add_footer(slide, footer)


def closing_slide(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background(slide)

    box = slide.shapes.add_textbox(Emu(700000), Emu(2700000),
                                   Emu(10800000), Emu(1500000))
    tf = box.text_frame
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    run = p.add_run()
    run.text = "Спасибо за внимание!"
    run.font.size = Pt(60)
    run.font.bold = True
    run.font.color.rgb = COLOR_TEXT

    sub = slide.shapes.add_textbox(Emu(700000), Emu(4100000),
                                   Emu(10800000), Emu(700000))
    tfp = sub.text_frame
    sp = tfp.paragraphs[0]
    sp.alignment = PP_ALIGN.CENTER
    srun = sp.add_run()
    srun.text = "Вопросы?  ✦  Космос ждёт исследователей."
    srun.font.size = Pt(22)
    srun.font.color.rgb = COLOR_ACCENT2

    # Несколько крупных «звёзд».
    for x, y, s in [
        (Emu(2500000), Emu(5500000), Emu(120000)),
        (Emu(9500000), Emu(5400000), Emu(150000)),
        (Emu(6000000), Emu(5800000), Emu(90000)),
    ]:
        star = slide.shapes.add_shape(MSO_SHAPE.STAR_5_POINT, x, y, s, s)
        star.line.fill.background()
        star.fill.solid()
        star.fill.fore_color.rgb = COLOR_ACCENT


def build():
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H

    title_slide(
        prs,
        "Физика и космос",
        "Что такое космос и как физика помогает его изучать",
    )

    content_slide(
        prs,
        "Что такое космос?",
        [
            "Космос (космическое пространство) — это всё, что находится за пределами атмосферы Земли.",
            "Граница космоса по международному соглашению — линия Кармана, около 100 км над уровнем моря.",
            "В космосе почти нет воздуха: это разрежённый вакуум.",
            "Звук в вакууме не распространяется — нужны частицы вещества.",
            "Свет и другое электромагнитное излучение проходят через вакуум свободно.",
        ],
    )

    content_slide(
        prs,
        "Солнечная система",
        [
            "В центре — звезда Солнце, вокруг неё движутся 8 планет.",
            "Планеты земной группы: Меркурий, Венера, Земля, Марс.",
            "Планеты-гиганты: Юпитер, Сатурн, Уран, Нептун.",
            "Также есть карликовые планеты (Плутон, Церера), астероиды, кометы и спутники.",
            "Все тела удерживаются возле Солнца силой всемирного тяготения.",
        ],
    )

    two_column_slide(
        prs,
        "Планеты: земная группа и гиганты",
        "Земная группа",
        [
            "Твёрдая поверхность из камня и металлов.",
            "Сравнительно небольшие размеры.",
            "Мало спутников или вообще нет.",
            "Пример: Земля, Марс.",
        ],
        "Газовые гиганты",
        [
            "Состоят в основном из газа (водород, гелий).",
            "Огромные размеры и масса.",
            "Много спутников и системы колец.",
            "Пример: Юпитер, Сатурн.",
        ],
    )

    content_slide(
        prs,
        "Солнце — наша звезда",
        [
            "Солнце — это раскалённый газовый шар, в основном из водорода и гелия.",
            "Температура поверхности около 6 000 °C, в центре — около 15 000 000 °C.",
            "В недрах Солнца идут термоядерные реакции — водород превращается в гелий.",
            "Энергия Солнца передаётся в космос излучением и доходит до Земли за ~8 минут.",
            "Без энергии Солнца жизнь на Земле была бы невозможна.",
        ],
    )

    content_slide(
        prs,
        "Гравитация — главная сила в космосе",
        [
            "Все тела во Вселенной притягиваются друг к другу — это закон всемирного тяготения (Ньютон).",
            "Чем больше масса тела, тем сильнее оно притягивает другие тела.",
            "Сила тяжести удерживает нас на Земле, а Луну — возле Земли.",
            "Сила тяготения Солнца удерживает планеты на их орбитах.",
            "На Луне сила тяжести в ~6 раз меньше, чем на Земле — там можно прыгать выше.",
        ],
    )

    content_slide(
        prs,
        "Невесомость",
        [
            "Невесомость — состояние, при котором тело не давит на опору.",
            "На МКС космонавты постоянно «падают» вокруг Земли вместе со станцией — поэтому парят.",
            "Это не значит, что в космосе нет силы тяжести: она там есть, но компенсируется движением.",
            "В невесомости вода собирается в шарики, а пламя свечи становится круглым.",
            "Длительная невесомость влияет на кости и мышцы — космонавты обязательно занимаются спортом.",
        ],
    )

    content_slide(
        prs,
        "Космические скорости",
        [
            "Первая космическая скорость ≈ 7,9 км/с — нужна, чтобы выйти на орбиту вокруг Земли.",
            "Вторая космическая скорость ≈ 11,2 км/с — нужна, чтобы покинуть Землю и улететь к другим планетам.",
            "Третья космическая скорость ≈ 16,7 км/с — позволяет покинуть Солнечную систему.",
            "Для сравнения: пассажирский самолёт летит со скоростью около 0,25 км/с.",
            "Такие скорости развивают многоступенчатые ракеты на реактивной тяге.",
        ],
    )

    content_slide(
        prs,
        "История освоения космоса",
        [
            "1957 год — СССР запустил первый искусственный спутник Земли «Спутник-1».",
            "1961 год — Юрий Гагарин совершил первый полёт человека в космос на корабле «Восток-1».",
            "1963 год — Валентина Терешкова стала первой женщиной-космонавтом.",
            "1969 год — американские астронавты впервые высадились на Луну (миссия «Аполлон-11»).",
            "С 1998 года на орбите работает Международная космическая станция (МКС).",
        ],
    )

    content_slide(
        prs,
        "Как космос изучают сегодня",
        [
            "Телескопы наблюдают далёкие звёзды и галактики — например, «Хаббл» и «Джеймс Уэбб».",
            "Космические зонды летают к планетам: «Вояджер», «Кассини», марсоходы Curiosity и Perseverance.",
            "Спутники Земли помогают предсказывать погоду, навигировать (GPS, ГЛОНАСС) и передавать связь.",
            "Учёные ищут признаки воды и жизни на других планетах и спутниках.",
            "Развивается коммерческая космонавтика — частные ракеты и многоразовые ступени.",
        ],
    )

    quote_slide(
        prs,
        "Земля — колыбель человечества, но нельзя вечно жить в колыбели.",
        "К. Э. Циолковский",
    )

    content_slide(
        prs,
        "Интересные факты",
        [
            "Один день на Венере длиннее, чем её год.",
            "Самая высокая гора Солнечной системы — Олимп на Марсе, высотой ~22 км.",
            "У Юпитера известно более 90 спутников.",
            "Свет от ближайшей к нам звезды (после Солнца) идёт около 4 лет.",
            "В космосе не слышно взрывов — звук не передаётся в вакууме.",
        ],
    )

    content_slide(
        prs,
        "Вопросы для повторения",
        [
            "Где проходит условная граница космоса?",
            "Почему в космосе нельзя услышать звук?",
            "Какая сила удерживает планеты возле Солнца?",
            "Что такое невесомость и почему она возникает на МКС?",
            "Какая скорость нужна, чтобы вывести спутник на орбиту Земли?",
            "Кто и когда первым полетел в космос?",
        ],
    )

    closing_slide(prs)

    out = Path(__file__).with_name("Физика_7_класс_Космос.pptx")
    prs.save(out)
    print(f"Saved: {out}")
    return out


if __name__ == "__main__":
    build()

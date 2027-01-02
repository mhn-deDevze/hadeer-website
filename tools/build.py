#!/usr/bin/env python3
"""Builds the static pages of customtentmakers.com.

Run from the repo root:  python3 tools/build.py
Every .html page in the root is generated from this file, so edit
content here and rebuild instead of editing the HTML by hand.
"""
import json
import os
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOMAIN = "https://customtentmakers.com"
NAME = "مؤسسه العنزي"
FULL_NAME = "مؤسسه العنزي بيوت شعر خيام مظلات"
PHONE_INTL = "+966551600310"
PHONE_SHOW = "055 160 0310"
WA = "https://wa.me/966551600310"
IG = "https://www.instagram.com/shanisha542"
IG_HANDLE = "@shanisha542"


def wa_link(text):
    return f"{WA}?text={quote(text)}"


# ------------------------------------------------------------------ images
IMG = {
    "black-hair-tent": ("بيت شعر أسود بواجهات زجاجية", 1152, 864),
    "striped-tent": ("بيت شعر مخطط بالأبيض والأسود في البر", 1600, 709),
    "majlis-interior-stripes": ("مجلس من الداخل بتشطيب مخطط وإضاءة سقف", 1200, 1600),
    "majlis-interior-red": ("مجلس داخلي بجدران حمراء وإضاءة مخفية", 1200, 1600),
    "royal-tent-night": ("خيمة ملكية بثلاث قمم مضاءة ليلًا", 1180, 1511),
    "royal-tent-entrance": ("مدخل خيمة ملكية بقمم بيضاء وممر مضاء", 1170, 1108),
    "glass-tent-night": ("خيمة ملكية بواجهات زجاجية مضاءة ليلًا", 1170, 855),
    "tent-night": ("خيمة بثلاث قمم في حديقة ليلًا", 1206, 1496),
    "modern-tent-dusk": ("خيمة حديثة بجوار فيلا وقت الغروب", 1600, 900),
    "desert-tent": ("خيمة في البر بواجهات زجاجية", 1170, 866),
    "glass-tent-garden": ("خيمة زجاجية على العشب", 900, 1600),
    "tent-palms": ("خيمة استراحة بين النخيل", 1600, 1200),
    "tent-villa-yard": ("خيمة أثناء التركيب في فناء فيلا", 1600, 1206),
    "car-parking-shade": ("مظلة مواقف سيارات بهيكل حديد", 1080, 1080),
    "car-shade-villa": ("مظلة سيارة أمام مبنى سكني", 1080, 1080),
    "pergola-shades": ("مظلات وبرجولات على سطح مبنى", 1080, 1080),
    "farm-tent": ("خيمة منتهية التركيب في مزرعة بين النخيل", 1200, 1600),
    "majlis-interior-lit": ("مجلس داخلي بإضاءة سقف وجدران بالأحمر والبيج", 1200, 1600),
    "striped-tent-garden": ("خيمة مخططة بواجهات زجاجية في حديقة", 720, 1280),
    "royal-striped-tent": ("خيمة ملكية بجوانب مخططة وقمم ذهبية", 1600, 709),
}
IMG2X = {"tent-villa-yard": [2600, 1960], "desert-tent": [2340, 1732], "royal-tent-entrance": [2340, 2216], "glass-tent-garden": [1462, 2600], "majlis-interior-red": [1950, 2600], "striped-tent": [2600, 1152], "majlis-interior-stripes": [1950, 2600], "car-parking-shade": [2160, 2160], "car-shade-villa": [2160, 2160], "pergola-shades": [2160, 2160], "tent-palms": [2600, 1950], "black-hair-tent": [2304, 1728], "tent-night": [2096, 2600], "royal-tent-night": [2030, 2600], "modern-tent-dusk": [2600, 1462], "glass-tent-night": [2340, 1710], "farm-tent": [1950, 2600], "majlis-interior-lit": [1950, 2600], "striped-tent-garden": [1440, 2560], "royal-striped-tent": [2600, 1152]}


def img(key, cls="", lazy=True, alt=None, sizes="(max-width: 760px) 100vw, 50vw"):
    a, w, h = IMG[key]
    alt = a if alt is None else alt
    c = f' class="{cls}"' if cls else ""
    l = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    w2 = IMG2X[key][0]
    srcset = f'assets/img/{key}.webp {w}w, assets/img/{key}@2x.webp {w2}w'
    return f'<img{c} src="assets/img/{key}.webp" srcset="{srcset}" sizes="{sizes}" alt="{alt}" width="{w}" height="{h}"{l}>'


# ------------------------------------------------------------------ icons
ICONS = """<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false">
<symbol id="i-phone" viewBox="0 0 24 24"><path fill="currentColor" d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></symbol>
<symbol id="i-wa" viewBox="0 0 24 24"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.15l-.3-.18-3 .78.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.25-.12-1.45-.72-1.68-.8s-.39-.12-.55.12-.63.8-.78.97-.29.18-.53.06a6.7 6.7 0 0 1-3.32-2.9c-.25-.43.25-.4.72-1.33a.45.45 0 0 0-.02-.43c-.06-.12-.55-1.33-.76-1.82s-.4-.41-.55-.42h-.47a.9.9 0 0 0-.65.3 2.74 2.74 0 0 0-.86 2.04 4.76 4.76 0 0 0 1 2.53 10.9 10.9 0 0 0 4.17 3.68c1.55.67 2.16.73 2.93.61a2.5 2.5 0 0 0 1.65-1.16 2 2 0 0 0 .14-1.16c-.06-.1-.22-.16-.46-.28z"/></symbol>
<symbol id="i-ig" viewBox="0 0 24 24"><path fill="currentColor" d="M12 7a5 5 0 1 0 0 10 5 5 0 0 0 0-10zm0 8.2a3.2 3.2 0 1 1 0-6.4 3.2 3.2 0 0 1 0 6.4zM17.3 5.5a1.2 1.2 0 1 0 0 2.4 1.2 1.2 0 0 0 0-2.4zM12 2c-2.7 0-3 0-4.1.06C4.3 2.2 2.2 4.3 2.06 7.9 2 9 2 9.3 2 12s0 3 .06 4.1c.14 3.6 2.24 5.7 5.84 5.84C9 22 9.3 22 12 22s3 0 4.1-.06c3.6-.14 5.7-2.24 5.84-5.84C22 15 22 14.7 22 12s0-3-.06-4.1C21.8 4.3 19.7 2.2 16.1 2.06 15 2 14.7 2 12 2zm0 1.8c2.67 0 2.99 0 4.04.06 2.7.12 3.97 1.4 4.1 4.1.05 1.05.06 1.37.06 4.04s0 2.99-.06 4.04c-.13 2.7-1.4 3.97-4.1 4.1-1.05.05-1.37.06-4.04.06s-2.99 0-4.04-.06c-2.7-.13-3.97-1.41-4.1-4.1C3.81 14.99 3.8 14.67 3.8 12s0-2.99.06-4.04c.13-2.7 1.4-3.97 4.1-4.1C9.01 3.81 9.33 3.8 12 3.8z"/></symbol>
<symbol id="i-pin" viewBox="0 0 24 24"><path fill="currentColor" d="M12 2a7 7 0 0 0-7 7c0 5.25 7 13 7 13s7-7.75 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></symbol>
<symbol id="i-clock" viewBox="0 0 24 24"><path fill="currentColor" d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm0 18a8 8 0 1 1 0-16 8 8 0 0 1 0 16zm.5-13H11v6l5.2 3.1.8-1.2-4.5-2.7z"/></symbol>
<symbol id="i-menu" viewBox="0 0 24 24"><path fill="currentColor" d="M3 6h18v2H3zm0 5h18v2H3zm0 5h18v2H3z"/></symbol>
<symbol id="i-close" viewBox="0 0 24 24"><path fill="currentColor" d="M18.3 5.7 12 12l6.3 6.3-1.4 1.4L10.6 13.4 4.3 19.7 2.9 18.3 9.2 12 2.9 5.7 4.3 4.3l6.3 6.3 6.3-6.3z"/></symbol>
<symbol id="i-down" viewBox="0 0 24 24"><path fill="currentColor" d="M7.4 8.6 12 13.2l4.6-4.6L18 10l-6 6-6-6z"/></symbol>
<symbol id="i-left" viewBox="0 0 24 24"><path fill="currentColor" d="M15.4 7.4 14 6l-6 6 6 6 1.4-1.4L10.8 12z"/></symbol>
<symbol id="i-right" viewBox="0 0 24 24"><path fill="currentColor" d="M8.6 16.6 10 18l6-6-6-6-1.4 1.4 4.6 4.6z"/></symbol>
<symbol id="i-calendar" viewBox="0 0 24 24"><path fill="currentColor" d="M7 2h2v2h6V2h2v2h3a1 1 0 0 1 1 1v15a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V5a1 1 0 0 1 1-1h3zm12 8H5v9h14zM5 8h14V6H5z"/></symbol>
<symbol id="i-tool" viewBox="0 0 24 24"><path fill="currentColor" d="M22.7 19 13.6 9.9c.9-2.3.4-5-1.5-6.9-2-2-5-2.4-7.4-1.3L9 6 6 9 1.6 4.7C.4 7.1.9 10.1 2.9 12.1c1.9 1.9 4.6 2.4 6.9 1.5l9.1 9.1c.4.4 1 .4 1.4 0l2.3-2.3c.5-.4.5-1.1.1-1.4z"/></symbol>
</svg>"""


def ic(name):
    return f'<svg aria-hidden="true"><use href="#i-{name}"/></svg>'


# ------------------------------------------------------------------ services
SERVICES = [
    {
        "slug": "bait-shaar", "hero": "striped-tent", "name": "بيوت الشعر", "img": "black-hair-tent",
        "short": "بيوت شعر بالطابع النجدي الأصيل، تُفصَّل بالمقاس والقماش الذي تختاره.",
        "title": "تفصيل وتركيب بيوت الشعر في الرياض",
        "lede": "بيت شعر بالطابع الأصيل لاستراحتك أو حديقة بيتك أو مخيمك، نفصّله بالمقاس والقماش واللون الذي تختاره، ونركّبه في موقعك.",
        "intro": [
            "بيت الشعر جزء من هوية المجلس السعودي، ونحن نفصّله بالطريقة التي تناسب استخدامك: مجلس دائم في الاستراحة، أو جلسة في حديقة المنزل، أو بيت شعر للبر والمخيمات.",
            "نبدأ بزيارة الموقع وأخذ المقاسات، ثم نقترح عليك نوع القماش والتصميم وطريقة التثبيت، ويمكن إضافة واجهات زجاجية وإضاءة وعزل ومشب داخلي.",
        ],
        "types": [
            ("بيوت شعر للاستراحات", "مجالس واسعة بتصميم ثابت تتحمل الاستخدام اليومي."),
            ("بيوت شعر للحدائق والأسطح", "جلسات بمقاسات تناسب مساحة البيت والحديقة."),
            ("بيوت شعر للبر والمخيمات", "تصاميم يسهل تركيبها في المخيم."),
            ("بيوت شعر بواجهات زجاجية", "واجهات وأبواب زجاج للإضاءة وحماية من الغبار."),
        ],
        "options": ["شعر طبيعي", "شعر صناعي", "قماش سدو للداخل", "واجهات زجاجية", "إضاءة", "عزل حراري ومائي", "مشب داخلي"],
        "photos": ["black-hair-tent", "striped-tent-garden", "majlis-interior-stripes"],
        "faq": [
            ("هل يمكن تفصيل بيت الشعر بمقاس خاص؟", "نعم، كل بيوت الشعر تُفصَّل بالمقاس بعد معاينة الموقع، بالطول والعرض والارتفاع الذي يناسب المكان."),
            ("هل يمكن إضافة مشب داخل بيت الشعر؟", "نعم، ننفّذ مشبات من الرخام أو الطوب الأحمر داخل بيوت الشعر والمجالس."),
            ("هل تعزلون بيت الشعر من الحرارة والمطر؟", "نعم، نركّب عوازل حرارية ومائية تجعل بيت الشعر مناسبًا للصيف والشتاء."),
        ],
    },
    {
        "slug": "royal-tents", "hero": "tent-villa-yard", "name": "الخيام الملكية والعادية", "img": "royal-striped-tent",
        "short": "خيام ملكية بقمم مدببة وواجهات زجاجية وإضاءة، وخيام عادية للمناسبات.",
        "title": "تفصيل وتركيب الخيام الملكية والعادية في الرياض",
        "lede": "خيام ملكية بقمم مدببة وواجهات زجاجية وتجهيز داخلي كامل، وخيام عادية للمناسبات والاستخدام اليومي، بأي مقاس تحتاجه.",
        "intro": [
            "الخيمة الملكية تضيف للاستراحة أو الفيلا مجلسًا فاخرًا يمكن استخدامه طوال العام. نصمم شكل القمم وعددها والواجهات حسب مساحة المكان وذوقك.",
            "ننفّذ الهيكل والقماش والواجهات الزجاجية والإضاءة والتشطيب الداخلي، ونسلّمك الخيمة جاهزة للاستخدام.",
        ],
        "types": [
            ("خيام ملكية بقمم متعددة", "قمتان أو ثلاث أو أكثر حسب طول الخيمة."),
            ("خيام بواجهات زجاجية", "إطلالة مفتوحة على الحديقة مع حماية من الغبار والحرارة."),
            ("خيام للفلل والاستراحات", "مجالس دائمة بتشطيب داخلي وإضاءة."),
            ("خيام عادية ومناسبات", "خيام عملية للمناسبات والاستخدام اليومي."),
        ],
        "options": ["قماش PVC", "واجهات زجاجية", "أبواب زجاج", "إضاءة داخلية وخارجية", "أسقف جبس وإضاءة", "عزل حراري", "تشطيب داخلي"],
        "photos": ["royal-striped-tent", "modern-tent-dusk", "tent-palms"],
        "faq": [
            ("ما الفرق بين الخيمة الملكية والعادية؟", "الخيمة الملكية تتميز بالقمم المدببة والواجهات الزجاجية والتشطيب الداخلي، وتُستخدم مجلسًا دائمًا. الخيمة العادية أبسط وتناسب المناسبات والاستخدام المؤقت."),
            ("هل تشمل الخيمة الملكية الإضاءة والتشطيب؟", "يمكن ذلك، نحدد معك عند المعاينة ما تحتاجه من إضاءة وأسقف وتشطيب داخلي."),
            ("هل تركّبون الخيام داخل الفلل؟", "نعم، ركّبنا خيامًا في أفنية الفلل والاستراحات والحدائق في الرياض."),
        ],
    },
    {
        "slug": "car-shades", "hero": "car-parking-shade", "name": "مظلات السيارات والبرجولات", "img": "car-parking-shade",
        "short": "مظلات مواقف للمنازل والشركات، وبرجولات للحدائق والأسطح.",
        "title": "مظلات سيارات وبرجولات في الرياض",
        "lede": "مظلات مواقف للمنازل والمباني والشركات، وبرجولات وجلسات للحدائق والأسطح، بهياكل حديد متينة وأقمشة تتحمل شمس الرياض.",
        "intro": [
            "شمس الرياض قاسية على السيارات، ومظلة الموقف المناسبة تحميها وتحافظ على لونها. نصمم المظلة بحسب عدد السيارات والمساحة المتاحة وشكل المبنى.",
            "كما ننفّذ البرجولات للحدائق والأسطح، لتصنع جلسة مظللة في المساحات المفتوحة.",
        ],
        "types": [
            ("مظلات مواقف المنازل", "مظلة لسيارة أو أكثر أمام البيت أو داخله."),
            ("مظلات مواقف الشركات والمباني", "مظلات بصفوف متعددة للمواقف الكبيرة."),
            ("برجولات الحدائق", "جلسات مظللة في الحدائق والأفنية."),
            ("مظلات الأسطح والممرات", "تظليل الأسطح والممرات ومناطق الجلوس."),
        ],
        "options": ["هياكل حديد", "قماش PVC", "أقمشة مقاومة للشمس", "تصاميم مقوسة ومستقيمة", "ألوان متعددة"],
        "photos": ["car-parking-shade", "car-shade-villa", "pergola-shades"],
        "faq": [
            ("كم سيارة تغطي المظلة؟", "حسب المساحة والطلب، من سيارة واحدة إلى صفوف كاملة في مواقف الشركات والمباني."),
            ("هل تنفّذون برجولات للأسطح؟", "نعم، ننفّذ برجولات ومظلات للأسطح والحدائق والممرات."),
            ("هل يمكن اختيار لون القماش؟", "نعم، تتوفر ألوان متعددة نعرضها عليك عند المعاينة."),
        ],
    },
    {
        "slug": "screens", "hero": "farm-tent", "name": "السواتر الحديد والشينكو", "img": "tent-villa-yard",
        "short": "سواتر للفلل والأسطح والمزارع من الحديد أو الشينكو.",
        "title": "تركيب سواتر حديد وشينكو في الرياض",
        "lede": "سواتر للفلل والأسطح والاستراحات والمزارع، من الحديد أو الشينكو، بالارتفاع واللون الذي يناسب المكان.",
        "intro": [
            "الساتر يمنحك الخصوصية ويحمي المكان من الغبار والرياح. نركّب سواتر الحديد والشينكو على الأسوار والأسطح وحول الاستراحات والمزارع.",
            "نحدد معك الارتفاع والطول ونوع الساتر واللون، ونركّبه بتثبيت متين يناسب طبيعة المكان.",
        ],
        "types": [
            ("سواتر الفلل والأسوار", "رفع الأسوار لزيادة الخصوصية."),
            ("سواتر الأسطح", "خصوصية للأسطح وجلساتها."),
            ("سواتر الاستراحات والمزارع", "تحديد المكان وحمايته من الغبار والرياح."),
            ("سواتر الشينكو", "ألواح خفيفة ومتينة بألوان متعددة."),
        ],
        "options": ["سواتر حديد", "سواتر شينكو", "ارتفاعات حسب الطلب", "ألوان متعددة"],
        "photos": ["tent-villa-yard", "farm-tent", "striped-tent"],
        "faq": [
            ("ما الفرق بين ساتر الحديد والشينكو؟", "ساتر الحديد يعتمد على هيكل وألواح حديد بتصاميم مختلفة، والشينكو ألواح معدنية مضلعة أخف وأسرع في التركيب. نساعدك في اختيار الأنسب لمكانك."),
            ("هل يمكن تركيب الساتر فوق السور الموجود؟", "نعم، نركّب السواتر فوق الأسوار لرفع ارتفاعها."),
        ],
    },
    {
        "slug": "insulation", "hero": "majlis-interior-lit", "name": "العوازل الحرارية والمائية", "img": "majlis-interior-stripes",
        "short": "عزل للخيام والمجالس والأسطح من حرارة الصيف وأمطار الشتاء.",
        "title": "العوازل الحرارية والمائية للخيام والمجالس في الرياض",
        "lede": "عزل حراري يخفف حرارة الصيف، وعزل مائي يمنع تسرب مياه الأمطار، للخيام وبيوت الشعر والمجالس والأسطح.",
        "intro": [
            "العزل يجعل الخيمة أو المجلس مريحًا في كل المواسم، ويقلل الحاجة إلى التبريد صيفًا ويحمي من تسرب المياه شتاءً.",
            "نركّب العوازل مع الخيام وبيوت الشعر الجديدة، أو نضيفها إلى خيمة أو مجلس قائم بعد معاينته.",
        ],
        "types": [
            ("عزل حراري للخيام وبيوت الشعر", "يخفف الحرارة داخل الخيمة صيفًا."),
            ("عزل مائي", "يمنع تسرب مياه الأمطار من السقف والجوانب."),
            ("عزل المجالس والملاحق", "راحة أكثر داخل المجالس المغلقة."),
            ("عزل الأسطح", "حماية الأسطح من الحرارة والمياه."),
        ],
        "options": ["عزل حراري", "عزل مائي", "للخيام الجديدة والقائمة", "لبيوت الشعر والمجالس"],
        "photos": ["majlis-interior-lit", "majlis-interior-stripes", "majlis-interior-red"],
        "faq": [
            ("هل يمكن عزل خيمة قائمة؟", "نعم، نعاين الخيمة أولًا ثم نحدد نوع العزل المناسب وطريقة تركيبه."),
            ("هل العزل الحراري مفيد في الشتاء أيضًا؟", "نعم، يساعد العزل على الحفاظ على حرارة المكان في الشتاء، ومع العزل المائي يحمي من الأمطار."),
        ],
    },
    {
        "slug": "fireplaces", "hero": "majlis-interior-red", "name": "المشبات", "img": "majlis-interior-red",
        "short": "مشبات من الرخام والطوب الأحمر للمجالس وبيوت الشعر.",
        "title": "تصميم وتنفيذ المشبات في الرياض",
        "lede": "مشبات من الرخام والطوب الأحمر للمجالس وبيوت الشعر والخيام، بتصاميم تقليدية وحديثة تكمل جلسة الشتاء.",
        "intro": [
            "المشب قلب المجلس في ليالي الشتاء، ومكان القهوة والضيافة. ننفّذه بالمقاس والتصميم الذي يناسب المجلس أو بيت الشعر.",
            "نختار معك الخامة، رخام أو طوب أحمر، وشكل المشب ومكانه، ونراعي التهوية وسلامة الاستخدام.",
        ],
        "types": [
            ("مشبات الرخام", "تشطيب أنيق يناسب المجالس الحديثة."),
            ("مشبات الطوب الأحمر", "طابع تقليدي دافئ لبيوت الشعر والمجالس."),
            ("مشبات داخل بيوت الشعر", "تصميم يتناسب مع مساحة بيت الشعر."),
            ("مشبات للمجالس والملاحق", "مشبات ثابتة بتصاميم حسب الطلب."),
        ],
        "options": ["رخام", "طوب أحمر", "تصاميم تقليدية", "تصاميم حديثة", "مقاسات حسب الطلب"],
        "photos": ["majlis-interior-red", "majlis-interior-lit", "black-hair-tent"],
        "faq": [
            ("هل يمكن تنفيذ المشب داخل خيمة؟", "نعم، ننفّذ المشبات داخل بيوت الشعر والخيام والمجالس مع مراعاة التهوية."),
            ("أيهما أفضل، الرخام أم الطوب الأحمر؟", "يعتمد على ذوقك وطابع المجلس: الرخام أنسب للتصاميم الحديثة، والطوب الأحمر يعطي طابعًا تقليديًا."),
        ],
    },
]
SVC = {s["slug"]: s for s in SERVICES}

GENERAL_FAQ = [
    ("هل تفصّلون بمقاسات خاصة؟", "نعم، كل أعمالنا تُفصَّل حسب الطلب. نأخذ المقاسات في موقعك ونصمم العمل ليناسب المساحة."),
    ("كم يستغرق التنفيذ؟", "تختلف المدة حسب نوع العمل وحجمه، ونحدد لك موعد التسليم عند المعاينة. سرعة التنفيذ من أهم ما نحرص عليه."),
    ("هل تشمل الخدمة التركيب؟", "نعم، يركّب فريقنا العمل في موقعك داخل الرياض ويسلّمه جاهزًا."),
    ("كيف أحصل على عرض سعر؟", f"اتصل على {PHONE_SHOW} أو أرسل على الواتساب صورة المكان والمقاس التقريبي ونوع العمل، أو املأ نموذج طلب عرض السعر في صفحة التواصل."),
    ("ما المناطق التي تخدمونها؟", "نخدم مدينة الرياض وجميع أحيائها، والتركيب يكون في موقع العميل."),
]

# ------------------------------------------------------------------ layout
NAV = [("index.html", "الرئيسية"), ("about.html", "من نحن"), ("services.html", "خدماتنا"), ("gallery.html", "أعمالنا"), ("contact.html", "تواصل معنا")]


def header(current):
    items = []
    for href, label in NAV:
        if href == "services.html":
            is_cur = current == "services.html" or current.replace(".html", "") in SVC
            sub = [f'<li><a href="services.html"{" aria-current=\"page\"" if current == "services.html" else ""}>كل الخدمات</a></li>']
            for s in SERVICES:
                cur = ' aria-current="page"' if current == s["slug"] + ".html" else ""
                sub.append(f'<li><a href="{s["slug"]}.html"{cur}>{s["name"]}</a></li>')
            items.append(
                f'<li class="has-dropdown{" is-current" if is_cur else ""}">'
                f'<button class="nav-toggle" type="button" aria-expanded="false" aria-controls="dd-services">{label}{ic("down")}</button>'
                f'<ul class="dropdown" id="dd-services">{"".join(sub)}</ul></li>'
            )
        else:
            cur = ' aria-current="page"' if current == href else ""
            items.append(f'<li><a href="{href}"{cur}>{label}</a></li>')
    return f"""<a class="skip" href="#main">انتقل إلى المحتوى</a>
<div class="topbar">
  <div class="wrap">
    <span>{ic("clock")}مفتوح يوميًا 9 صباحًا – 5 مساءً</span>
    <span class="hide-sm">{ic("pin")}نخدم جميع أحياء الرياض</span>
    <a class="push hide-sm" href="{IG}" target="_blank" rel="noopener">{ic("ig")}<span class="ltr">{IG_HANDLE}</span></a>
    <a href="tel:{PHONE_INTL}">{ic("phone")}<span class="ltr">{PHONE_SHOW}</span></a>
  </div>
</div>
<header class="header">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="{NAME} – الصفحة الرئيسية">
      <img src="assets/img/logo.svg" alt="" width="48" height="48">
      <span><span class="brand-name">{NAME}</span><span class="brand-sub">بيوت شعر وخيام ومظلات</span></span>
    </a>
    <nav class="nav" id="site-nav" aria-label="القائمة الرئيسية">
      <ul>{"".join(items)}</ul>
    </nav>
    <div class="header-cta"><a class="btn btn-primary" href="contact.html">اطلب عرض سعر</a></div>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="فتح القائمة">{ic("menu")}</button>
  </div>
</header>"""


def footer():
    svc_links = "".join(f'<li><a href="{s["slug"]}.html">{s["name"]}</a></li>' for s in SERVICES)
    return f"""<div class="sadu" role="presentation"></div>
<footer class="footer">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <a class="brand" href="index.html"><img src="assets/img/logo.svg" alt="" width="48" height="48"><span><span class="brand-name">{NAME}</span><span class="brand-sub">بيوت شعر وخيام ومظلات</span></span></a>
        <p class="about">نفصّل ونركّب بيوت الشعر والخيام الملكية والعادية والمظلات والسواتر والعوازل والمشبات في الرياض منذ 2012.</p>
        <div class="socials">
          <a href="{WA}" target="_blank" rel="noopener" aria-label="واتساب">{ic("wa")}</a>
          <a href="{IG}" target="_blank" rel="noopener" aria-label="إنستغرام">{ic("ig")}</a>
          <a href="tel:{PHONE_INTL}" aria-label="اتصال">{ic("phone")}</a>
        </div>
      </div>
      <div><h2>خدماتنا</h2><ul>{svc_links}</ul></div>
      <div><h2>روابط</h2><ul><li><a href="index.html">الرئيسية</a></li><li><a href="about.html">من نحن</a></li><li><a href="gallery.html">أعمالنا</a></li><li><a href="contact.html">طلب عرض سعر</a></li></ul></div>
      <div><h2>تواصل معنا</h2><ul>
        <li><a href="tel:{PHONE_INTL}"><span class="ltr">{PHONE_SHOW}</span></a></li>
        <li><a href="{WA}" target="_blank" rel="noopener">واتساب</a></li>
        <li><a href="{IG}" target="_blank" rel="noopener"><span class="ltr">{IG_HANDLE}</span></a></li>
        <li>يوميًا 9 صباحًا – 5 مساءً</li>
        <li>الرياض، المملكة العربية السعودية</li>
      </ul></div>
    </div>
    <div class="footer-bottom"><span>© <span data-year>2026</span> {FULL_NAME}</span><span>customtentmakers.com</span></div>
  </div>
</footer>
<a class="wa-float" href="{wa_link("السلام عليكم، أرغب في الاستفسار عن خدماتكم")}" target="_blank" rel="noopener" aria-label="راسلنا على الواتساب">{ic("wa")}</a>
<div class="mbar">
  <a class="btn btn-primary" href="tel:{PHONE_INTL}">{ic("phone")}اتصال</a>
  <a class="btn btn-wa" href="{wa_link("السلام عليكم، أرغب في الاستفسار عن خدماتكم")}" target="_blank" rel="noopener">{ic("wa")}واتساب</a>
</div>"""


SCHEMA_BUSINESS = {
    "@context": "https://schema.org",
    "@type": "HomeAndConstructionBusiness",
    "@id": f"{DOMAIN}/#business",
    "name": FULL_NAME,
    "url": f"{DOMAIN}/",
    "description": "متخصصون في تفصيل وتركيب بيوت الشعر، الخيام الملكية والعادية، والمظلات في الرياض، مع العوازل الحرارية والمائية، السواتر الحديدية وشينكو، مظلات مواقف السيارات والبرجولات، والمشبات المصنوعة من الرخام والطوب الأحمر.",
    "telephone": PHONE_INTL,
    "foundingDate": "2012-11-17",
    "image": f"{DOMAIN}/assets/img/modern-tent-dusk.webp",
    "logo": f"{DOMAIN}/assets/img/logo.svg",
    "areaServed": {"@type": "City", "name": "الرياض"},
    "address": {"@type": "PostalAddress", "addressLocality": "الرياض", "addressCountry": "SA"},
    "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], "opens": "09:00", "closes": "17:00"}],
    "sameAs": [IG],
    "amenityFeature": [
        {"@type": "LocationFeatureSpecification", "name": "مواقف مجانية في الموقع", "value": True},
        {"@type": "LocationFeatureSpecification", "name": "جلسات مهيأة للكراسي المتحركة", "value": True},
        {"@type": "LocationFeatureSpecification", "name": "حلقة سمعية مساعدة", "value": True},
    ],
}


def page(filename, title, desc, body, og_img="modern-tent-dusk", schema=None, crumbs=None):
    url = f"{DOMAIN}/" if filename == "index.html" else f"{DOMAIN}/{filename}"
    schemas = [SCHEMA_BUSINESS] + (schema or [])
    if crumbs:
        schemas.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": f"{DOMAIN}/{h}" if h != "index.html" else f"{DOMAIN}/"}
            for i, (h, n) in enumerate(crumbs)]})
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schemas)
    html = f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#1C1713">
<link rel="icon" href="assets/img/logo.svg" type="image/svg+xml">
<meta property="og:type" content="website">
<meta property="og:locale" content="ar_SA">
<meta property="og:site_name" content="{NAME}">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{DOMAIN}/assets/img/{og_img}.webp">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="assets/fonts/noto-kufi-arabic-arabic-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/ibm-plex-sans-arabic-arabic-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/style.css">
{ld}
</head>
<body>
{ICONS}
{header(filename)}
<main id="main">
{body}
</main>
{footer()}
<script src="assets/js/main.js" defer></script>
</body>
</html>
"""
    with open(os.path.join(ROOT, filename), "w", encoding="utf-8") as f:
        f.write(html)


# ------------------------------------------------------------------ shared blocks
def cta(title="جاهز لبيت شعر أو خيمة أو مظلة على مقاسك؟", text="أرسل لنا صورة المكان على الواتساب، ونرد عليك بالتفاصيل وموعد المعاينة."):
    return f"""<section class="cta">
  <div class="wrap">
    <div><h2>{title}</h2><p>{text}</p></div>
    <div class="btn-row">
      <a class="btn btn-dark" href="tel:{PHONE_INTL}">{ic("phone")}اتصل الآن</a>
      <a class="btn btn-ghost" href="{wa_link("السلام عليكم، أرغب في عرض سعر")}" target="_blank" rel="noopener">{ic("wa")}واتساب</a>
    </div>
  </div>
</section>"""


def faq_list(items):
    return '<div class="faq">' + "".join(
        f'<details><summary>{q}<span class="pm" aria-hidden="true"></span></summary><div><p>{a}</p></div></details>' for q, a in items) + "</div>"


def faq_schema(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}


def page_hero(title, lede, image, crumbs, buttons=True, stone=False):
    cr = "".join(
        f'<li><a href="{h}">{n}</a></li>' if i < len(crumbs) - 1 else f'<li aria-current="page">{n}</li>'
        for i, (h, n) in enumerate(crumbs))
    btns = ""
    if buttons:
        btns = f"""<div class="btn-row">
      <a class="btn btn-primary" href="tel:{PHONE_INTL}">{ic("phone")}اتصل الآن</a>
      <a class="btn btn-ghost" href="{wa_link("السلام عليكم، أرغب في عرض سعر: " + title)}" target="_blank" rel="noopener">{ic("wa")}اطلب عرض سعر بالواتساب</a>
    </div>"""
    return f"""<section class="page-hero">
  <div class="hero-media">{img(image, lazy=False, alt="", sizes="100vw")}</div>
  <div class="wrap">
    <ol class="crumbs" aria-label="مسار التنقل">{cr}</ol>
    <h1>{title}</h1>
    <p>{lede}</p>
    {btns}
  </div>
  <div class="roofline{' to-stone' if stone else ''}" role="presentation"></div>
</section>"""


STEPS = """<ol class="steps{cls}">
  <li><h3>تواصل معنا</h3><p>اتصل أو أرسل صورة المكان على الواتساب، وأخبرنا بما تحتاجه.</p></li>
  <li><h3>معاينة وقياس</h3><p>نزورك في الموقع، نأخذ المقاسات ونقترح الخامات والتصميم والسعر.</p></li>
  <li><h3>التفصيل</h3><p>نفصّل العمل في ورشتنا حسب ما اتفقنا عليه.</p></li>
  <li><h3>التركيب والتسليم</h3><p>يركّب فريقنا العمل في موقعك ويسلّمه جاهزًا للاستخدام.</p></li>
</ol>"""


def tile(s, cls=""):
    return f"""<a class="tile {cls}" href="{s['slug']}.html">
      {img(s['img'], alt='', sizes='(max-width: 560px) 100vw, (max-width: 960px) 50vw, 50vw')}
      <div class="tile-body"><h3>{s['name']}</h3><p>{s['short']}</p><span class="go">تفاصيل الخدمة</span></div>
    </a>"""


# ------------------------------------------------------------------ pages
def build_home():
    s = SVC
    body = f"""<section class="hero">
  <div class="hero-media">{img("modern-tent-dusk", lazy=False, alt="", sizes="100vw")}</div>
  <div class="wrap">
    <div class="hero-content">
      <h1>بيوت شعر وخيام ومظلات تُفصَّل على مقاسك في الرياض</h1>
      <p class="hero-lede">من بيت الشعر الأصيل إلى الخيمة الملكية ومظلة الموقف، نفصّل ونركّب بالشكل والمقاس الذي تطلبه، بسرعة في التنفيذ وجودة في كل تفصيلة.</p>
      <div class="btn-row">
        <a class="btn btn-primary" href="tel:{PHONE_INTL}">{ic("phone")}اتصل الآن</a>
        <a class="btn btn-ghost" href="{wa_link("السلام عليكم، أرغب في عرض سعر")}" target="_blank" rel="noopener">{ic("wa")}اطلب عرض سعر بالواتساب</a>
      </div>
      <ul class="hero-meta">
        <li>{ic("calendar")}نعمل منذ 2012</li>
        <li>{ic("clock")}مفتوح يوميًا 9 ص – 5 م</li>
        <li>{ic("tool")}التركيب في موقعك</li>
      </ul>
    </div>
  </div>
  <div class="roofline" role="presentation"></div>
</section>

<section class="wrap" aria-label="معلومات سريعة">
  <div class="facts">
    <div><strong>منذ 2012</strong><span>خبرة في تفصيل الخيام والمظلات</span></div>
    <div><strong>كل الرياض</strong><span>نخدم جميع الأحياء</span></div>
    <div><strong>حسب الطلب</strong><span>جميع الأشكال والمقاسات</span></div>
    <div><strong>7 أيام</strong><span>نستقبل طلباتك طوال الأسبوع</span></div>
  </div>
</section>

<section class="section" aria-labelledby="svc-h">
  <div class="wrap">
    <div class="head">
      <div><h2 id="svc-h">ما نفصّله ونركّبه</h2><p>ست خدمات تغطي كل ما تحتاجه لمجلسك وبيتك واستراحتك، وكلها تُنفَّذ بالمقاس.</p></div>
      <a class="link-more" href="services.html">كل الخدمات</a>
    </div>
    <div class="bento">
      {tile(s["bait-shaar"], "big")}
      {tile(s["royal-tents"], "wide")}
      {tile(s["car-shades"], "wide")}
      {tile(s["screens"])}
      {tile(s["insulation"])}
      {tile(s["fireplaces"])}
    </div>
  </div>
</section>

<section class="section bg-stone" aria-labelledby="about-h">
  <div class="wrap split">
    <div class="split-media">
      {img("tent-palms")}
      <span class="frame" aria-hidden="true"></span>
      <div class="badge"><strong>2012</strong><span>سنة التأسيس في الرياض</span></div>
    </div>
    <div>
      <h2 id="about-h">صنعة نتقنها منذ أكثر من 14 سنة</h2>
      <p>بدأت {NAME} العمل في الرياض في نوفمبر 2012، ومنذ ذلك الحين نفصّل ونركّب بيوت الشعر والخيام والمظلات للبيوت والاستراحات والشركات.</p>
      <ul class="checks">
        <li><div><b>تفصيل بالمقاس</b><span>نقيس في موقعك ونصمم العمل ليناسب المساحة تمامًا.</span></div></li>
        <li><div><b>سرعة في التنفيذ</b><span>نلتزم بالموعد الذي نتفق عليه عند المعاينة.</span></div></li>
        <li><div><b>جودة في الخامات والتركيب</b><span>خامات مختارة وتركيب بفريقنا.</span></div></li>
      </ul>
      <a class="btn btn-outline" href="about.html">تعرّف علينا</a>
    </div>
  </div>
</section>

<section class="section bg-night" aria-labelledby="how-h">
  <div class="wrap">
    <div class="head"><div><h2 id="how-h">من أول اتصال إلى التركيب</h2><p>أربع خطوات واضحة، ونبقى على تواصل معك في كل خطوة.</p></div></div>
    {STEPS.format(cls="")}
  </div>
</section>

<section class="section" aria-labelledby="work-h">
  <div class="wrap">
    <div class="head">
      <div><h2 id="work-h">من أعمالنا</h2><p>خيام وبيوت شعر ومظلات نفّذناها في الرياض.</p></div>
      <a class="link-more" href="gallery.html">شاهد كل الأعمال</a>
    </div>
    <div class="mosaic">
      <a href="gallery.html">{img("farm-tent")}<span>خيمة مزرعة</span></a>
      <a href="gallery.html">{img("royal-striped-tent", sizes="(max-width: 860px) 50vw, 25vw")}<span>خيمة ملكية</span></a>
      <a href="gallery.html">{img("black-hair-tent")}<span>بيت شعر</span></a>
      <a href="gallery.html">{img("pergola-shades")}<span>مظلات وبرجولات</span></a>
      <a href="gallery.html">{img("tent-villa-yard", sizes="(max-width: 860px) 50vw, 25vw")}<span>خيمة بقمم متعددة</span></a>
    </div>
  </div>
</section>

<section class="section bg-stone" aria-labelledby="faq-h">
  <div class="wrap faq-layout">
    <div class="aside">
      <h2 id="faq-h">أسئلة شائعة</h2>
      <p>إذا لم تجد إجابة سؤالك، تواصل معنا مباشرة وسنرد عليك.</p>
      <a class="btn btn-wa" href="{WA}" target="_blank" rel="noopener">{ic("wa")}اسألنا على الواتساب</a>
    </div>
    {faq_list(GENERAL_FAQ)}
  </div>
</section>

{cta()}"""
    page("index.html", f"{NAME} | بيوت شعر وخيام ومظلات في الرياض – {PHONE_SHOW}",
         "مؤسسه العنزي في الرياض: تفصيل وتركيب بيوت الشعر والخيام الملكية والمظلات والبرجولات والسواتر والعوازل والمشبات منذ 2012. اتصل 0551600310.",
         body, schema=[faq_schema(GENERAL_FAQ)])


def build_services():
    rows = "".join(tile(s) for s in SERVICES)
    body = f"""{page_hero("خدماتنا", "كل ما نفصّله ونركّبه في الرياض، بجميع الأشكال والمقاسات حسب الطلب.", "tent-palms", [("index.html", "الرئيسية"), ("services.html", "خدماتنا")])}
<section class="section">
  <div class="wrap">
    <div class="head"><div><h2>اختر الخدمة</h2><p>اضغط على أي خدمة لتعرف تفاصيلها وأنواعها والخيارات المتاحة.</p></div></div>
    <div class="bento even">{rows}</div>
  </div>
</section>
<section class="section bg-night">
  <div class="wrap">
    <div class="head"><div><h2>طريقة العمل في كل الخدمات</h2><p>نفس الخطوات الواضحة، أيًّا كان ما تطلبه.</p></div></div>
    {STEPS.format(cls="")}
  </div>
</section>
{cta()}"""
    page("services.html", f"خدماتنا | بيوت شعر وخيام ومظلات وسواتر في الرياض – {NAME}",
         "خدمات مؤسسه العنزي في الرياض: بيوت الشعر، الخيام الملكية والعادية، مظلات السيارات والبرجولات، السواتر الحديد والشينكو، العوازل، والمشبات.",
         body, og_img="tent-palms", crumbs=[("index.html", "الرئيسية"), ("services.html", "خدماتنا")])


def build_service(s):
    crumbs = [("index.html", "الرئيسية"), ("services.html", "خدماتنا"), (s["slug"] + ".html", s["name"])]
    types = "".join(f"<li><div><h3>{t}</h3><p>{d}</p></div></li>" for t, d in s["types"])
    chips = "".join(f"<li>{o}</li>" for o in s["options"])
    photos = "".join(img(p, sizes="(max-width: 700px) 50vw, 33vw") for p in s["photos"])
    others = "".join(
        f'<a class="svc-link" href="{o["slug"]}.html">{img(o["img"], alt="")}<b>{o["name"]}</b></a>'
        for o in SERVICES if o["slug"] != s["slug"])
    intro_p = "".join(f"<p>{p}</p>" for p in s["intro"])
    second = s["photos"][1] if s["photos"][0] == s["img"] else s["photos"][0]
    body = f"""{page_hero(s["title"], s["lede"], s.get("hero", s["img"]), crumbs)}

<section class="section">
  <div class="wrap split">
    <div>
      <h2>{s["name"]} بالمقاس الذي تريده</h2>
      {intro_p}
      <ul class="chips" aria-label="الخيارات المتاحة">{chips}</ul>
    </div>
    <div class="split-media landscape">{img(second)}<span class="frame" aria-hidden="true"></span></div>
  </div>
</section>

<section class="section bg-stone">
  <div class="wrap">
    <div class="head"><div><h2>ما نقدمه في {s["name"]}</h2></div></div>
    <ul class="types">{types}</ul>
  </div>
</section>

<section class="section tight">
  <div class="wrap">
    <div class="head"><div><h2>من أعمالنا</h2></div><a class="link-more" href="gallery.html">كل الأعمال</a></div>
    <div class="photo-row">{photos}</div>
  </div>
</section>

<section class="section bg-stone">
  <div class="wrap">
    <div class="head"><div><h2>كيف ننفّذ طلبك</h2></div></div>
    {STEPS.format(cls=" light")}
  </div>
</section>

<section class="section">
  <div class="wrap faq-layout">
    <div class="aside"><h2>أسئلة عن {s["name"]}</h2><p>لديك سؤال آخر؟ راسلنا وسنجيبك.</p>
      <a class="btn btn-wa" href="{wa_link("السلام عليكم، لدي سؤال عن " + s["name"])}" target="_blank" rel="noopener">{ic("wa")}اسألنا على الواتساب</a></div>
    {faq_list(s["faq"])}
  </div>
</section>

{cta("اطلب عرض سعر الآن", f"أرسل لنا صورة المكان والمقاس التقريبي، ونرد عليك بتفاصيل {s['name']} وموعد المعاينة.")}

<section class="section tight bg-stone">
  <div class="wrap">
    <div class="head"><div><h2>خدمات أخرى</h2></div></div>
    <div class="other-services">{others}</div>
  </div>
</section>"""
    svc_schema = {"@context": "https://schema.org", "@type": "Service", "name": s["name"], "serviceType": s["name"],
                  "description": s["lede"], "areaServed": {"@type": "City", "name": "الرياض"},
                  "provider": {"@id": f"{DOMAIN}/#business"}}
    page(s["slug"] + ".html", f"{s['title']} – {PHONE_SHOW} | {NAME}", s["lede"], body,
         og_img=s["img"], schema=[svc_schema, faq_schema(s["faq"])], crumbs=crumbs)


GALLERY = [
    ("modern-tent-dusk", "tents", "خيمة فيلا"), ("royal-striped-tent", "tents", "خيمة ملكية مخططة"),
    ("farm-tent", "tents", "خيمة مزرعة"), ("majlis-interior-lit", "interiors", "تجهيز مجلس وإضاءة"),
    ("striped-tent-garden", "shaar", "خيمة مخططة في حديقة"),
    ("royal-tent-night", "tents", "خيمة ملكية"), ("glass-tent-night", "tents", "خيمة ملكية زجاجية"),
    ("black-hair-tent", "shaar", "بيت شعر"), ("desert-tent", "tents", "خيمة برية"),
    ("car-parking-shade", "shades", "مظلة مواقف"), ("striped-tent", "shaar", "بيت شعر مخطط"),
    ("royal-tent-entrance", "tents", "مدخل خيمة ملكية"), ("pergola-shades", "shades", "مظلات وبرجولات"),
    ("majlis-interior-red", "interiors", "تجهيز مجلس"),
    ("tent-night", "tents", "خيمة حديقة"), ("car-shade-villa", "shades", "مظلة سيارة"),
    ("majlis-interior-stripes", "interiors", "تشطيب داخلي"), ("tent-palms", "tents", "خيمة استراحة"),
    ("glass-tent-garden", "tents", "خيمة زجاجية"), ("tent-villa-yard", "tents", "أثناء التركيب"),
]


def build_gallery():
    cats = [("all", "الكل"), ("tents", "الخيام"), ("shaar", "بيوت الشعر"), ("shades", "المظلات"), ("interiors", "التجهيز الداخلي")]
    filters = "".join(f'<button type="button" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{v}</button>' for k, v in cats)
    items = "".join(
        f'<button class="item" type="button" data-cat="{c}" data-full="assets/img/{k}@2x.webp" aria-label="عرض صورة: {IMG[k][0]}">{img(k, sizes="(max-width: 600px) 50vw, 33vw")}<span>{lbl}</span></button>'
        for k, c, lbl in GALLERY)
    body = f"""{page_hero("أعمالنا", "صور وفيديوهات من خيام وبيوت شعر ومظلات نفّذناها في الرياض. اضغط على أي صورة لعرضها بحجم أكبر.", "tent-villa-yard", [("index.html", "الرئيسية"), ("gallery.html", "أعمالنا")], buttons=False)}
<section class="section">
  <div class="wrap">
    <div class="filters" role="group" aria-label="تصفية الأعمال">{filters}</div>
    <div class="gallery">{items}</div>
  </div>
</section>
<section class="section bg-stone">
  <div class="wrap">
    <div class="head"><div><h2>فيديوهات من أعمالنا</h2><p>جولة داخل مجالس وخيام من تجهيزنا.</p></div></div>
    <div class="videos">
      <figure><video controls preload="none" playsinline poster="assets/video/project-1-poster.webp"><source src="assets/video/project-1.mp4" type="video/mp4"></video><figcaption>جلسة مجلس داخلية</figcaption></figure>
      <figure><video controls preload="none" playsinline poster="assets/video/project-2-poster.webp"><source src="assets/video/project-2.mp4" type="video/mp4"></video><figcaption>تجهيز داخلي وستائر</figcaption></figure>
    </div>
  </div>
</section>
{cta("أعجبك عمل من أعمالنا؟", "أرسل لنا صورته على الواتساب ونفصّل لك مثله بالمقاس الذي تريده.")}
<dialog class="lightbox" aria-label="عرض الصورة">
  <button class="lb-btn lb-close" type="button" aria-label="إغلاق">{ic("close")}</button>
  <button class="lb-btn lb-prev" type="button" aria-label="الصورة السابقة">{ic("right")}</button>
  <button class="lb-btn lb-next" type="button" aria-label="الصورة التالية">{ic("left")}</button>
  <img src="" alt="">
  <p></p>
</dialog>"""
    page("gallery.html", f"أعمالنا | صور خيام وبيوت شعر ومظلات في الرياض – {NAME}",
         "صور وفيديوهات من أعمال مؤسسه العنزي: خيام ملكية، بيوت شعر، مظلات سيارات وبرجولات، وتجهيز مجالس في الرياض.",
         body, og_img="tent-villa-yard", crumbs=[("index.html", "الرئيسية"), ("gallery.html", "أعمالنا")])


def build_about():
    body = f"""{page_hero("من نحن", f"{NAME}، ورشة سعودية في الرياض متخصصة في تفصيل وتركيب بيوت الشعر والخيام والمظلات منذ 2012.", "royal-striped-tent", [("index.html", "الرئيسية"), ("about.html", "من نحن")], buttons=False)}
<section class="section">
  <div class="wrap split">
    <div>
      <h2>قصتنا</h2>
      <p>بدأنا العمل في الرياض في 17 نوفمبر 2012، بتفصيل بيوت الشعر والخيام لأهل المدينة واستراحاتها. ومع السنوات توسعت أعمالنا لتشمل الخيام الملكية ومظلات مواقف السيارات والبرجولات والسواتر والعوازل والمشبات.</p>
      <p>ننفّذ جميع الأشكال والمقاسات حسب الطلب، ونحرص على سرعة التنفيذ وأعلى معايير الجودة، ونتشرف بخدمتكم.</p>
    </div>
    <div class="split-media">{img("farm-tent")}<span class="frame" aria-hidden="true"></span><div class="badge"><strong>2012</strong><span>سنة التأسيس</span></div></div>
  </div>
</section>

<section class="section bg-stone">
  <div class="wrap">
    <div class="head"><div><h2>ما نلتزم به</h2></div></div>
    <ul class="types">
      <li><div><h3>تفصيل بالمقاس</h3><p>لا نعمل بمقاسات جاهزة؛ كل عمل يُصمم ليناسب مكانه.</p></div></li>
      <li><div><h3>سرعة في التنفيذ</h3><p>نحدد موعد التسليم عند المعاينة ونلتزم به.</p></div></li>
      <li><div><h3>جودة الخامات</h3><p>نختار الأقمشة والهياكل التي تتحمل أجواء الرياض.</p></div></li>
      <li><div><h3>التركيب بفريقنا</h3><p>نركّب العمل في موقعك ونسلّمه جاهزًا للاستخدام.</p></div></li>
    </ul>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="head"><div><h2>معلومات عن المؤسسة</h2></div></div>
    <div class="facts" style="border-top:1px solid var(--line)">
      <div><strong>2012</strong><span>تاريخ التأسيس: 17 نوفمبر</span></div>
      <div><strong>الرياض</strong><span>منطقة الخدمة: جميع الأحياء</span></div>
      <div><strong>9 – 5</strong><span>ساعات العمل يوميًا</span></div>
      <div><strong>في موقعك</strong><span>التركيب والخدمة في الموقع</span></div>
    </div>
    <div class="split" style="margin-top:clamp(3rem,7vw,5rem)">
      <div>
        <h2 style="font-size:var(--t-xl)">عند زيارتنا</h2>
        <ul class="plain-list">
          <li>مواقف مجانية في الموقع، ومواقف مجانية في الشارع</li>
          <li>جلسات مهيأة للكراسي المتحركة</li>
          <li>حلقة سمعية مساعدة لضعاف السمع</li>
          <li>لا تتوفر دورة مياه مهيأة للكراسي المتحركة</li>
        </ul>
      </div>
      <div class="photo-row two">{img("glass-tent-garden", sizes="(max-width: 700px) 50vw, 25vw")}{img("striped-tent-garden", sizes="(max-width: 700px) 50vw, 25vw")}</div>
    </div>
  </div>
</section>
{cta()}"""
    page("about.html", f"من نحن | {NAME} للخيام والمظلات في الرياض منذ 2012",
         "تعرّف على مؤسسه العنزي: ورشة في الرياض متخصصة في تفصيل وتركيب بيوت الشعر والخيام والمظلات منذ 17 نوفمبر 2012.",
         body, og_img="royal-striped-tent", crumbs=[("index.html", "الرئيسية"), ("about.html", "من نحن")])


def build_contact():
    opts = "".join(f'<option value="{s["name"]}">{s["name"]}</option>' for s in SERVICES)
    days = [(6, "السبت"), (0, "الأحد"), (1, "الاثنين"), (2, "الثلاثاء"), (3, "الأربعاء"), (4, "الخميس"), (5, "الجمعة")]
    rows = "".join(f'<tr data-day="{d}"><th scope="row">{n}</th><td>09:00 – 17:00</td></tr>' for d, n in days)
    body = f"""{page_hero("تواصل معنا", "اطلب عرض سعر أو اسأل عن أي خدمة. نرد عليك على الهاتف والواتساب يوميًا من 9 صباحًا حتى 5 مساءً.", "modern-tent-dusk", [("index.html", "الرئيسية"), ("contact.html", "تواصل معنا")], buttons=False)}
<section class="section">
  <div class="wrap contact-layout">
    <form class="form" id="quote-form" novalidate>
      <h2>اطلب عرض سعر</h2>
      <p>املأ البيانات وسيفتح الواتساب برسالة جاهزة لإرسالها إلينا.</p>
      <div class="field-row">
        <div class="field"><label for="f-name">الاسم</label><input id="f-name" name="name" autocomplete="name" required><span class="error">اكتب اسمك</span></div>
        <div class="field"><label for="f-area">الحي <span class="hint">(اختياري)</span></label><input id="f-area" name="area" placeholder="مثال: الملقا"></div>
      </div>
      <div class="field"><label for="f-service">الخدمة المطلوبة</label>
        <select id="f-service" name="service" required><option value="">اختر الخدمة</option>{opts}<option value="أخرى">أخرى</option></select>
        <span class="error">اختر الخدمة المطلوبة</span></div>
      <div class="field"><label for="f-size">المقاس التقريبي <span class="hint">(اختياري)</span></label><input id="f-size" name="size" placeholder="مثال: 6 × 10 متر"></div>
      <div class="field"><label for="f-notes">تفاصيل إضافية <span class="hint">(اختياري)</span></label><textarea id="f-notes" name="notes" placeholder="الشكل، اللون، موعد التنفيذ المناسب…"></textarea></div>
      <button class="btn btn-wa" type="submit">{ic("wa")}إرسال الطلب عبر الواتساب</button>
      <p class="small">يمكنك إرفاق صور المكان في محادثة الواتساب بعد فتحها.</p>
    </form>

    <div>
      <div class="info-block">
        <h2>اتصل بنا مباشرة</h2>
        <a class="phone-xl" href="tel:{PHONE_INTL}">{PHONE_SHOW}</a>
        <ul class="contact-lines">
          <li>{ic("wa")}<a href="{WA}" target="_blank" rel="noopener">واتساب: <span class="ltr">{PHONE_SHOW}</span></a></li>
          <li>{ic("ig")}<a href="{IG}" target="_blank" rel="noopener"><span class="ltr">{IG_HANDLE}</span></a></li>
          <li>{ic("pin")}<span>نخدم مدينة الرياض وجميع أحيائها، والتركيب في موقعك</span></li>
        </ul>
      </div>
      <div class="info-block">
        <h2>ساعات العمل</h2>
        <table class="hours"><caption class="sr-only">ساعات العمل الأسبوعية</caption><tbody>{rows}</tbody></table>
        <span class="status" aria-live="polite"></span>
      </div>
      <div class="info-block">
        <h2>عند زيارتنا</h2>
        <ul class="plain-list">
          <li>مواقف مجانية في الموقع وفي الشارع</li>
          <li>جلسات مهيأة للكراسي المتحركة</li>
          <li>حلقة سمعية مساعدة لضعاف السمع</li>
          <li>لا تتوفر دورة مياه مهيأة للكراسي المتحركة</li>
        </ul>
      </div>
    </div>
  </div>
</section>
<section class="section bg-stone">
  <div class="wrap faq-layout">
    <div class="aside"><h2>أسئلة شائعة</h2><p>إجابات سريعة قبل أن تتواصل معنا.</p></div>
    {faq_list(GENERAL_FAQ)}
  </div>
</section>"""
    page("contact.html", f"تواصل معنا | اطلب عرض سعر – {PHONE_SHOW} | {NAME}",
         "اطلب عرض سعر من مؤسسه العنزي لبيوت الشعر والخيام والمظلات في الرياض. اتصل أو راسلنا على الواتساب 0551600310، يوميًا 9 ص – 5 م.",
         body, og_img="modern-tent-dusk", schema=[faq_schema(GENERAL_FAQ)],
         crumbs=[("index.html", "الرئيسية"), ("contact.html", "تواصل معنا")])


def build_404():
    body = f"""<section class="wrap notfound">
  <div>
    <strong>404</strong>
    <h1>لم نجد هذه الصفحة</h1>
    <p>ربما تغيّر الرابط. يمكنك العودة للرئيسية أو تصفح خدماتنا.</p>
    <div class="btn-row"><a class="btn btn-primary" href="index.html">الصفحة الرئيسية</a><a class="btn btn-outline" href="services.html">خدماتنا</a></div>
  </div>
</section>"""
    page("404.html", f"الصفحة غير موجودة | {NAME}", "الصفحة المطلوبة غير موجودة.", body)


def build_sitemap():
    pages = ["", "services.html"] + [s["slug"] + ".html" for s in SERVICES] + ["gallery.html", "about.html", "contact.html"]
    urls = "\n".join(f"  <url><loc>{DOMAIN}/{p}</loc><lastmod>2026-12-29</lastmod></url>" for p in pages)
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n')


if __name__ == "__main__":
    build_home()
    build_services()
    for s in SERVICES:
        build_service(s)
    build_gallery()
    build_about()
    build_contact()
    build_404()
    build_sitemap()
    print("built", len(SERVICES) + 6, "pages")

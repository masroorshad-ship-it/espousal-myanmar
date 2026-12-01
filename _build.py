#!/usr/bin/env python3
"""Builds the Myanmar site pages (Burmese first, English second) from one template.

Run from the repo root:  python3 _build.py
Writes the home page, Sobha Central and one page per entry in PROJECTS, in Burmese and English.
Site: https://mm.espousalconstruction.com (GitHub Pages, CNAME file).
To add a project (any developer): add an entry to PROJECTS; photos go in /assets/img/<folder>/.
"""
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
IMG = '/assets/img/'
PIXEL_ID = '806806699194177'
VER = '20261201a'
WA = 'https://wa.me/971506429453?text=' + 'Hi%2C%20I%27m%20interested%20in%20Sobha%20Central%2C%20Dubai%20(Myanmar%20site).%20Please%20send%20me%20the%20price%20list%20and%20floor%20plans.'
# Kyat figures use the Central Bank of Myanmar reference rate (1 AED ≈ 571.8 MMK, Oct 2026).
# The informal market rate is roughly double, so every page says the MMK amount is approximate.
MMK_NOTE_MY = 'ကျပ်ငွေ ပမာဏများသည် ဗဟိုဘဏ် ရည်ညွှန်းနှုန်း (1 AED ≈ 572 ကျပ်) ဖြင့် ခန့်မှန်းချက်သာ ဖြစ်ပါသည်။'
MMK_NOTE_EN = 'MMK amounts are approximate, at the Central Bank reference rate (1 AED ≈ 572 MMK).'

T = {
    'my': {
        'html_lang': 'my',
        'nav': [('#projects', 'ပရောဂျက်များ'), ('#why', 'ဘာကြောင့် ဒူဘိုင်း'), ('#how', 'ဝယ်ယူပုံ အဆင့်များ'), ('#contact', 'ဆက်သွယ်ရန်')],
        'nav_project': [('#towers', 'မျှော်စင်များ'), ('#plan', 'ငွေပေးချေမှု'), ('#location', 'တည်နေရာ'), ('#faq', 'မေးလေ့ရှိသော မေးခွန်းများ'), ('#contact', 'ဆက်သွယ်ရန်')],
        'home_title': 'Espousal | ဒူဘိုင်း ဇိမ်ခံ အိမ်ရာ ပရောဂျက်များ',
        'home_desc': 'ဒူဘိုင်းရှိ ထိပ်တန်း developer များ၏ ဇိမ်ခံ အိမ်ရာ ပရောဂျက်များကို မြန်မာ ဝယ်ယူသူများအတွက် Espousal မှ မိတ်ဆက်ပေးပါသည်။',
        'hero_eyebrow': 'ဒူဘိုင်း · ဇိမ်ခံ အိမ်ရာများ',
        'hero_h1': 'ဒူဘိုင်းရှိ <span class="gold">သင့်နေအိမ်</span>',
        'hero_tag': 'မြန်မာ ဝယ်ယူသူများအတွက် ရွေးချယ်ထားသော ပရောဂျက်များ',
        'hero_sub': 'ဒူဘိုင်းရှိ ထိပ်တန်း developer များ၏ ပရောဂျက်များကို Espousal မှ မိတ်ဆက်ပေးပြီး ရွေးချယ်ခြင်းမှ သော့လက်ခံရယူခြင်းအထိ လမ်းညွှန်ပေးပါသည်။',
        'cta_projects': 'ပရောဂျက်များ ကြည့်ရန်',
        'cta_details': 'အသေးစိတ် တောင်းခံရန်',
        'proj_eyebrow': 'ပရောဂျက်များ',
        'proj_title': 'ရွေးချယ်ထားသော <span class="gold">ပရောဂျက်များ</span>',
        'proj_sub': 'ပရောဂျက်တစ်ခုကို ရွေးချယ်ပြီး အသေးစိတ်၊ စျေးနှုန်းနှင့် brochure များကို ကြည့်ရှုပါ။',
        'flag_new': 'ယခု ရောင်းချနေပြီ',
        'sc_meta': 'Sobha Realty · Sheikh Zayed Road, ဒူဘိုင်း',
        'sc_text': 'Sheikh Zayed Road ပေါ်ရှိ မျှော်စင် 6 ခု။ အိပ်ခန်း 1, 2 နှင့် 3 ခန်း နေအိမ်များ။ AED 1.78 သန်း (≈ ကျပ်သိန်း 10,180) မှ စတင်။',
        'view_project': 'ပရောဂျက် ကြည့်ရန်',
        'soon_title': 'နောက်ထပ် developer များ မကြာမီ',
        'soon_text': 'အခြား ထိပ်တန်း developer များ၏ ပရောဂျက်များကို မကြာမီ ထည့်သွင်းပါမည်။ စာရင်းသွင်းထားပါက ဦးစွာ အသိပေးပါမည်။',
        'soon_btn': 'အသိပေးချက် ရယူရန်',
        'why_eyebrow': 'ဘာကြောင့် ဒူဘိုင်း',
        'why_title': 'ဒူဘိုင်းတွင် <span class="gold">အိမ်ပိုင်ဆိုင်ခြင်း</span>',
        'why': [
            ('နိုင်ငံခြားသားများ ပိုင်ဆိုင်ခွင့်', 'ဒူဘိုင်း၏ သတ်မှတ်ထားသော ဒေသများတွင် နိုင်ငံခြားသားများသည် freehold အိမ်ခြံမြေကို အပြည့်အဝ ပိုင်ဆိုင်နိုင်ပါသည်။'),
            ('လွယ်ကူသော ငွေပေးချေမှု', 'ဆောက်လုပ်ဆဲကာလအတွင်း အရစ်ကျ ပေးချေပြီး ကျန်ငွေကို အိမ်ပြီးစီးချိန်တွင် ပေးချေနိုင်သော အစီအစဉ်များ ရှိပါသည်။'),
            ('ကမ္ဘာနှင့် ချိတ်ဆက်မှု', 'ဒူဘိုင်းသည် အာရှ၊ ဥရောပနှင့် အာဖရိကကို ချိတ်ဆက်ပေးသော လေကြောင်း အချက်အချာ မြို့ ဖြစ်ပါသည်။'),
            ('ယုံကြည်ရသော developer များ', 'Sobha Realty ကဲ့သို့ ဒီဇိုင်း၊ အင်ဂျင်နီယာနှင့် ဆောက်လုပ်ရေးကို ကိုယ်တိုင် လုပ်ဆောင်သော developer များနှင့်သာ လုပ်ဆောင်ပါသည်။'),
        ],
        'how_eyebrow': 'ဝယ်ယူပုံ အဆင့်များ',
        'how_title': 'ရိုးရှင်းသော <span class="gold">အဆင့် 4 ဆင့်</span>',
        'how': [
            ('စုံစမ်းမေးမြန်းခြင်း', 'ဖောင်ကို ဖြည့်ပါ။ စျေးနှုန်းစာရင်း၊ အခန်းပုံစံများနှင့် brochure ကို အီးမေးလ်ဖြင့် ပို့ပေးပါမည်။'),
            ('အခန်း ရွေးချယ်ခြင်း', 'video call ဖြင့် သို့မဟုတ် ဒူဘိုင်းသို့ လာရောက်ကြည့်ရှု၍ သင်နှင့် ကိုက်ညီသော အခန်းကို ရွေးချယ်ပါ။'),
            ('ကြိုတင် စာရင်းသွင်းခြင်း', 'developer ၏ KYC (ကိုယ်ရေးအချက်အလက်နှင့် ငွေကြေးရင်းမြစ် စစ်ဆေးမှု) ပြီးနောက် booking ငွေကို ပေးချေပါ။'),
            ('ပေးချေခြင်းနှင့် လက်ခံရယူခြင်း', 'payment plan အတိုင်း အရစ်ကျ ပေးချေပြီး အဆောက်အအုံ ပြီးစီးချိန်တွင် သော့ကို လက်ခံရယူပါ။'),
        ],
        'contact_eyebrow': 'ဆက်သွယ်ရန်',
        'contact_title': 'အသေးစိတ် <span class="gold">တောင်းခံရန်</span>',
        'contact_sub': 'အမည်နှင့် အီးမေးလ်ကို ဖြည့်ပါ။ ကျွန်ုပ်တို့၏ အကြံပေးမှ အီးမေးလ်ဖြင့် မကြာမီ ပြန်လည် ဆက်သွယ်ပါမည်။',
        'f_name': 'အမည်', 'f_email': 'အီးမေးလ်', 'f_phone': 'ဖုန်းနံပါတ်', 'f_city': 'မြို့', 'f_optional': '(မဖြည့်လည်း ရပါသည်)',
        'f_project': 'စိတ်ဝင်စားသော ပရောဂျက်', 'f_other': 'မသေချာသေးပါ / အခြား',
        'f_submit': 'ပေးပို့ရန်',
        'privacy': 'သင့်အချက်အလက်များကို Espousal အရောင်းအဖွဲ့နှင့်သာ မျှဝေပါမည်။',
        'privacy_link': 'ကိုယ်ရေးအချက်အလက် မူဝါဒ (English)',
        'email_us': 'သို့မဟုတ် အီးမေးလ် ပို့ရန်',
        'wa_us': 'သို့မဟုတ် WhatsApp ဖြင့် ဆက်သွယ်ရန်', 'wa_btn': 'WhatsApp ဖြင့် မေးမြန်းရန်',
        'footer_by': 'Espousal — Sobha Realty ၏ Authorised Channel Partner',
        'disclaimer': 'ဤဝက်ဘ်ဆိုက်ကို Espousal မှ လုပ်ဆောင်ပြီး developer များ၏ တရားဝင် ဝက်ဘ်ဆိုက် မဟုတ်ပါ။ ပုံများသည် ကွန်ပျူတာဖြင့် ဖန်တီးထားသော ပုံဖော်ချက်များ ဖြစ်ပါသည်။ စျေးနှုန်း၊ ငွေပေးချေမှု အစီအစဉ်၊ အရွယ်အစားနှင့် ပြီးစီးမည့်ရက်များသည် ခန့်မှန်းချက်သာ ဖြစ်ပြီး ကြိုတင် အသိပေးခြင်း မရှိဘဲ ပြောင်းလဲနိုင်ပါသည်။ ကျပ်ငွေ ပမာဏများသည် ဗဟိုဘဏ် ရည်ညွှန်းနှုန်း (1 AED ≈ 572 ကျပ်) ဖြင့် ခန့်မှန်း ပြောင်းလဲထားခြင်းသာ ဖြစ်ပြီး အမှန်တကယ် ငွေလဲနှုန်းနှင့် များစွာ ကွာခြားနိုင်ပါသည်။ ဝယ်ယူမှုတိုင်းသည် developer ၏ KYC/AML စစ်ဆေးမှုများနှင့် သက်ဆိုင်ပါသည်။',
        'js': {
            'invalid': 'အမည်နှင့် မှန်ကန်သော အီးမေးလ်ကို ဖြည့်ပေးပါ။',
            'sending': 'ပေးပို့နေသည်…',
            'ok': 'ကျေးဇူးတင်ပါသည်။ ကျွန်ုပ်တို့၏ အကြံပေးမှ အီးမေးလ်ဖြင့် မကြာမီ ဆက်သွယ်ပါမည်။',
            'okBrochure': 'ကျေးဇူးတင်ပါသည်။ brochure ကို ဒေါင်းလုဒ် လုပ်နေပါပြီ။',
            'fail': 'ယခု ပေးပို့၍ မရပါ။ ကျေးဇူးပြု၍ အီးမေးလ် ပို့ပေးပါ —',
            'contexts': {
                'general': {'title': 'အသေးစိတ် တောင်းခံရန်', 'sub': 'အမည်နှင့် အီးမေးလ်ကို ဖြည့်ပါ။ ကျွန်ုပ်တို့၏ အကြံပေးမှ မကြာမီ ဆက်သွယ်ပါမည်။', 'cta': 'ပေးပို့ရန်', 'subject': 'General Enquiry'},
                'price-list': {'title': 'စျေးနှုန်းစာရင်း ရယူရန်', 'sub': 'နောက်ဆုံး စျေးနှုန်းစာရင်း၊ အခန်းပုံစံများနှင့် ငွေပေးချေမှု အစီအစဉ်ကို အီးမေးလ်ဖြင့် ပို့ပေးပါမည်။', 'cta': 'စျေးနှုန်းစာရင်း ပို့ပေးပါ', 'subject': 'Price List Request'},
                'brochure': {'title': 'Brochure ဒေါင်းလုဒ်', 'sub': 'အချက်အလက် ဖြည့်ပြီး ပေးပို့သည်နှင့် brochure ကို ချက်ချင်း ဒေါင်းလုဒ် လုပ်ပါမည်။', 'cta': 'ပေးပို့ပြီး ဒေါင်းလုဒ်', 'subject': 'Brochure Download'},
                'offers': {'title': 'လက်ရှိ ကမ်းလှမ်းချက်များ', 'sub': 'developer ၏ လက်ရှိ ကမ်းလှမ်းချက်များကို အီးမေးလ်ဖြင့် ပို့ပေးပါမည်။', 'cta': 'ကမ်းလှမ်းချက်များ ပို့ပေးပါ', 'subject': 'Current Offers Request'},
                'notify': {'title': 'ပရောဂျက်အသစ် အသိပေးချက်', 'sub': 'ပရောဂျက်အသစ်များ ထွက်ရှိသည်နှင့် အီးမေးလ်ဖြင့် ဦးစွာ အသိပေးပါမည်။', 'cta': 'စာရင်းသွင်းရန်', 'subject': 'New Projects Alert'},
            },
        },
        # project page
        'sc_title': 'Sobha Central | Sheikh Zayed Road, ဒူဘိုင်း | Espousal',
        'sc_desc': 'Sobha Central — Sheikh Zayed Road ပေါ်ရှိ Sobha Realty ၏ မျှော်စင် 6 ခု။ AED 1.78 သန်းမှ စတင်။ 40% ဆောက်လုပ်ဆဲကာလ၊ 60% ပြီးစီးချိန်။',
        'back': '← ပရောဂျက်များ အားလုံး',
        'sc_eyebrow': 'Sobha Realty · Sheikh Zayed Road · ဒူဘိုင်း',
        'sc_tag': 'အားလုံး ချိတ်ဆက်ရာ နေရာ',
        'sc_sub': 'ဒူဘိုင်း၏ အထင်ကရ Sheikh Zayed Road ပေါ်တွင် အချင်းချင်း ချိတ်ဆက်ထားသော မျှော်စင် 6 ခု — မြင့်မားသော ပန်းခြံများ၊ ဈေးဝယ်စင်တာနှင့် ရုံးခန်းများကို နေရာတစ်ခုတည်းတွင် ရရှိနိုင်ပါသည်။',
        'from': 'စတင် စျေးနှုန်း', 'approx_usd': '≈ ကျပ်သိန်း 10,180',
        'plan_short': '40% ဆောက်လုပ်ဆဲ · 60% ပြီးစီးချိန်',
        'cta_price': 'စျေးနှုန်းစာရင်း ရယူရန်', 'cta_brochure': 'Brochure ဒေါင်းလုဒ်',
        'facts': [('6', 'မျှော်စင်'), ('G+94', 'အမြင့်ဆုံး မျှော်စင်'), ('175K', 'sq.ft. ရုံးခန်းနေရာ'), ('2029–30', 'ပြီးစီးမည့်နှစ်')],
        'towers_eyebrow': 'မျှော်စင်များ',
        'towers_title': 'မျှော်စင် 6 ခု။ <span class="gold">လိပ်စာ တစ်ခု။</span>',
        'towers_sub': 'မျှော်စင်တစ်ခုစီတွင် ကိုယ်ပိုင် ရှုခင်း၊ အခန်းအမျိုးအစားနှင့် ပြီးစီးမည့်ရက် ရှိပါသည်။',
        't_res': 'အခန်းအမျိုးအစား', 't_size': 'အရွယ်အစား', 't_hand': 'ပြီးစီးမည့်ရက်',
        'towers': [
            ('horizon', 'The Horizon', 'tower-horizon.jpg', 'ပထမဆုံး မျှော်စင်', 'အိပ်ခန်း 1 နှင့် 2', '568 – 1,554 sq.ft.', 'ဒီဇင်ဘာ 2029'),
            ('mirage', 'The Mirage', 'tower-mirage.jpg', 'ထောင့်စွန်းဆုံး မျှော်စင် · Marina ရှုခင်း', 'အိပ်ခန်း 1, 2 နှင့် 3', '648 – 1,862 sq.ft.', 'ဒီဇင်ဘာ 2030'),
            ('pinnacle', 'The Pinnacle', 'tower-pinnacle.jpg', 'အမြင့်ဆုံး လူနေ မျှော်စင်', 'အိပ်ခန်း 1 နှင့် 2', '565 – 1,086 sq.ft.', 'ဒီဇင်ဘာ 2030'),
            ('serene', 'The Serene', 'tower-serene.jpg', 'အိပ်ခန်း 3 ခန်း နေအိမ်များ', 'အိပ်ခန်း 3 (အိမ်ဖော်ခန်း ပါ)', '1,668 – 1,669 sq.ft.', 'ဒီဇင်ဘာ 2029'),
        ],
        'towers_req': [('The Tranquil', 'tower-tranquil.jpg'), ('The Eden', '../towers-night.jpg')],
        'req': 'အသေးစိတ်ကို တောင်းဆိုမှုဖြင့်', 'req_btn': 'အသေးစိတ် တောင်းခံရန်', 'brochure_btn': 'Brochure ဒေါင်းလုဒ်',
        'ben_eyebrow': 'အကျိုးကျေးဇူးများ',
        'ben_title': 'Espousal နှင့် <span class="gold">ဝယ်ယူခြင်း</span>',
        'ben': [
            ('Golden Visa အတွက် အရည်အချင်း ပြည့်မီနိုင်သော အိမ်များ', 'AED 2.47 သန်းမှ စတင်သော အိပ်ခန်း 2 နှင့် 3 ခန်း နေအိမ်များသည် UAE ၏ 10 နှစ် Golden Visa အတွက် အရည်အချင်း ပြည့်မီနိုင်ပါသည်။ ဗီဇာကို UAE အစိုးရမှ အတည်ပြုချထားပေးပြီး ဆောက်လုပ်ဆဲ အိမ်များအတွက် သတ်မှတ်ချက်များ ရှိပါသည်။'),
            ('လွယ်ကူသော ငွေပေးချေမှု', '40% ကို ဆောက်လုပ်ဆဲကာလအတွင်း အရစ်ကျ ပေးချေပြီး ကျန် 60% ကို ဒီဇင်ဘာ 2029 – 2030 တွင် အိမ်ပြီးစီးချိန်၌ ပေးချေပါ။'),
            ('အခမဲ့ virtual tour', 'ဒူဘိုင်းသို့ မလာမီ video call ဖြင့် အခန်းပုံစံများ၊ ရှုခင်းများနှင့် ပရောဂျက်ကို ကြည့်ရှုနိုင်ပါသည်။'),
            ('ကိုယ်ပိုင် အကြံပေး', 'အခန်း ရွေးချယ်ခြင်းမှ စာရွက်စာတမ်းများ၊ ငွေပေးချေမှုနှင့် သော့ လက်ခံရယူခြင်းအထိ တစ်ဆင့်ချင်း လမ်းညွှန်ပေးပါသည်။'),
        ],
        'ben_offer_title': 'ယခု ရရှိနိုင်သော အထူး ကမ်းလှမ်းချက်များ',
        'ben_offer_text': 'Sobha Central တွင် ရွေးချယ်ထားသော အခန်းများအတွက် developer မှ ကမ်းလှမ်းထားပါသည်။ ရရှိနိုင်သော အခန်းများနှင့် အသေးစိတ် စည်းကမ်းချက်များကို အီးမေးလ်ဖြင့် ပို့ပေးပါမည်။',
        'ben_offer_chips': ['20/80 ငွေပေးချေမှု — booking တွင် 20%၊ ပြီးစီးချိန်တွင် 80%', 'DLD မှတ်ပုံတင်ခ ကင်းလွတ်ခွင့်', 'Golden Visa အကြံပေးချက်'],
        'ben_offer_star': 'စည်းကမ်းချက်များ သက်ဆိုင်ပါသည်။ ရွေးချယ်ထားသော အခန်းများအတွက်သာ ဖြစ်ပြီး developer ၏ အတည်ပြုချက်နှင့် ရရှိနိုင်မှုအပေါ် မူတည်ပါသည်။ ကမ်းလှမ်းချက်များကို developer မှ ကြိုတင် အသိပေးခြင်း မရှိဘဲ ပြောင်းလဲ သို့မဟုတ် ရပ်ဆိုင်းနိုင်ပါသည်။',
        'ben_offer_btn': 'ကမ်းလှမ်းချက် အသေးစိတ် ရယူရန်',
        'ben_note': 'Golden Visa ကို UAE အစိုးရ၏ သတ်မှတ်ချက်များနှင့် အတည်ပြုချက်အရသာ ချထားပေးပါသည်။ Espousal မှ ဗီဇာကို အာမခံ မပေးပါ။',
        'plan_eyebrow': 'ငွေပေးချေမှု အစီအစဉ်',
        'plan_title': 'လွယ်ကူသော <span class="gold">ငွေပေးချေမှု</span>',
        'plan_a': 'ဆောက်လုပ်ဆဲ ကာလအတွင်း', 'plan_b': 'ပြီးစီးချိန်တွင်',
        'plan_note': 'အိပ်ခန်း 1 ခန်း AED 1.78 သန်း (≈ ကျပ်သိန်း 10,180) မှ၊ အိပ်ခန်း 2 ခန်း AED 2.47 သန်း (≈ ကျပ်သိန်း 14,120) မှ စတင်ပါသည်။ စျေးနှုန်းများသည် မျှော်စင်၊ အထပ်နှင့် ရှုခင်းအလိုက် ကွာခြားပါသည်။ ' + MMK_NOTE_MY,
        'amen_eyebrow': 'အထောက်အကူပြု ပစ္စည်းများ',
        'amen_title': 'အိမ်အောက်တွင် <span class="gold">အားလုံးရှိသည်</span>',
        'amen': ['ရေကူးကန်များ', 'ကလေး ရေကူးကန်', 'ဘောလုံးကွင်း', 'ခရစ်ကတ် ကွင်း', 'အားကစားခန်း', 'ယောဂ စတူဒီယို', 'အပြင်ဘက် ရုပ်ရှင်ရုံ', 'မိသားစု BBQ နေရာ', 'ကလေး ကစားကွင်း', 'ပန်းခြံများ', 'ခွေး ပန်းခြံ', 'စာကြည့်တိုက်', 'ရေနွေးငွေ့နှင့် ဆောနာ', 'ဈေးဝယ်စင်တာ'],
        'loc_eyebrow': 'တည်နေရာ',
        'loc_title': 'အရာအားလုံးနှင့် <span class="gold">နီးကပ်သည်</span>',
        'loc_sub': 'Bluewaters နှင့် JLT လမ်းဆုံတွင် တည်ရှိပြီး Jebel Ali Metro ဘူတာသို့ လမ်းလျှောက် ရောက်နိုင်ပါသည်။ ကိုယ်ပိုင် တံတားနှင့် လမ်းကြောင်းများဖြင့် Sheikh Zayed Road သို့ တိုက်ရိုက် ချိတ်ဆက်ထားပါသည်။',
        'min': 'မိနစ်',
        'times': [('Dubai Marina နှင့် JLT', '5'), ('JBR နှင့် Ain Dubai', '10'), ('Palm Jumeirah', '12'), ('Mall of the Emirates', '15'), ('Al Maktoum နိုင်ငံတကာ လေဆိပ်', '25'), ('Downtown နှင့် Burj Khalifa', '25'), ('Dubai နိုင်ငံတကာ လေဆိပ် (DXB)', '28')],
        'times_note': 'ကားဖြင့် သွားရောက်ရန် ခန့်မှန်းကြာချိန်များ ဖြစ်ပါသည်။',
        'gal_eyebrow': 'ဓာတ်ပုံများ',
        'faq_eyebrow': 'မေးလေ့ရှိသော မေးခွန်းများ',
        'faq': [
            ('မြန်မာ နိုင်ငံသားများ ဝယ်ယူနိုင်ပါသလား။', 'ဒူဘိုင်း၏ သတ်မှတ်ထားသော ဒေသများတွင် နိုင်ငံခြားသားများ freehold အိမ်ခြံမြေ ဝယ်ယူနိုင်ပါသည်။ ဝယ်ယူမှုတိုင်းသည် developer ၏ ကိုယ်ရေးအချက်အလက်နှင့် ငွေကြေးရင်းမြစ် စစ်ဆေးမှု (KYC/AML) နှင့် သက်ဆိုင်ပါသည်။ သင့်အတွက် လိုအပ်ချက်များကို ကျွန်ုပ်တို့၏ အကြံပေးမှ အတည်ပြုပေးပါမည်။'),
            ('ဒူဘိုင်းသို့ ကိုယ်တိုင် လာရန် လိုအပ်ပါသလား။', 'အခန်းများကို video call ဖြင့် ကြည့်ရှုနိုင်ပါသည်။ booking နှင့် စာချုပ် လုပ်ထုံးလုပ်နည်းများကို developer ၏ လိုအပ်ချက်အတိုင်း ကျွန်ုပ်တို့၏ အကြံပေးမှ အသေးစိတ် ရှင်းပြပေးပါမည်။'),
            ('ငွေကို မည်သို့ ပေးချေရပါသလဲ။', 'ငွေပေးချေမှုများကို developer ၏ တရားဝင် ဘဏ်အကောင့်သို့ တိုက်ရိုက် ပေးချေရပါသည်။ နိုင်ငံခြားသို့ ငွေလွှဲပြောင်းခြင်းဆိုင်ရာ သင့်နိုင်ငံ၏ စည်းမျဉ်းများကို ကြိုတင် စစ်ဆေးပါ။'),
            ('အိမ်ကို မည်သည့်အချိန်တွင် လက်ခံရယူရမည်နည်း။', 'မျှော်စင်အလိုက် ကွာခြားပါသည် — The Horizon နှင့် The Serene သည် ဒီဇင်ဘာ 2029၊ The Mirage နှင့် The Pinnacle သည် ဒီဇင်ဘာ 2030 (ခန့်မှန်း ပြီးစီးမည့်ရက်) ဖြစ်ပါသည်။'),
        ],
        'switch': [('my', 'မြန်မာ'), ('en', 'English')],
    },
    'en': {
        'html_lang': 'en',
        'nav': [('#projects', 'Projects'), ('#why', 'Why Dubai'), ('#how', 'How to Buy'), ('#contact', 'Contact')],
        'nav_project': [('#towers', 'Towers'), ('#plan', 'Payment Plan'), ('#location', 'Location'), ('#faq', 'FAQ'), ('#contact', 'Contact')],
        'home_title': 'Espousal | Luxury Dubai Property for Myanmar Buyers',
        'home_desc': 'Espousal presents selected luxury residential projects by leading Dubai developers to buyers from Myanmar.',
        'hero_eyebrow': 'Dubai · Luxury Residences',
        'hero_h1': 'Your home <span class="gold">in Dubai</span>',
        'hero_tag': 'Selected projects for buyers from Myanmar',
        'hero_sub': 'Espousal presents projects by Dubai’s leading developers and guides you from choosing a home to receiving your keys.',
        'cta_projects': 'View Projects',
        'cta_details': 'Request Details',
        'proj_eyebrow': 'Projects',
        'proj_title': 'Selected <span class="gold">projects</span>',
        'proj_sub': 'Choose a project to see its details, prices and brochures.',
        'flag_new': 'Now selling',
        'sc_meta': 'Sobha Realty · Sheikh Zayed Road, Dubai',
        'sc_text': 'Six towers on Sheikh Zayed Road. One, two and three bedroom residences from AED 1.78M (≈ MMK 1,018 million).',
        'view_project': 'View Project',
        'soon_title': 'More developers coming soon',
        'soon_text': 'Projects by other leading Dubai developers will be added soon. Register and we will tell you first.',
        'soon_btn': 'Get Notified',
        'why_eyebrow': 'Why Dubai',
        'why_title': 'Owning a home <span class="gold">in Dubai</span>',
        'why': [
            ('Ownership for foreigners', 'Foreign nationals can fully own freehold property in Dubai’s designated areas.'),
            ('Easy payment plans', 'Pay in instalments during construction and the balance when the building is completed.'),
            ('Connected to the world', 'Dubai is an aviation hub linking Asia, Europe and Africa.'),
            ('Trusted developers', 'We work only with developers such as Sobha Realty, who design, engineer and build in-house.'),
        ],
        'how_eyebrow': 'How to Buy',
        'how_title': 'Four <span class="gold">simple steps</span>',
        'how': [
            ('Enquire', 'Fill in the form and we will email you the price list, floor plans and brochure.'),
            ('Choose your home', 'View homes on a video call or visit Dubai, and choose the one that suits you.'),
            ('Reserve', 'Pay the booking amount after the developer’s KYC (identity and source-of-funds checks).'),
            ('Pay and receive', 'Pay in instalments as per the payment plan and receive your keys on completion.'),
        ],
        'contact_eyebrow': 'Contact',
        'contact_title': 'Request <span class="gold">details</span>',
        'contact_sub': 'Share your name and email. Our advisor will reply by email shortly.',
        'f_name': 'Name', 'f_email': 'Email', 'f_phone': 'Phone', 'f_city': 'City', 'f_optional': '(optional)',
        'f_project': 'Project of interest', 'f_other': 'Not sure yet / Other',
        'f_submit': 'Submit',
        'privacy': 'Your details are shared only with the Espousal sales team.',
        'privacy_link': 'Privacy Policy',
        'email_us': 'Or email us at',
        'wa_us': 'Or WhatsApp us on', 'wa_btn': 'Chat on WhatsApp',
        'footer_by': 'Espousal — Authorised Channel Partner of Sobha Realty',
        'disclaimer': 'This website is operated by Espousal and is not the official website of any developer. Images are computer-generated renderings. Prices, payment plans, sizes and completion dates are indicative and may change without notice. MMK amounts are approximate conversions at the Central Bank reference rate (1 AED ≈ 572 MMK) and can differ significantly from the rate you actually receive. Every purchase is subject to the developer’s KYC/AML checks.',
        'js': {
            'invalid': 'Please enter your name and a valid email address.',
            'sending': 'Sending…',
            'ok': 'Thank you. Our advisor will email you shortly.',
            'okBrochure': 'Thank you. Your brochure is downloading.',
            'fail': 'We couldn’t send that just now. Please email us at',
            'contexts': {
                'general': {'title': 'Request Details', 'sub': 'Share your name and email and our advisor will be in touch shortly.', 'cta': 'Submit', 'subject': 'General Enquiry'},
                'price-list': {'title': 'Get the Price List', 'sub': 'We will email you the latest price list, floor plans and payment plan.', 'cta': 'Send Me the Price List', 'subject': 'Price List Request'},
                'brochure': {'title': 'Download Brochure', 'sub': 'Fill in your details — the download starts as soon as you submit.', 'cta': 'Submit & Download', 'subject': 'Brochure Download'},
                'offers': {'title': 'Current Offers', 'sub': 'We will email you the developer’s current offers and payment plans.', 'cta': 'Send Me the Offers', 'subject': 'Current Offers Request'},
                'notify': {'title': 'New Project Alerts', 'sub': 'We will email you first when new projects are added.', 'cta': 'Register', 'subject': 'New Projects Alert'},
            },
        },
        'sc_title': 'Sobha Central | Sheikh Zayed Road, Dubai | Espousal',
        'sc_desc': 'Sobha Central — six towers by Sobha Realty on Sheikh Zayed Road. From AED 1.78M. 40% during construction, 60% on completion.',
        'back': '← All projects',
        'sc_eyebrow': 'Sobha Realty · Sheikh Zayed Road · Dubai',
        'sc_tag': 'Where it all connects.',
        'sc_sub': 'Six interconnected towers on Dubai’s iconic Sheikh Zayed Road — with elevated parks, a retail mall and premium offices, all within one address.',
        'from': 'Starting from', 'approx_usd': '≈ MMK 1,018 million',
        'plan_short': '40% during construction · 60% on completion',
        'cta_price': 'Get the Price List', 'cta_brochure': 'Download Brochure',
        'facts': [('6', 'Towers'), ('G+94', 'Tallest tower'), ('175K', 'Sq.ft. of offices'), ('2029–30', 'Handover by tower')],
        'towers_eyebrow': 'Towers',
        'towers_title': 'Six towers. <span class="gold">One address.</span>',
        'towers_sub': 'Each tower has its own views, residence mix and handover date.',
        't_res': 'Residences', 't_size': 'Sizes', 't_hand': 'Handover',
        'towers': [
            ('horizon', 'The Horizon', 'tower-horizon.jpg', 'The first tower', '1 & 2 Bedroom', '568 – 1,554 sq.ft.', 'December 2029'),
            ('mirage', 'The Mirage', 'tower-mirage.jpg', 'The cornermost tower · Marina views', '1, 2 & 3 Bedroom', '648 – 1,862 sq.ft.', 'December 2030'),
            ('pinnacle', 'The Pinnacle', 'tower-pinnacle.jpg', 'The tallest residential tower', '1 & 2 Bedroom', '565 – 1,086 sq.ft.', 'December 2030'),
            ('serene', 'The Serene', 'tower-serene.jpg', 'Three bedroom residences', '3 Bedroom with maid’s room', '1,668 – 1,669 sq.ft.', 'December 2029'),
        ],
        'towers_req': [('The Tranquil', 'tower-tranquil.jpg'), ('The Eden', '../towers-night.jpg')],
        'req': 'Details on request', 'req_btn': 'Request Details', 'brochure_btn': 'Download Brochure',
        'ben_eyebrow': 'Benefits',
        'ben_title': 'Buying with <span class="gold">Espousal</span>',
        'ben': [
            ('Golden Visa eligible homes', 'Two and three bedroom residences from AED 2.47M may qualify for the UAE 10-year Golden Visa. The visa is granted by the UAE government, and off-plan homes have extra conditions — ask us how it works.'),
            ('An easy payment plan', 'Pay 40% in instalments during construction and the remaining 60% on completion, in December 2029 – 2030 depending on the tower.'),
            ('Free virtual tour', 'See the layouts, views and the project on a video call before you travel to Dubai.'),
            ('Your personal advisor', 'Step-by-step help from choosing a home to documents, payments and receiving your keys.'),
        ],
        'ben_offer_title': 'Special offers — available now',
        'ben_offer_text': 'Offered by the developer on selected units at Sobha Central. We will email you the eligible units and full terms.',
        'ben_offer_chips': ['20/80 payment plan — 20% on booking, 80% on completion', 'DLD registration fee waiver', 'Golden Visa guidance'],
        'ben_offer_star': 'T&C apply. Selected units only, subject to availability and developer approval. Offers may be changed or withdrawn by the developer without notice.',
        'ben_offer_btn': 'Get Offer Details',
        'ben_note': 'The Golden Visa is subject to UAE government criteria and approval. Espousal does not guarantee visa approval.',
        'plan_eyebrow': 'Payment Plan',
        'plan_title': 'An easy <span class="gold">payment plan</span>',
        'plan_a': 'During construction', 'plan_b': 'On completion',
        'plan_note': 'One bedroom from AED 1.78M (≈ MMK 1,018 million); two bedroom from AED 2.47M (≈ MMK 1,412 million). Prices vary by tower, floor and view. ' + MMK_NOTE_EN,
        'amen_eyebrow': 'Amenities',
        'amen_title': 'Everything, <span class="gold">just downstairs</span>',
        'amen': ['Lap & leisure pools', 'Children’s pool', 'Football ground', 'Cricket enclosure', 'Indoor gym', 'Yoga studio', 'Outdoor cinema', 'Family BBQ', 'Children’s play area', 'Gardens', 'Dog park', 'Library', 'Steam & sauna', 'Retail mall'],
        'loc_eyebrow': 'Location',
        'loc_title': 'Minutes from <span class="gold">everything</span>',
        'loc_sub': 'At the Bluewaters & JLT interchange, within walking distance of Jebel Ali Metro, with its own bridge and lanes onto Sheikh Zayed Road.',
        'min': 'min',
        'times': [('Dubai Marina & JLT', '5'), ('JBR & Ain Dubai', '10'), ('Palm Jumeirah', '12'), ('Mall of the Emirates', '15'), ('Al Maktoum Int’l Airport', '25'), ('Downtown & Burj Khalifa', '25'), ('Dubai Int’l Airport (DXB)', '28')],
        'times_note': 'Approximate drive times.',
        'gal_eyebrow': 'Gallery',
        'faq_eyebrow': 'FAQ',
        'faq': [
            ('Can citizens of Myanmar buy?', 'Foreign nationals can buy freehold property in Dubai’s designated areas. Every purchase is subject to the developer’s identity and source-of-funds checks (KYC/AML); our advisor will confirm the requirements for your case.'),
            ('Do I need to travel to Dubai?', 'You can view homes on a video call. Our advisor will explain the booking and contract steps as required by the developer.'),
            ('How do I pay?', 'Payments are made directly to the developer’s official bank account. Please check your country’s rules on sending money abroad before you book.'),
            ('When is handover?', 'It depends on the tower — The Horizon and The Serene: December 2029; The Mirage and The Pinnacle: December 2030 (anticipated completion).'),
        ],
        'switch': [('my', 'မြန်မာ'), ('en', 'English')],
    },
}

GALLERY = [('towers/tower-horizon.jpg', 'Sobha Central'), ('towers/g-living-1br.jpg', 'Living'), ('bedroom.jpg', 'Bedroom'),
           ('pool.jpg', 'Pool'), ('towers/g-park.jpg', 'Parks'), ('towers/g-lobby.jpg', 'Lobby')]


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def url(lang, page):
    base = '/' if lang == 'my' else '/en/'
    if page == 'home':
        return base
    return base + ('sobha-central' if page == 'sc' else page) + '.html'


def head(t, lang, page, title, desc, og=IMG + 'hero-aerial.jpg'):
    alt_my, alt_en = url('my', page), url('en', page)
    return f'''<!doctype html>
<html lang="{t['html_lang']}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(desc)}">
  <link rel="canonical" href="https://mm.espousalconstruction.com{url(lang, page)}">
  <link rel="alternate" hreflang="my" href="https://mm.espousalconstruction.com{alt_my}">
  <link rel="alternate" hreflang="en" href="https://mm.espousalconstruction.com{alt_en}">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(desc)}">
  <meta property="og:image" content="https://mm.espousalconstruction.com{og}">
  <meta name="theme-color" content="#0b0d1c">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Marcellus&family=Jost:wght@300;400;500&family=Noto+Sans+Myanmar:wght@300;400;500&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/assets/mm.css?v={VER}">
  <!-- Meta Pixel Code -->
  <script>
  !function(f,b,e,v,n,t,s){{if(f.fbq)return;n=f.fbq=function(){{n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)}};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
  fbq('init', '{PIXEL_ID}');
  fbq('track', 'PageView');
  </script>
  <noscript><img height="1" width="1" style="display:none" alt="" src="https://www.facebook.com/tr?id={PIXEL_ID}&ev=PageView&noscript=1"></noscript>
  <!-- End Meta Pixel Code -->
</head>
<body>
'''


def nav(t, lang, page):
    items = t['nav'] if page == 'home' else (t['nav_project'] if page == 'sc' else ([('#contact', t['contact_eyebrow'])] if page == 'news' else t['nav_p']))
    links = ''.join(f'<a href="{h}">{esc(n)}</a>' for h, n in items)
    if 'nav_news' in t and page != 'news':
        links += f'<a href="{url(lang, "news")}">{esc(t["nav_news"])}</a>'
    if page != 'home':
        links = f'<a href="{url(lang, "home")}">{esc(t["back"])}</a>' + links
    sw = ''.join(f'<a href="{url(code, page)}"{" class=\"is-on\"" if code == lang else ""} hreflang="{code}">{name}</a>' for code, name in t['switch'])
    return f'''<header class="nav">
  <a class="nav__brand" href="{url(lang, 'home')}" aria-label="Espousal"><img src="{IMG}espousal-lockup.png" alt="Espousal Construction" width="330" height="36"></a>
  <nav class="nav__links" id="navLinks">{links}</nav>
  <div class="lang" aria-label="Language">{sw}</div>
  <button class="nav__burger" id="burger" aria-label="Menu" aria-expanded="false"><span></span><span></span></button>
</header>
'''


def form(t, cls='', project_select=True, project='Sobha Central'):
    sel = ''
    if project_select:
        opts = ''.join(f'<option{" selected" if n == project else ""}>{n}</option>' for n in ['Sobha Central'] + [x['name'] for x in PROJECTS])
        sel = f'''<label class="field full"><span>{t['f_project']}</span><select name="project">{opts}<option value="Not sure / Other">{t['f_other']}</option></select></label>'''
    return f'''<form class="form {cls} js-enquiry" data-context="general" data-project="{project}" novalidate>
      <label class="field"><span>{t['f_name']}</span><input name="name" type="text" autocomplete="name" required></label>
      <label class="field"><span>{t['f_email']}</span><input name="email" type="email" autocomplete="email" required></label>
      <label class="field"><span>{t['f_phone']} <em>{t['f_optional']}</em></span><input name="phone" type="tel" autocomplete="tel" placeholder="+95 …"></label>
      <label class="field"><span>{t['f_city']} <em>{t['f_optional']}</em></span><input name="city" type="text" autocomplete="address-level2"></label>
      {sel}
      <div class="full"><button class="btn btn--gold" type="submit">{t['f_submit']}</button></div>
      <p class="form-msg full" role="status" aria-live="polite"></p>
      <p class="privacy full">{t['privacy']} <a href="/privacy.html">{t['privacy_link']}</a></p>
    </form>'''


def contact(t, project='Sobha Central'):
    return f'''<section class="section section--alt" id="contact">
  <div class="wrap">
    <div class="head"><p class="eyebrow">{t['contact_eyebrow']}</p><h2 class="title">{t['contact_title']}</h2><p class="sub">{t['contact_sub']}</p></div>
    {form(t, 'form--2', project=project)}
    <p class="note">{t['email_us']} <a href="mailto:masroorshad@gmail.com" style="text-decoration:underline">masroorshad@gmail.com</a></p>
    <p class="note">{t['wa_us']} <a href="{WA}" target="_blank" rel="noopener" style="text-decoration:underline">+971 50 642 9453</a></p>
  </div>
</section>
'''


def tail(t, project='Sobha Central'):
    return f'''<footer class="footer">
  <div class="wrap">
    <img src="{IMG}espousal-logo.png" alt="Espousal Construction" width="220" height="182" loading="lazy">
    <p>{t['footer_by']}</p>
    <p>{t['disclaimer']}</p>
    <p>© <span id="yr">2026</span> Espousal · <a href="mailto:masroorshad@gmail.com">masroorshad@gmail.com</a> · WhatsApp <a href="{WA}" target="_blank" rel="noopener">+971 50 642 9453</a></p>
  </div>
</footer>

<a class="wa-float" href="{WA}" target="_blank" rel="noopener" aria-label="{t['wa_btn']}"><svg viewBox="0 0 24 24" width="26" height="26" fill="currentColor" aria-hidden="true"><path d="M17.5 14.4c-.3-.1-1.7-.8-2-.9-.3-.1-.5-.1-.7.1-.2.3-.8.9-.9 1.1-.2.2-.3.2-.6.1-.3-.1-1.2-.5-2.3-1.4-.9-.8-1.4-1.7-1.6-2-.2-.3 0-.5.1-.6l.4-.5c.1-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.4s1 2.8 1.2 3c.1.2 2 3.1 4.9 4.3 2.4 1 2.9.8 3.4.7.5-.1 1.7-.7 2-1.4.2-.7.2-1.2.2-1.4-.1-.1-.3-.2-.6-.3zM12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2z"/></svg></a>

<div class="modal" id="modal" aria-hidden="true">
  <div class="modal__bg" data-close></div>
  <div class="modal__panel" role="dialog" aria-modal="true" aria-labelledby="modalTitle">
    <button class="modal__close" data-close aria-label="Close">×</button>
    <h3 id="modalTitle"></h3>
    <p class="sub" id="modalSub"></p>
    <form class="form js-enquiry" id="modalForm" data-context="general" data-project="{project}" novalidate>
      <label class="field"><span>{t['f_name']}</span><input name="name" type="text" autocomplete="name" required></label>
      <label class="field"><span>{t['f_email']}</span><input name="email" type="email" autocomplete="email" required></label>
      <label class="field"><span>{t['f_phone']} <em>{t['f_optional']}</em></span><input name="phone" type="tel" autocomplete="tel" placeholder="+95 …"></label>
      <button class="btn btn--gold btn--block" type="submit" id="modalSubmit">{t['f_submit']}</button>
      <p class="form-msg" role="status" aria-live="polite"></p>
      <p class="privacy">{t['privacy']} <a href="/privacy.html">{t['privacy_link']}</a></p>
    </form>
  </div>
</div>

<script>window.MM_TEXT = {json.dumps(t['js'], ensure_ascii=False)};</script>
<script src="/assets/mm.js?v={VER}"></script>
<script src="/assets/back.js?v={VER}" defer></script>
</body>
</html>
'''


def cards(t, lang):
    out = f'''<article class="card">
        <a class="card__img" href="{url(lang, 'sc')}"><img src="{IMG}towers/tower-horizon.jpg" alt="Sobha Central" loading="lazy"><span class="card__flag">{t['flag_new']}</span></a>
        <div class="card__body"><p class="card__meta">{t['sc_meta']}</p><h3>Sobha Central</h3><p>{t['sc_text']}</p>
          <a class="btn btn--gold" href="{url(lang, 'sc')}">{t['view_project']}</a></div>
      </article>'''
    for p in PROJECTS:
        L = p[lang]
        out += f'''<article class="card">
        <a class="card__img" href="{url(lang, p['slug'])}"><img src="{IMG}{p['img']}{p['card']}" alt="{esc(p['name'])}" loading="lazy"></a>
        <div class="card__body"><p class="card__meta">{L['meta']}</p><h3>{p['name']}</h3><p>{L['card']}</p>
          <a class="btn btn--gold" href="{url(lang, p['slug'])}">{t['view_project']}</a></div>
      </article>'''
    out += f'''<article class="card card--soon">
        <div class="card__body"><p class="card__meta">{t['dev_soon']}</p><h3>{t['soon_title']}</h3><p>{t['soon_text']}</p>
          <button class="btn btn--line" data-enquire="notify">{t['soon_btn']}</button></div>
      </article>'''
    return out


def home(t, lang):
    why = ''.join(f'<div class="feature"><h3>{a}</h3><p>{b}</p></div>' for a, b in t['why'])
    how = ''.join(f'<div class="feature"><h3>{a}</h3><p>{b}</p></div>' for a, b in t['how'])
    return head(t, lang, 'home', t['home_title'], t['home_desc']) + nav(t, lang, 'home') + f'''
<section class="hero" id="top">
  <div class="hero__bg"><img src="{IMG}hero-aerial.jpg" alt=""></div>
  <div class="wrap hero__in">
    <p class="eyebrow">{t['hero_eyebrow']}</p>
    <h1>{t['hero_h1']}</h1>
    <p class="hero__tag">{t['hero_tag']}</p>
    <p class="sub">{t['hero_sub']}</p>
    <div class="hero__actions">
      <a class="btn btn--gold" href="#projects">{t['cta_projects']}</a>
      <button class="btn btn--line" data-enquire="general">{t['cta_details']}</button>
    </div>
  </div>
</section>

<section class="section" id="projects">
  <div class="wrap">
    <div class="head"><p class="eyebrow">{t['proj_eyebrow']}</p><h2 class="title">{t['proj_title']}</h2><p class="sub">{t['proj_sub']}</p></div>
    <div class="grid grid--3">{cards(t, lang)}</div>
    </div>
  </div>
</section>

<section class="section section--alt" id="why">
  <div class="wrap">
    <div class="head"><p class="eyebrow">{t['why_eyebrow']}</p><h2 class="title">{t['why_title']}</h2></div>
    <div class="grid grid--4">{why}</div>
  </div>
</section>

<section class="section" id="how">
  <div class="wrap">
    <div class="head"><p class="eyebrow">{t['how_eyebrow']}</p><h2 class="title">{t['how_title']}</h2></div>
    <div class="grid grid--4 steps">{how}</div>
  </div>
</section>
''' + contact(t) + tail(t)


def sobha_central(t, lang):
    facts = ''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in t['facts'])
    ben = ''.join(f'<div class="feature"><h3>{x}</h3><p>{y}</p></div>' for x, y in t['ben'])
    offer_chips = ''.join(f'<span>{c}</span>' for c in t['ben_offer_chips'])
    towers = ''
    for key, name, img, line, res, size, hand in t['towers']:
        towers += f'''<article class="card tower">
        <div class="card__img"><img src="{IMG}towers/{img}" alt="{name}" loading="lazy"></div>
        <div class="card__body">
          <p class="card__meta">{line}</p><h3>{name}</h3>
          <dl><div><dt>{t['t_res']}</dt><dd>{res}</dd></div><div><dt>{t['t_size']}</dt><dd>{size}</dd></div><div><dt>{t['t_hand']}</dt><dd>{hand}</dd></div></dl>
          <button class="btn btn--line" data-enquire="brochure" data-item="{name}" data-brochure="{key}">{t['brochure_btn']}</button>
        </div>
      </article>'''
    for name, img in t['towers_req']:
        towers += f'''<article class="card tower tower--req">
        <div class="card__img"><img src="{IMG}towers/{img}" alt="{name}" loading="lazy"></div>
        <div class="card__body"><p class="card__meta">{t['req']}</p><h3>{name}</h3>
          <button class="btn btn--line" data-enquire="general" data-item="{name}">{t['req_btn']}</button></div>
      </article>'''
    amen = ''.join(f'<span>{a}</span>' for a in t['amen'])
    times = ''.join(f'<li><span>{a}</span><b>{b} {t["min"]}</b></li>' for a, b in t['times'])
    gal = ''.join(f'<img src="{IMG}{src}" alt="{alt}" loading="lazy">' for src, alt in GALLERY)
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in t['faq'])
    return head(t, lang, 'sc', t['sc_title'], t['sc_desc']) + nav(t, lang, 'sc') + f'''
<section class="hero" id="top">
  <div class="hero__bg"><img src="{IMG}hero-aerial.jpg" alt=""></div>
  <div class="wrap hero__in">
    <p class="eyebrow">{t['sc_eyebrow']}</p>
    <h1>Sobha <span class="gold">Central</span></h1>
    <p class="hero__tag">{t['sc_tag']}</p>
    <p class="sub">{t['sc_sub']}</p>
    <div class="hero__price"><span>{t['from']}</span><b>AED 1.78M</b><span>{t['approx_usd']}</span><i></i><span>{t['plan_short']}</span></div>
    <div class="hero__actions">
      <button class="btn btn--gold" data-enquire="price-list" data-item="Sobha Central">{t['cta_price']}</button>
      <button class="btn btn--line" data-enquire="brochure" data-item="Sobha Central" data-brochure="sobha-central">{t['cta_brochure']}</button>
    </div>
  </div>
</section>

<div class="wrap"><div class="facts">{facts}</div></div>

<section class="section" id="towers">
  <div class="wrap">
    <div class="head"><p class="eyebrow">{t['towers_eyebrow']}</p><h2 class="title">{t['towers_title']}</h2><p class="sub">{t['towers_sub']}</p></div>
    <div class="grid grid--3">{towers}</div>
  </div>
</section>

<section class="section" id="benefits">
  <div class="wrap">
    <div class="head"><p class="eyebrow">{t['ben_eyebrow']}</p><h2 class="title">{t['ben_title']}</h2></div>
    <div class="grid grid--4">{ben}</div>
    <div class="offer-box">
      <div><h3>{t['ben_offer_title']}</h3><p>{t['ben_offer_text']}</p><div class="chips chips--offer">{offer_chips}</div><p class="offer-star">{t['ben_offer_star']}</p></div>
      <button class="btn btn--gold" data-enquire="offers" data-item="Sobha Central">{t['ben_offer_btn']}</button>
    </div>
    <p class="note">{t['ben_note']}</p>
  </div>
</section>

<section class="section section--alt" id="plan">
  <div class="wrap">
    <div class="head"><p class="eyebrow">{t['plan_eyebrow']}</p><h2 class="title">{t['plan_title']}</h2></div>
    <div class="plan"><div><b>40%</b><span>{t['plan_a']}</span></div><div><b>60%</b><span>{t['plan_b']}</span></div></div>
    <p class="note">{t['plan_note']}</p>
    <div class="hero__actions"><button class="btn btn--gold" data-enquire="price-list" data-item="Sobha Central">{t['cta_price']}</button></div>
  </div>
</section>

<section class="section" id="amenities">
  <div class="wrap">
    <div class="head"><p class="eyebrow">{t['amen_eyebrow']}</p><h2 class="title">{t['amen_title']}</h2></div>
    <div class="chips">{amen}</div>
  </div>
</section>

<section class="section section--alt" id="location">
  <div class="wrap">
    <div class="head"><p class="eyebrow">{t['loc_eyebrow']}</p><h2 class="title">{t['loc_title']}</h2><p class="sub">{t['loc_sub']}</p></div>
    <ul class="times">{times}</ul>
    <p class="note">{t['times_note']}</p>
  </div>
</section>

<section class="section" id="gallery">
  <div class="wrap">
    <div class="head"><p class="eyebrow">{t['gal_eyebrow']}</p></div>
    <div class="gal">{gal}</div>
  </div>
</section>

<section class="section section--alt" id="faq">
  <div class="wrap">
    <div class="head"><p class="eyebrow">{t['faq_eyebrow']}</p></div>
    <div class="faq">{faq}</div>
  </div>
</section>
''' + contact(t).replace('section section--alt" id="contact"', 'section" id="contact"') + tail(t)


# ---------------------------------------------------------------------------
# More projects. Each one gets its own page from project_page() below.
# To add a project by another developer: copy one entry, change the text,
# put its photos in /assets/img/<slug>/ and add its brochures to BROCHURES in mm.js.
# ---------------------------------------------------------------------------
SOBHA = 'https://espousalsobha.com'
EXTRA_T = {
    'my': {
        'nav_p': [('#homes', 'အိမ်အမျိုးအစားများ'), ('#plan', 'ငွေပေးချေမှု'), ('#location', 'တည်နေရာ'), ('#faq', 'မေးလေ့ရှိသော မေးခွန်းများ'), ('#contact', 'ဆက်သွယ်ရန်')],
        'homes_eyebrow': 'အိမ်အမျိုးအစားများ',
        'homes_title': 'သင့်အတွက် <span class="gold">နေအိမ်</span> ရွေးချယ်ပါ',
        'p_price': 'စျေးနှုန်း', 'on_request': 'တောင်းဆိုမှုဖြင့်',
        'price_req': 'စျေးနှုန်းကို တောင်းဆိုမှုဖြင့်',
        'ben2_eyebrow': 'Espousal နှင့် ဝယ်ယူခြင်း',
        'gv_note': 'AED 2 သန်းနှင့် အထက် တန်ဖိုးရှိသော အိမ်များသည် UAE ၏ 10 နှစ် Golden Visa အတွက် အရည်အချင်း ပြည့်မီနိုင်ပါသည်။ ဗီဇာကို UAE အစိုးရမှ အတည်ပြုချထားပေးပြီး ဆောက်လုပ်ဆဲ အိမ်များအတွက် သတ်မှတ်ချက်များ ရှိပါသည်။ Espousal မှ ဗီဇာကို အာမခံ မပေးပါ။',
        'dev_soon': 'အခြား developer များ',
    },
    'en': {
        'nav_p': [('#homes', 'Homes'), ('#plan', 'Payment Plan'), ('#location', 'Location'), ('#faq', 'FAQ'), ('#contact', 'Contact')],
        'homes_eyebrow': 'Homes',
        'homes_title': 'Choose your <span class="gold">home</span>',
        'p_price': 'Price', 'on_request': 'On request',
        'price_req': 'Prices on request',
        'ben2_eyebrow': 'Buying with Espousal',
        'gv_note': 'Homes of AED 2 million or more may qualify for the UAE 10-year Golden Visa. The visa is granted by the UAE government, and off-plan homes have extra conditions. Espousal does not guarantee visa approval.',
        'dev_soon': 'Other developers',
    },
}
EXTRA_T['my'].update({
    'nav_news': 'သတင်းနှင့် ကမ်းလှမ်းချက်များ',
    'news_title': 'Espousal | Sobha Realty သတင်းနှင့် ကမ်းလှမ်းချက်များ',
    'news_desc': 'Sobha Realty ၏ နောက်ဆုံး ကမ်းလှမ်းချက်များ၊ ပရောဂျက်သစ်များနှင့် စျေးနှုန်း သတင်းများ။',
    'news_eyebrow': 'Sobha သတင်းနှင့် ကမ်းလှမ်းချက်များ',
    'news_h1': 'Sobha Realty ထံမှ <span class="gold">နောက်ဆုံးသတင်း</span>',
    'news_sub': 'ကမ်းလှမ်းချက်များ၊ ပရောဂျက်သစ်များနှင့် စျေးနှုန်း သတင်းများကို ကြေညာသည်နှင့် Espousal မှ မျှဝေပေးပါသည်။ သတင်းများကို English ဖြင့် ဖော်ပြထားပါသည်။',
})
EXTRA_T['en'].update({
    'nav_news': 'News',
    'news_title': 'Espousal | Sobha Realty News & Offers',
    'news_desc': 'The latest Sobha Realty offers, launches and price updates, shared by Espousal.',
    'news_eyebrow': 'Sobha News & Offers',
    'news_h1': 'Latest from <span class="gold">Sobha Realty</span>',
    'news_sub': 'Offers, launches and price updates, shared by Espousal as they are announced.',
})
for _k in EXTRA_T:
    T[_k].update(EXTRA_T[_k])

PROJECTS = [
    {
        'slug': 'sobha-sanctuary', 'name': 'Sobha Sanctuary', 'html': 'Sobha <span class="gold">Sanctuary</span>',
        'developer': 'Sobha Realty', 'img': 'sanctuary/', 'hero': 'hero-lagoon.jpg', 'card': 'hero-lagoon.jpg',
        'price': 'AED 999K', 'plan': (60, 40), 'brochure': 'sanctuary-woods',
        'gallery': ['greens-aerial.jpg', 'woods-living.jpg', 'grove-kitchen.jpg', 'green-walk.jpg', 'water-pool.jpg', 'woods-bedroom.jpg'],
        'homes': [
            ('woods-towers.jpg', 'The Woods', 'sanctuary-woods'),
            ('greens-garden-villas.jpg', 'The Greens', 'sanctuary-greens'),
            ('grove-estate-villa.jpg', 'The Grove', ''),
        ],
        'times': [],
        'my': {
            'meta': 'Sobha Realty · ဒူဘိုင်း',
            'card': 'ကမ်းခြေ ရေကန်ပါသော စိမ်းလန်းသည့် အိမ်ရာ မြို့သစ်။ တိုက်ခန်းများ AED 999K (≈ ကျပ်သိန်း 5,714) မှ စတင်ပြီး ဥယျာဉ်ဗီလာနှင့် ကိုယ်ပိုင်ရေကူးကန်ပါ ဗီလာများလည်း ရှိပါသည်။',
            'title': 'Sobha Sanctuary | ဒူဘိုင်း | Espousal',
            'desc': 'Sobha Sanctuary — ကမ်းခြေ ရေကန်နှင့် ပန်းခြံများပါသော Sobha Realty ၏ အိမ်ရာ မြို့သစ်။ The Woods တိုက်ခန်းများ AED 999K မှ စတင်။',
            'tag': 'အသက်ရှူချောင်သော နေရာ',
            'sub': 'မိသားစု 20,000 ခန့်အတွက် သဘာဝကို ဦးစားပေးထားသော အိမ်ရာ မြို့သစ် — မြေဧရိယာ၏ တစ်ဝက်ခန့်ကို ပန်းခြံနှင့် ဥယျာဉ်များအဖြစ် ထားရှိပြီး ကမ်းခြေ ရေကန်၊ 9 km ကျန်းမာရေး လမ်းလျှောက်လမ်းနှင့် The Woods၊ The Greens၊ The Grove ဟူသော ရပ်ကွက် 3 ခု ပါဝင်ပါသည်။',
            'mmk': '≈ ကျပ်သိန်း 5,714', 'plan_short': '60% ဆောက်လုပ်ဆဲ · 40% ပြီးစီးချိန် (The Woods)',
            'facts': [('37.5M', 'sq.ft. အိမ်ရာ မြို့သစ်'), ('~50%', 'ပန်းခြံနှင့် စိမ်းလန်းသော နေရာ'), ('800K', 'sq.ft. ပန်းခြံ'), ('9+ km', 'ကျန်းမာရေး လမ်းလျှောက်လမ်း')],
            'homes': [
                ('တိုက်ခန်းများ', [('အခန်းအမျိုးအစား', 'အိပ်ခန်း 1 နှင့် 2'), ('အရွယ်အစား', '540 – 964 sq.ft.'), ('စတင် စျေးနှုန်း', 'AED 999K')]),
                ('ဥယျာဉ်ဗီလာနှင့် Courtyard ဗီလာများ', [('အခန်းအမျိုးအစား', 'အိပ်ခန်း 4 နှင့် 5 (ကိုယ်ပိုင် ဓာတ်လှေကား)'), ('အိပ်ခန်း 4 အရွယ်အစား', '2,459 – 3,430 sq.ft.'), ('စျေးနှုန်း', 'တောင်းဆိုမှုဖြင့်')]),
                ('Estate ဗီလာများ', [('အခန်းအမျိုးအစား', 'အိပ်ခန်း 4, 5 နှင့် 6'), ('အရွယ်အစား', '~4,980 sq.ft. မှ'), ('ဗီလာတိုင်း', 'ကိုယ်ပိုင် ရေကူးကန် · ဥယျာဉ်ဝင်း')]),
            ],
            'plan_note': 'The Woods တွင် အိပ်ခန်း 1 ခန်း AED 999K (≈ ကျပ်သိန်း 5,714) မှ၊ အိပ်ခန်း 2 ခန်း AED 1.6 သန်း (≈ ကျပ်သိန်း 9,150) မှ စတင်ပါသည်။ ဗီလာ စျေးနှုန်းနှင့် ငွေပေးချေမှု အစီအစဉ်ကို တောင်းဆိုမှုဖြင့် ပို့ပေးပါမည်။ ' + MMK_NOTE_MY,
            'amen': ['ကမ်းခြေ ရေကန်', 'Lazy river', 'ဗဟို ပန်းခြံ', '9 km ကျန်းမာရေး လမ်းလျှောက်လမ်း', '~20 km စက်ဘီး လမ်း', 'အားကစား ဇုန်', 'ဈေးဝယ်စင်တာ', 'ရေဥယျာဉ်များ', 'ယောဂ မြက်ခင်း', 'ကလေး ကစားကွင်း'],
            'loc_sub': 'ဒူဘိုင်း၏ လျင်မြန်စွာ ဖွံ့ဖြိုးနေသော ကုန်းတွင်း ဒေသတွင် Sobha Elwood အနီး တည်ရှိပါသည်။ sq.ft. 37.5 သန်း ရှိသော အိမ်ရာ မြို့သစ်တွင် ဈေးဝယ်စင်တာ၊ နေ့စဉ် ဝန်ဆောင်မှုများနှင့် စက်ဘီးလမ်း ~20 km ပါဝင်ပါသည်။',
            'faq': [
                ('စတင် စျေးနှုန်း မည်မျှ ဖြစ်ပါသလဲ။', 'The Woods တွင် အိပ်ခန်း 1 ခန်း AED 999K မှ၊ အိပ်ခန်း 2 ခန်း AED 1.6 သန်း မှ စတင်ပါသည်။ The Greens နှင့် The Grove ဗီလာ စျေးနှုန်းများကို တောင်းဆိုမှုဖြင့် ပို့ပေးပါမည်။'),
                ('ငွေပေးချေမှု အစီအစဉ် မည်သို့ ဖြစ်ပါသလဲ။', 'The Woods အတွက် 60% ကို ဆောက်လုပ်ဆဲကာလအတွင်း၊ 40% ကို ပြီးစီးချိန်တွင် ပေးချေရပါသည်။ ဗီလာ ငွေပေးချေမှု အစီအစဉ်ကို တောင်းဆိုမှုဖြင့် ပို့ပေးပါမည်။'),
            ],
        },
        'en': {
            'meta': 'Sobha Realty · Dubai',
            'card': 'A green master community with a beach lagoon. Apartments from AED 999K (≈ MMK 571 million), plus garden and private-pool villas.',
            'title': 'Sobha Sanctuary | Dubai | Espousal',
            'desc': 'Sobha Sanctuary — a nature-led master community by Sobha Realty with a beach lagoon and parks. The Woods apartments from AED 999K.',
            'tag': 'Room to breathe.',
            'sub': 'A nature-led master community for around 20,000 families, with half its land given to parks and gardens, a beach lagoon, a 9 km wellness loop and three neighbourhoods: The Woods, The Greens and The Grove.',
            'mmk': '≈ MMK 571 million', 'plan_short': '60% during construction · 40% on completion (The Woods)',
            'facts': [('37.5M', 'Sq.ft. community'), ('~50%', 'Parks & green space'), ('800K', 'Sq.ft. of parks'), ('9+ km', 'Wellness loop')],
            'homes': [
                ('Apartments', [('Residences', '1 & 2 Bedroom'), ('Sizes', '540 – 964 sq.ft.'), ('From', 'AED 999K')]),
                ('Garden & courtyard villas', [('Residences', '4 & 5 Bedroom (private lift)'), ('4 BR sizes', '2,459 – 3,430 sq.ft.'), ('Price', 'On request')]),
                ('Estate villas', [('Residences', '4, 5 & 6 Bedroom'), ('Sizes', 'From ~4,980 sq.ft.'), ('Every villa', 'Private pool · courtyard')]),
            ],
            'plan_note': 'At The Woods, one bedroom from AED 999K (≈ MMK 571 million) and two bedroom from AED 1.6M (≈ MMK 915 million). Villa prices and payment plans on request. ' + MMK_NOTE_EN,
            'amen': ['Beach lagoon', 'Lazy river', 'Central park', '9 km wellness loop', '~20 km cycling network', 'Sports district', 'Community mall', 'Water gardens', 'Yoga lawn', 'Children’s play areas'],
            'loc_sub': 'In Dubai’s fast-growing inland corridor, near Sobha Elwood — a 37.5 million sq.ft. community with its own mall, everyday services and a ~20 km cycling network.',
            'faq': [
                ('What is the starting price?', 'At The Woods, one bedroom from AED 999K and two bedroom from AED 1.6M. Prices for The Greens and The Grove villas are on request.'),
                ('What is the payment plan?', 'At The Woods, 60% during construction and 40% on completion. Villa payment plans are shared on request.'),
            ],
        },
    },
    {
        'slug': 'sobha-elwood', 'name': 'Sobha Elwood', 'html': 'Sobha <span class="gold">Elwood</span>',
        'developer': 'Sobha Realty', 'img': 'elwood/', 'hero': 'hero.jpg', 'card': 'villa-4br.jpg',
        'price': 'AED 7.93M', 'plan': (60, 40), 'brochure': 'elwood',
        'gallery': ['park-amazon.jpg', 'living.jpg', 'kitchen.jpg', 'bedroom.jpg', 'clubhouse.jpg', 'meadow.jpg'],
        'homes': [('villa-4br.jpg', '4 BR Villa', 'elwood'), ('villa-5br-pool.jpg', '5 BR Villa', 'elwood'), ('villa-6br.jpg', '6 BR Villa', 'elwood')],
        'times': [('5', 'Dubai Rugby Sevens', 'Dubai Rugby Sevens'), ('8', 'Dubai Outlet Mall', 'Dubai Outlet Mall'), ('20', 'Downtown Dubai', 'Downtown Dubai'), ('25', 'Dubai နိုင်ငံတကာ လေဆိပ် (DXB)', 'Dubai Int’l Airport (DXB)')],
        'my': {
            'meta': 'Sobha Realty · Dubai–Al Ain Road, ဒူဘိုင်း',
            'card': 'သစ်တော ပန်းခြံ 7 ခုကြားရှိ ကိုယ်ပိုင် ရေကူးကန်ပါ သီးသန့် ဗီလာများ (အိပ်ခန်း 4, 5, 6)။ AED 7.93 သန်း (≈ ကျပ်သိန်း 45,360) မှ စတင်။',
            'title': 'Sobha Elwood ဗီလာများ | ဒူဘိုင်း | Espousal',
            'desc': 'Sobha Elwood — Dubai–Al Ain Road ပေါ်ရှိ ကိုယ်ပိုင် ရေကူးကန်ပါ ဗီလာများ။ AED 7.93 သန်းမှ စတင်။ 60/40 ငွေပေးချေမှု။',
            'tag': 'သစ်တောကြားက ဗီလာများ',
            'sub': 'Dubai–Al Ain Road ပေါ်တွင် ကမ္ဘာကျော် သစ်တောများကို အခြေခံထားသော ပန်းခြံ 7 ခုနှင့် သစ်ပင် 10,000 ကျော်ကြားရှိ ကိုယ်ပိုင် ရေကူးကန်ပါ သီးသန့် ဗီလာများ ဖြစ်ပါသည်။',
            'mmk': '≈ ကျပ်သိန်း 45,360', 'plan_short': '60% ဆောက်လုပ်ဆဲ · 40% ပြီးစီးချိန်',
            'facts': [('7', 'သစ်တော ပန်းခြံ'), ('10K+', 'သစ်ပင်'), ('47%', 'ပန်းခြံနှင့် ကွင်းပြင်'), ('40+', 'အထောက်အကူပြု ပစ္စည်း')],
            'homes': [
                ('ဗီလာ · အိပ်ခန်း 4', [('အခန်းအမျိုးအစား', 'အိပ်ခန်း 4 + အိမ်ဖော်ခန်း'), ('အရွယ်အစား', '~4,958 – 5,007 sq.ft.'), ('စတင် စျေးနှုန်း', 'AED 7.93 သန်း')]),
                ('ဗီလာ · အိပ်ခန်း 5', [('အခန်းအမျိုးအစား', 'အိပ်ခန်း 5 + အိမ်ဖော်ခန်း'), ('အရွယ်အစား', '~5,820 sq.ft.'), ('စျေးနှုန်း', 'တောင်းဆိုမှုဖြင့်')]),
                ('ဗီလာ · အိပ်ခန်း 6', [('အခန်းအမျိုးအစား', 'အိပ်ခန်း 6 + အိမ်ဖော်ခန်း'), ('အရွယ်အစား', '~7,193 sq.ft.'), ('စျေးနှုန်း', 'တောင်းဆိုမှုဖြင့်')]),
            ],
            'plan_note': 'ဗီလာများ AED 7.93 သန်း (≈ ကျပ်သိန်း 45,360) မှ စတင်ပြီး ဗီလာ အမျိုးအစားနှင့် မြေကွက်အလိုက် ကွာခြားပါသည်။ ဗီလာတိုင်းတွင် ကိုယ်ပိုင် ရေကူးကန် ပါဝင်ပါသည်။ ' + MMK_NOTE_MY,
            'amen': ['ကိုယ်ပိုင် ရေကူးကန်', 'သစ်တော ပန်းခြံ 7 ခု', 'Clubhouse', 'မြက်ခင်းပြင်', 'ပြေးလမ်းနှင့် စက်ဘီးလမ်း', 'အားကစားခန်း', 'ကလေး ကစားကွင်း', 'မိသားစု BBQ နေရာ'],
            'loc_sub': 'Dubai–Al Ain Road ပေါ်တွင် တည်ရှိပြီး Downtown Dubai နှင့် လေဆိပ်သို့ အလွယ်တကူ သွားရောက်နိုင်ပါသည်။',
            'faq': [
                ('ဗီလာ စျေးနှုန်း မည်မျှ ဖြစ်ပါသလဲ။', 'ဗီလာများ AED 7.93 သန်း (≈ ကျပ်သိန်း 45,360) မှ စတင်ပါသည်။ ဗီလာ အမျိုးအစားနှင့် မြေကွက်အလိုက် ကွာခြားပါသည်။'),
                ('ငွေပေးချေမှု အစီအစဉ် မည်သို့ ဖြစ်ပါသလဲ။', '60% ကို ဆောက်လုပ်ဆဲကာလအတွင်း၊ 40% ကို ပြီးစီးချိန်တွင် ပေးချေရပါသည်။'),
            ],
        },
        'en': {
            'meta': 'Sobha Realty · Dubai–Al Ain Road, Dubai',
            'card': 'Standalone 4, 5 & 6 bedroom villas with private pools among seven forest parks. From AED 7.93M (≈ MMK 4,536 million).',
            'title': 'Sobha Elwood Villas | Dubai | Espousal',
            'desc': 'Sobha Elwood — standalone villas with private pools on Dubai–Al Ain Road. From AED 7.93M with a 60/40 payment plan.',
            'tag': 'Villas among the forests.',
            'sub': 'Standalone villas with private pools, set among seven parks inspired by the world’s great forests and more than 10,000 trees on Dubai–Al Ain Road.',
            'mmk': '≈ MMK 4,536 million', 'plan_short': '60% during construction · 40% on completion',
            'facts': [('7', 'Forest-inspired parks'), ('10K+', 'Trees'), ('47%', 'Open space & parks'), ('40+', 'Amenities')],
            'homes': [
                ('4 Bedroom villa', [('Residences', '4 BR + maid’s room'), ('Size', '~4,958 – 5,007 sq.ft.'), ('From', 'AED 7.93M')]),
                ('5 Bedroom villa', [('Residences', '5 BR + maid’s room'), ('Size', '~5,820 sq.ft.'), ('Price', 'On request')]),
                ('6 Bedroom villa', [('Residences', '6 BR + maid’s room'), ('Size', '~7,193 sq.ft.'), ('Price', 'On request')]),
            ],
            'plan_note': 'Villas from AED 7.93M (≈ MMK 4,536 million); prices vary by villa type and plot. Every villa has a private pool. ' + MMK_NOTE_EN,
            'amen': ['Private pools', 'Seven forest parks', 'Clubhouse', 'Meadow lawns', 'Jogging & cycling tracks', 'Fitness centre', 'Children’s play areas', 'Family BBQ'],
            'loc_sub': 'On Dubai–Al Ain Road, with quick access to Downtown Dubai and the airport.',
            'faq': [
                ('What is the starting price?', 'Villas start from AED 7.93M (≈ MMK 4,536 million). Prices vary by villa type and plot.'),
                ('What is the payment plan?', '60% during construction and 40% on completion.'),
            ],
        },
    },
    {
        'slug': 'the-element', 'name': 'The Element at Sobha One', 'html': 'The <span class="gold">Element</span>',
        'developer': 'Sobha Realty', 'img': 'element/', 'hero': 'hero.jpg', 'card': 'towers-dusk.jpg',
        'price': '', 'plan': None, 'brochure': 'element',
        'gallery': ['skyline-view.jpg', 'rooftop-pool.jpg', 'living-view.jpg', 'bedroom.jpg', 'podium-park.jpg', 'creek-sunset.jpg'],
        'homes': [('living-view.jpg', '1 BR', 'element'), ('bedroom.jpg', '2 BR', 'element'), ('skyline-view.jpg', '3 BR', 'element'), ('towers-dusk.jpg', '4 BR', 'element')],
        'times': [('5', 'Ras Al Khor', 'Ras Al Khor'), ('10', 'Meydan', 'Meydan'), ('12', 'Dubai နိုင်ငံတကာ လေဆိပ် (DXB)', 'Dubai Int’l Airport (DXB)'), ('12', 'Business Bay', 'Business Bay'), ('15', 'Dubai Mall နှင့် Burj Khalifa', 'Dubai Mall & Burj Khalifa'), ('25', 'Palm Jumeirah', 'Palm Jumeirah')],
        'my': {
            'meta': 'Sobha Realty · Sobha One, Ras Al Khor Road, ဒူဘိုင်း',
            'card': 'Downtown နှင့် Dubai Creek ရှုခင်းပါသော အိပ်ခန်း 1 မှ 4 ခန်း တိုက်ခန်းများ။ 18-hole pitch & putt ဂေါက်ကွင်း အနီး။',
            'title': 'The Element at Sobha One | ဒူဘိုင်း | Espousal',
            'desc': 'The Element — Sobha One ရှိ Sobha Realty ၏ အိပ်ခန်း 1 မှ 4 ခန်း တိုက်ခန်းများ။ Downtown၊ Dubai Creek နှင့် Ras Al Khor ရှုခင်းများ။',
            'tag': 'Downtown နှင့် Creek ရှုခင်းများ',
            'sub': 'Sobha One အိမ်ရာအတွင်းရှိ သီးသန့် မျှော်စင်တစ်ခု ဖြစ်ပြီး Ras Al Khor တောရိုင်းတိရစ္ဆာန် ဘေးမဲ့တော၊ Dubai Creek နှင့် Downtown Dubai မြို့ပြ ရှုခင်းများကို မြင်တွေ့နိုင်ပါသည်။',
            'plan_short': 'အိပ်ခန်း 1 – 4 ခန်း · အထပ် 60',
            'facts': [('1–4', 'အိပ်ခန်း တိုက်ခန်းများ'), ('60', 'လူနေ အထပ်'), ('270°', 'ခေါင်မိုး ရေကူးကန် ရှုခင်း'), ('18', 'hole pitch & putt ဂေါက်ကွင်း')],
            'homes': [
                ('အိပ်ခန်း 1 ခန်း', [('အခန်း', 'အိပ်ခန်း 1 + powder room'), ('အရွယ်အစား', '~737 – 754 sq.ft.'), ('အထပ်', '10 – 33')]),
                ('အိပ်ခန်း 2 ခန်း', [('အခန်း', 'အိပ်ခန်း 2 + powder room'), ('အရွယ်အစား', '~1,184 – 1,516 sq.ft.'), ('အထပ်', '10 – 33')]),
                ('အိပ်ခန်း 3 ခန်း', [('အခန်း', 'အိပ်ခန်း 3 + အိမ်ဖော်ခန်း'), ('အရွယ်အစား', '~1,853 – 1,958 sq.ft.'), ('အထပ်', '37 – 60')]),
                ('အိပ်ခန်း 4 ခန်း', [('အခန်း', 'အိပ်ခန်း 4 + အိမ်ဖော်ခန်း'), ('အရွယ်အစား', '~2,442 sq.ft.'), ('အထပ်', '37 – 60')]),
            ],
            'amen': ['ခေါင်မိုး ရေကူးကန် (270° ရှုခင်း)', 'Padel ကွင်း', 'အပြင်ဘက်နှင့် အတွင်းဘက် အားကစားခန်း', 'Pilates နှင့် ယောဂ စတူဒီယို', 'ရုပ်ရှင်ခန်း', 'Co-working lounge', 'ကလေး ကလပ်', '18-hole pitch & putt ဂေါက်ကွင်း', 'ရေကန်ဘေး စားသောက်ဆိုင်တန်း (350 m+)'],
            'loc_sub': 'ဒူဘိုင်း Ras Al Khor Road ပေါ်ရှိ Sobha One အိမ်ရာအတွင်း လမ်းဆုံ နှစ်ခုကြားတွင် တည်ရှိပါသည်။',
            'faq': [
                ('မည်သည့် အခန်းအမျိုးအစားများ ရှိပါသလဲ။', 'သီးသန့် မျှော်စင်တွင် အိပ်ခန်း 1, 2, 3 နှင့် 4 ခန်း တိုက်ခန်းများ ရှိပါသည်။ အိပ်ခန်း 1 နှင့် 2 ခန်းများသည် အထပ် 10 – 33 တွင်၊ အိမ်ဖော်ခန်းပါ အိပ်ခန်း 3 နှင့် 4 ခန်းများသည် အထပ် 37 – 60 တွင် ရှိပါသည်။'),
                ('စျေးနှုန်းနှင့် ငွေပေးချေမှု အစီအစဉ်', 'Sobha Realty ၏ လက်ရှိ စျေးနှုန်းစာရင်းအတိုင်း ကျွန်ုပ်တို့၏ အကြံပေးမှ ပို့ပေးပါမည်။ ဖောင်ကို ဖြည့်ပါ။'),
            ],
        },
        'en': {
            'meta': 'Sobha Realty · Sobha One, Ras Al Khor Road, Dubai',
            'card': '1 – 4 bedroom apartments with Downtown and Dubai Creek views, beside an 18-hole pitch & putt golf course.',
            'title': 'The Element at Sobha One | Dubai | Espousal',
            'desc': 'The Element — 1 to 4 bedroom apartments by Sobha Realty at Sobha One, with views of Downtown, Dubai Creek and Ras Al Khor.',
            'tag': 'Views of Downtown and the creek.',
            'sub': 'A standalone tower in the Sobha One community, looking over the Ras Al Khor Wildlife Sanctuary, Dubai Creek and the Downtown Dubai skyline.',
            'plan_short': '1 – 4 bedroom apartments · 60 levels',
            'facts': [('1–4', 'Bedroom apartments'), ('60', 'Residential levels'), ('270°', 'Rooftop pool views'), ('18', 'Hole pitch & putt golf')],
            'homes': [
                ('1 Bedroom', [('Home', '1 BR + powder room'), ('Size', '~737 – 754 sq.ft.'), ('Floors', 'Levels 10 – 33')]),
                ('2 Bedroom', [('Home', '2 BR + powder room'), ('Size', '~1,184 – 1,516 sq.ft.'), ('Floors', 'Levels 10 – 33')]),
                ('3 Bedroom', [('Home', '3 BR + maid’s room'), ('Size', '~1,853 – 1,958 sq.ft.'), ('Floors', 'Levels 37 – 60')]),
                ('4 Bedroom', [('Home', '4 BR + maid’s room'), ('Size', '~2,442 sq.ft.'), ('Floors', 'Levels 37 – 60')]),
            ],
            'amen': ['Rooftop pool (270° views)', 'Padel court', 'Outdoor & indoor gyms', 'Pilates & yoga studio', 'Cinema room', 'Co-working lounge', 'Kids’ club', '18-hole pitch & putt golf', 'F&B esplanade on the lagoon (350 m+)'],
            'loc_sub': 'On Ras Al Khor Road in Dubai, inside the Sobha One community, between twin interchanges.',
            'faq': [
                ('What types of homes are there?', '1, 2, 3 and 4 bedroom apartments in a standalone tower. 1 and 2 bedroom homes are on levels 10 – 33; 3 and 4 bedroom homes, with a maid’s room, are on levels 37 – 60.'),
                ('What is the price and payment plan?', 'Our advisor will send them as per Sobha Realty’s current price list. Fill in the form to receive them.'),
            ],
        },
    },
    {
        'slug': 'sobha-city', 'name': 'Sobha City', 'html': 'Sobha <span class="gold">City</span>',
        'developer': 'Sobha Realty', 'img': 'city/', 'hero': 'waterfront-night.jpg', 'card': 'orchard-5br.jpg',
        'price': 'AED 1.69M', 'plan': (30, 70), 'brochure': 'city-river',
        'gallery': ['river-promenade.jpg', 'orchard-living.jpg', 'river-living.jpg', 'golf.jpg', 'lagoon.jpg', 'hero-marina.jpg'],
        'homes': [('orchard-5br.jpg', 'The Orchard', 'city-orchard'), ('terraces-4br.jpg', 'The Terraces', 'city-terraces'), ('river-towers.jpg', 'River Cove Residences', 'city-river')],
        'times': [('12', 'Yas Mall', 'Yas Mall'), ('15', 'Ferrari World', 'Ferrari World'), ('18', 'Zayed နိုင်ငံတကာ လေဆိပ်', 'Zayed Int’l Airport')],
        'my': {
            'meta': 'Sobha Realty · အဘူဒါဘီ',
            'card': 'အဘူဒါဘီရှိ Sobha ၏ ပထမဆုံး အိမ်ရာ မြို့သစ်။ Phase 2 EOI ယခု ဖွင့်လှစ်ပြီ — တိုက်ခန်းများ AED 1.69 သန်း (≈ ကျပ်သိန်း 9,667) မှ စတင်ပြီး 30/70 ငွေပေးချေမှု ရရှိနိုင်ပါသည်။',
            'mmk': '≈ ကျပ်သိန်း 9,667',
            'plan_note': 'Phase 2 တိုက်ခန်းများ — booking တွင် 20%၊ booking မှ 12 လ ကြာလျှင် 5%၊ 24 လ ကြာလျှင် 5%၊ ပြီးစီးချိန်တွင် 70%။ ဗီလာနှင့် villament များ — booking တွင် 10%၊ booking မှ 6, 12, 18 နှင့် 24 လ တွင် 5% စီ၊ ပြီးစီးချိန်တွင် 70%။ ' + MMK_NOTE_MY,
            'extra': {
                'eyebrow': 'အသစ် · Phase 2 · EOI ယခု ဖွင့်လှစ်ပြီ',
                'title': 'မြို့သစ် <span class="gold">ဖွင့်လှစ်လာပြီ</span>',
                'sub': 'Sobha City ၏ နောက်အဆင့် — ရေစပ် တိုက်ခန်းများ၊ villament များနှင့် ကျယ်ဝန်းသော ဗီလာများ။ ဦးစွာ ရွေးချယ်ခွင့် ရရှိရန် Expression of Interest (EOI) စာရင်းသွင်းပါ။',
                'cards': [
                    ('တိုက်ခန်းများ · အိပ်ခန်း 1 – 4', ['အိပ်ခန်း 1 · AED 1.69 သန်း', 'အိပ်ခန်း 2 · AED 2.82 သန်း', 'အိပ်ခန်း 3 · AED 4.12 သန်း', 'အိပ်ခန်း 4 · AED 10.50 သန်း', 'EOI · AED 55,000 မှ'], 'Phase 2 · Apartments'),
                    ('Villament များ · အိပ်ခန်း 3 – 4', ['အိပ်ခန်း 3 · AED 6.23 သန်း', 'အိပ်ခန်း 4 · AED 10.86 သန်း', 'EOI · AED 210,000 မှ'], 'Phase 2 · Villaments'),
                    ('ဗီလာများ · အိပ်ခန်း 3 – 6', ['အိပ်ခန်း 3 + Majlis · AED 5.09 သန်း', 'အိပ်ခန်း 4 · AED 9.70 သန်း', 'အိပ်ခန်း 5 · AED 11.97 သန်း', 'အိပ်ခန်း 6 · AED 14.36 သန်း', 'EOI · AED 125,000 မှ'], 'Phase 2 · Villas'),
                ],
                'btn': 'EOI စာရင်းသွင်းရန်',
                'note': 'Sobha Realty ကြေညာထားသော Phase 2 စတင် စျေးနှုန်းများနှင့် EOI ပမာဏများ ဖြစ်ပြီး ရရှိနိုင်မှုအပေါ် မူတည်ကာ ကြိုတင် အသိပေးခြင်း မရှိဘဲ ပြောင်းလဲနိုင်ပါသည်။ ငွေပေးချေမှုအားလုံးကို Sobha Realty ၏ တရားဝင် ဘဏ်အကောင့်သို့သာ ပေးချေရပြီး Espousal သို့ မပေးချေရပါ။',
            },
            'title': 'Sobha City | အဘူဒါဘီ | Espousal',
            'desc': 'Sobha City — အဘူဒါဘီရှိ Sobha Realty ၏ ပထမဆုံး အိမ်ရာ မြို့သစ်။ Estate ဗီလာ၊ ဥယျာဉ်ဗီလာနှင့် တိုက်ခန်းများ။',
            'tag': 'မြို့တော်ရှိ Sobha ၏ ပထမဆုံး လိပ်စာ',
            'sub': 'ရေစပ်ရှိ ရပ်ကွက် 3 ခု — The Orchard ရှိ Estate ဗီလာများ၊ The Terraces ရှိ ဥယျာဉ်ဗီလာများနှင့် River Cove Residences ရှိ တိုက်ခန်းများ။ 2 km ရေစပ် လမ်းလျှောက်လမ်း၊ Par-3 ဂေါက်ကွင်းနှင့် စိမ်းလန်းသော နေရာ 60% ပါဝင်ပါသည်။',
            'plan_short': 'Phase 2 · 30% ဆောက်လုပ်ဆဲ · 70% ပြီးစီးချိန်',
            'facts': [('60%', 'စိမ်းလန်းသော နေရာ'), ('2 km', 'ရေစပ် လမ်းလျှောက်လမ်း'), ('Par 3', 'ဂေါက်ကွင်း'), ('2029', 'ပြီးစီးမည့်နှစ်')],
            'homes': [
                ('Estate ဗီလာများ', [('အခန်းအမျိုးအစား', 'အိပ်ခန်း 4, 5 နှင့် 6'), ('အရွယ်အစား', '4,309 – 6,383 sq.ft.'), ('ပြီးစီးမည့်ရက်', 'ဒီဇင်ဘာ 2029')]),
                ('ဥယျာဉ်ဗီလာများ', [('အခန်းအမျိုးအစား', 'အိပ်ခန်း 3 နှင့် 4 + Majlis'), ('အရွယ်အစား', '2,578 – 4,524 sq.ft.'), ('ပြီးစီးမည့်ရက်', 'ဒီဇင်ဘာ 2029')]),
                ('တိုက်ခန်းများ', [('အခန်းအမျိုးအစား', 'အိပ်ခန်း 1, 2, 3 နှင့် 4'), ('အရွယ်အစား', '~565 – 3,429 sq.ft.'), ('ပြီးစီးမည့်ရက်', 'ဒီဇင်ဘာ 2029')]),
            ],
            'amen': ['2 km ရေစပ် လမ်းလျှောက်လမ်း', 'Par-3 ဂေါက်ကွင်း', '20 km ကျန်းမာရေး လမ်းလျှောက်လမ်း', 'ရေကန်', 'ရွက်လှေ စီးနိုင်သော နေရာ', 'အများသုံး ပန်းခြံ', 'မိသားစု ရေကူးကန်', 'Plaza နှင့် ဆိုင်များ'],
            'loc_sub': 'အဘူဒါဘီတွင် တည်ရှိပြီး Yas Island နှင့် လေဆိပ်သို့ အလွယ်တကူ သွားရောက်နိုင်ပါသည်။',
            'faq': [
                ('မည်သည့်အချိန် ပြီးစီးမည်နည်း။', 'ရပ်ကွက် 3 ခုလုံး၏ ခန့်မှန်း ပြီးစီးမည့်ရက်မှာ ဒီဇင်ဘာ 2029 ဖြစ်ပါသည်။'),
                ('စျေးနှုန်း မည်မျှ ဖြစ်ပါသလဲ။', 'Sobha Realty ၏ လက်ရှိ စျေးနှုန်းစာရင်းနှင့် ငွေပေးချေမှု အစီအစဉ်ကို ကျွန်ုပ်တို့၏ အကြံပေးမှ ပို့ပေးပါမည်။ ဖောင်ကို ဖြည့်ပါ။'),
            ],
        },
        'en': {
            'meta': 'Sobha Realty · Abu Dhabi',
            'card': 'Sobha’s first master community in Abu Dhabi. Phase 2 EOI now open — apartments from AED 1.69M (≈ MMK 967 million) with a 30/70 plan.',
            'mmk': '≈ MMK 967 million',
            'plan_note': 'Phase 2 apartments: 20% on booking, 5% at 12 months, 5% at 24 months from booking, 70% on completion. Villas & villaments: 10% on booking, 5% each at 6, 12, 18 and 24 months, 70% on completion. ' + MMK_NOTE_EN,
            'extra': {
                'eyebrow': 'New · Phase 2 · EOI Now Open',
                'title': 'The city <span class="gold">unfolds</span>',
                'sub': 'The next chapter of Sobha City: new waterfront apartments, villaments and expansive villa residences. Register your Expression of Interest (EOI) for first access.',
                'cards': [
                    ('Apartments · 1 – 4 Bedroom', ['1 BR · AED 1.69M', '2 BR · AED 2.82M', '3 BR · AED 4.12M', '4 BR · AED 10.50M', 'EOI from AED 55,000'], 'Phase 2 · Apartments'),
                    ('Villaments · 3 – 4 Bedroom', ['3 BR · AED 6.23M', '4 BR · AED 10.86M', 'EOI from AED 210,000'], 'Phase 2 · Villaments'),
                    ('Villas · 3 – 6 Bedroom', ['3 BR + Majlis · AED 5.09M', '4 BR · AED 9.70M', '5 BR · AED 11.97M', '6 BR · AED 14.36M', 'EOI from AED 125,000'], 'Phase 2 · Villas'),
                ],
                'btn': 'Register Your EOI',
                'note': 'Phase 2 starting prices and EOI amounts as announced by Sobha Realty; subject to availability and change without notice. All payments are made only to Sobha Realty’s official bank account — never to Espousal.',
            },
            'title': 'Sobha City | Abu Dhabi | Espousal',
            'desc': 'Sobha City — Sobha Realty’s first master community in Abu Dhabi, with estate villas, garden villas and apartments.',
            'tag': 'Sobha’s first address in the capital.',
            'sub': 'Three neighbourhoods by the water: estate villas at The Orchard, garden villas at The Terraces and apartments at River Cove Residences — with a 2 km waterfront promenade, a par-3 golf course and 60% open green space.',
            'plan_short': 'Phase 2 · 30% during construction · 70% on completion',
            'facts': [('60%', 'Open & green space'), ('2 km', 'Waterfront promenade'), ('Par 3', 'Golf course'), ('2029', 'Completion')],
            'homes': [
                ('Estate villas', [('Homes', '4, 5 & 6 Bedroom'), ('Sizes', '4,309 – 6,383 sq.ft.'), ('Completion', 'December 2029')]),
                ('Garden villas', [('Homes', '3 & 4 Bedroom + Majlis'), ('Sizes', '2,578 – 4,524 sq.ft.'), ('Completion', 'December 2029')]),
                ('Apartments', [('Homes', '1, 2, 3 & 4 Bedroom'), ('Sizes', '~565 – 3,429 sq.ft.'), ('Completion', 'December 2029')]),
            ],
            'amen': ['2 km waterfront promenade', 'Par-3 golf course', '20 km wellness loop', 'Lagoon', 'Sailing', 'Community parks', 'Family pools', 'Plaza & shops'],
            'loc_sub': 'In Abu Dhabi, with easy access to Yas Island and the airport.',
            'faq': [
                ('When is completion?', 'The anticipated completion date for all three neighbourhoods is December 2029.'),
                ('What is the price?', 'Our advisor will send Sobha Realty’s current price list and payment plan. Fill in the form to receive them.'),
            ],
        },
    },
]
PAGES = {p['slug']: p for p in PROJECTS}


def project_page(t, lang, p):
    L = p[lang]
    img = IMG + p['img']
    name = p['name']
    facts = ''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in L['facts'])
    homes = ''
    for (pic, label, bro), (title, rows) in zip(p['homes'], L['homes']):
        dl = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in rows)
        btn = (f'<button class="btn btn--line" data-enquire="brochure" data-item="{name} · {label}" data-brochure="{bro}">{t["brochure_btn"]}</button>' if bro
               else f'<button class="btn btn--line" data-enquire="general" data-item="{name} · {label}">{t["req_btn"]}</button>')
        homes += f'''<article class="card tower">
        <div class="card__img"><img src="{img}{pic}" alt="{esc(label)}" loading="lazy"></div>
        <div class="card__body"><p class="card__meta">{esc(label)}</p><h3>{title}</h3><dl>{dl}</dl>{btn}</div>
      </article>'''
    cols = 'grid--4' if len(p['homes']) == 4 else 'grid--3'
    if p['price']:
        price = f'<span>{t["from"]}</span><b>{p["price"]}</b><span>{L["mmk"]}</span><i></i><span>{L["plan_short"]}</span>'
    else:
        price = f'<b>{t["price_req"]}</b><i></i><span>{L["plan_short"]}</span>'
    plan = ''
    if p['plan']:
        plan = f'''
<section class="section section--alt" id="plan">
  <div class="wrap">
    <div class="head"><p class="eyebrow">{t['plan_eyebrow']}</p><h2 class="title">{t['plan_title']}</h2></div>
    <div class="plan"><div><b>{p['plan'][0]}%</b><span>{t['plan_a']}</span></div><div><b>{p['plan'][1]}%</b><span>{t['plan_b']}</span></div></div>
    <p class="note">{L['plan_note']}</p>
    <div class="hero__actions"><button class="btn btn--gold" data-enquire="price-list" data-item="{name}">{t['cta_price']}</button></div>
  </div>
</section>'''
    extra = ''
    if L.get('extra'):
        X = L['extra']
        ex_cards = ''.join(f'<div class="feature"><h3>{title}</h3><p>{"<br>".join(lines)}</p><button class="btn btn--gold" data-enquire="price-list" data-item="{name} · {item}">{X["btn"]}</button></div>' for title, lines, item in X['cards'])
        extra = f'''
<section class="section" id="phase-2">
  <div class="wrap">
    <div class="head"><p class="eyebrow">{X['eyebrow']}</p><h2 class="title">{X['title']}</h2><p class="sub">{X['sub']}</p></div>
    <div class="grid grid--3 extra-cards">{ex_cards}</div>
    <p class="note">{X['note']}</p>
  </div>
</section>'''
    ben = ''.join(f'<div class="feature"><h3>{x}</h3><p>{y}</p></div>' for x, y in t['ben'][2:])
    amen = ''.join(f'<span>{a}</span>' for a in L['amen'])
    times = ''.join(f'<li><span>{(my if lang == "my" else en)}</span><b>{m} {t["min"]}</b></li>' for m, my, en in p['times'])
    times_html = f'<ul class="times">{times}</ul><p class="note">{t["times_note"]}</p>' if times else ''
    gal = ''.join(f'<img src="{img}{g}" alt="{esc(name)}" loading="lazy">' for g in p['gallery'])
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in L['faq'] + [t['faq'][0], t['faq'][2]])
    alt_section = 'section' if p['plan'] else 'section section--alt'
    return head(t, lang, p['slug'], L['title'], L['desc'], img + p['hero']) + nav(t, lang, p['slug']) + f'''
<section class="hero" id="top">
  <div class="hero__bg"><img src="{img}{p['hero']}" alt=""></div>
  <div class="wrap hero__in">
    <p class="eyebrow">{L['meta']}</p>
    <h1>{p['html']}</h1>
    <p class="hero__tag">{L['tag']}</p>
    <p class="sub">{L['sub']}</p>
    <div class="hero__price">{price}</div>
    <div class="hero__actions">
      <button class="btn btn--gold" data-enquire="price-list" data-item="{name}">{t['cta_price']}</button>
      <button class="btn btn--line" data-enquire="brochure" data-item="{name}" data-brochure="{p['brochure']}">{t['cta_brochure']}</button>
    </div>
  </div>
</section>

<div class="wrap"><div class="facts">{facts}</div></div>

<section class="section" id="homes">
  <div class="wrap">
    <div class="head"><p class="eyebrow">{t['homes_eyebrow']}</p><h2 class="title">{t['homes_title']}</h2></div>
    <div class="grid {cols}">{homes}</div>
  </div>
</section>
{extra}
{plan}
<section class="section" id="amenities">
  <div class="wrap">
    <div class="head"><p class="eyebrow">{t['amen_eyebrow']}</p></div>
    <div class="chips">{amen}</div>
  </div>
</section>

<section class="{alt_section}" id="location">
  <div class="wrap">
    <div class="head"><p class="eyebrow">{t['loc_eyebrow']}</p><h2 class="title">{t['loc_title']}</h2><p class="sub">{L['loc_sub']}</p></div>
    {times_html}
  </div>
</section>

<section class="section" id="gallery">
  <div class="wrap">
    <div class="head"><p class="eyebrow">{t['gal_eyebrow']}</p></div>
    <div class="gal">{gal}</div>
  </div>
</section>

<section class="section section--alt" id="benefits">
  <div class="wrap">
    <div class="head"><p class="eyebrow">{t['ben2_eyebrow']}</p></div>
    <div class="grid grid--2">{ben}</div>
    <p class="note">{t['gv_note']}</p>
  </div>
</section>

<section class="section" id="faq">
  <div class="wrap">
    <div class="head"><p class="eyebrow">{t['faq_eyebrow']}</p></div>
    <div class="faq">{faq}</div>
  </div>
</section>
''' + contact(t, name) + tail(t, name)


def news_page(t, lang):
    return head(t, lang, 'news', t['news_title'], t['news_desc']) + nav(t, lang, 'news') + f'''
<section class="section news-head" id="top">
  <div class="wrap">
    <div class="head"><p class="eyebrow">{t['news_eyebrow']}</p><h1 class="title">{t['news_h1']}</h1><p class="sub">{t['news_sub']}</p></div>
    <div class="news" id="newsList"><p class="note">…</p></div>
  </div>
</section>
<script src="https://espousalsobha.com/news/news-data.js"></script>
<script src="/assets/news.js?v={VER}" defer></script>
''' + contact(t, 'Not sure / Other') + tail(t, 'News')


def write(path, html):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8') as f:
        f.write(html)
    print('wrote', path, len(html))


if __name__ == '__main__':
    write('index.html', home(T['my'], 'my'))
    write('sobha-central.html', sobha_central(T['my'], 'my'))
    write('en/index.html', home(T['en'], 'en'))
    write('en/sobha-central.html', sobha_central(T['en'], 'en'))
    write('news.html', news_page(T['my'], 'my'))
    write('en/news.html', news_page(T['en'], 'en'))
    for p in PROJECTS:
        write(p['slug'] + '.html', project_page(T['my'], 'my', p))
        write('en/' + p['slug'] + '.html', project_page(T['en'], 'en', p))

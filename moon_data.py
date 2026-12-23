"""189-language 'You are breathtaking / beautiful' dataset (23,733 phrases) for Main Agar Kahoon 3D Moon."""

from __future__ import annotations

import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# (name, phrase, script, rtl, weight)
INDIA_LANGUAGES: list[tuple[str, str, str, bool, int]] = [
    ("Hindi", "तुम बेहद खूबसूरत हो", "Deva", False, 700),
    ("Marathi", "तू खूप सुंदर आहेस", "Deva", False, 540),
    ("Punjabi", "ਤੂੰ ਬਹੁਤ ਸੋਹਣੀ ਏਂ", "Guru", False, 440),
    ("Urdu", "تم بے حد خوبصورت ہو", "Arab", True, 440),
    ("Bengali", "তুমি ভীষণ সুন্দর", "Beng", False, 380),
    ("Gujarati", "તમે ખૂબ જ સુંદર છો", "Gujr", False, 360),
    ("Telugu", "నువ్వు చాలా అందంగా ఉన్నావు", "Telu", False, 350),
    ("Kannada", "ನೀನು ತುಂಬಾ ಸುಂದರವಾಗಿದ್ದೀಯ", "Knda", False, 340),
    ("Tamil", "நீ மிகவும் அழகாக இருக்கிறாய்", "Taml", False, 340),
    ("Malayalam", "നീ വളരെ സുന്ദരിയാണ്", "Mlym", False, 290),
    ("Odia", "ତୁମେ ବହୁତ ସୁନ୍ଦର", "Orya", False, 220),
    ("Assamese", "তুমি বৰ ধুনীয়া", "Beng", False, 190),
    ("Konkani", "तूं खूब सोबीत आसा", "Deva", False, 170),
    ("Nepali", "तिमी धेरै सुन्दर छौ", "Deva", False, 190),
    ("Maithili", "अहाँ बहुत सुन्दर छी", "Deva", False, 150),
    ("Bhojpuri", "तू बहुत सुंदर बाड़ू", "Deva", False, 180),
    ("Rajasthani", "थे घणा फूटरा हो", "Deva", False, 160),
    ("Haryanvi", "तू घणी सुथरी सै", "Deva", False, 150),
    ("Sanskrit", "त्वम् अतीव सुन्दरी असि", "Deva", False, 190),
    ("Kashmiri", "ژٕ چھکھ واریاہ خوبصورت", "Arab", True, 140),
    ("Sindhi", "تون تمام سهڻي آهين", "Arab", True, 140),
    ("Dogri", "तुस बड़े शैल ओ", "Deva", False, 120),
    ("Garhwali", "तू बड़ी बांदी छै", "Deva", False, 110),
    ("Kumaoni", "तू भली छै", "Deva", False, 110),
    ("Tulu", "ಈ ಮಸ್ತ್ ಪೊರ್ಲು ಉಲ್ಲ", "Knda", False, 110),
]

GLOBAL_LANGUAGES: list[tuple[str, str, str, bool, int]] = [
    ("English", "You are breathtaking", "Latn", False, 820),
    ("French", "Tu es magnifique", "Latn", False, 600),
    ("Spanish", "Eres hermosa", "Latn", False, 580),
    ("Italian", "Sei bellissima", "Latn", False, 520),
    ("Arabic", "أنتِ رائعة الجمال", "Arab", True, 500),
    ("Japanese", "君は美しい", "Jpan", False, 480),
    ("Korean", "넌 정말 아름다워", "Kore", False, 460),
    ("Mandarin Chinese", "你真美", "Hani", False, 460),
    ("Portuguese", "Você é linda", "Latn", False, 440),
    ("Russian", "Ты прекрасна", "Cyrl", False, 430),
    ("German", "Du bist wunderschön", "Latn", False, 410),
    ("Turkish", "Çok güzelsin", "Latn", False, 390),
    ("Persian", "تو خیلی زیبایی", "Arab", True, 380),
    ("Indonesian", "Kamu sangat cantik", "Latn", False, 340),
    ("Vietnamese", "Em thật xinh đẹp", "Latn", False, 320),
    ("Thai", "คุณสวยมาก", "Thai", False, 310),
    ("Polish", "Jesteś piękna", "Latn", False, 290),
    ("Dutch", "Je bent prachtig", "Latn", False, 280),
    ("Ukrainian", "Ти неймовірна", "Cyrl", False, 270),
    ("Greek", "Είσαι πανέμορφη", "Grek", False, 260),
    ("Swedish", "Du är vacker", "Latn", False, 250),
    ("Norwegian", "Du er nydelig", "Latn", False, 230),
    ("Danish", "Du er smuk", "Latn", False, 230),
    ("Finnish", "Olet kaunis", "Latn", False, 230),
    ("Czech", "Jsi nádherná", "Latn", False, 220),
    ("Hungarian", "Gyönyörű vagy", "Latn", False, 220),
    ("Romanian", "Ești superbă", "Latn", False, 220),
    ("Hebrew", "את מדהימה", "Hebr", True, 210),
    ("Swahili", "Wewe ni mrembo", "Latn", False, 210),
    ("Filipino", "Napakaganda mo", "Latn", False, 210),
    ("Malay", "Awak sangat cantik", "Latn", False, 200),
    ("Cantonese", "你好靚", "Hani", False, 190),
    ("Bulgarian", "Ти си прекрасна", "Cyrl", False, 170),
    ("Serbian", "Прелепа си", "Cyrl", False, 170),
    ("Croatian", "Predivna si", "Latn", False, 170),
    ("Slovak", "Si nádherná", "Latn", False, 160),
    ("Slovenian", "Čudovita si", "Latn", False, 150),
    ("Lithuanian", "Tu esi nuostabi", "Latn", False, 150),
    ("Latvian", "Tu esi skaista", "Latn", False, 150),
    ("Estonian", "Sa oled imeline", "Latn", False, 150),
    ("Icelandic", "Þú ert falleg", "Latn", False, 140),
    ("Irish", "Tá tú álainn", "Latn", False, 140),
    ("Welsh", "Rwyt ti'n hardd", "Latn", False, 130),
    ("Scottish Gaelic", "Tha thu brèagha", "Latn", False, 130),
    ("Catalan", "Ets preciosa", "Latn", False, 160),
    ("Basque", "Ederra zara", "Latn", False, 140),
    ("Galician", "Es fermosa", "Latn", False, 140),
    ("Afrikaans", "Jy is pragtig", "Latn", False, 150),
    ("Zulu", "Umuhle kakhulu", "Latn", False, 150),
    ("Xhosa", "Umhle kakhulu", "Latn", False, 140),
    ("Yoruba", "O lẹwa pupọ", "Latn", False, 140),
    ("Igbo", "Ị mara mma", "Latn", False, 130),
    ("Hausa", "Kina da kyau", "Latn", False, 140),
    ("Somali", "Waad qurux badan tahay", "Latn", False, 140),
    ("Amharic", "በጣም ቆንጆ ነሽ", "Ethi", False, 150),
    ("Tigrinya", "ብጣዕሚ ጽብቕቲ ኢኺ", "Ethi", False, 120),
    ("Georgian", "ულამაზესი ხარ", "Geor", False, 150),
    ("Armenian", "Դու շատ գեղեցիկ ես", "Armn", False, 150),
    ("Azerbaijani", "Çox gözəlsən", "Latn", False, 150),
    ("Kazakh", "Сен өте сұлусың", "Cyrl", False, 150),
    ("Uzbek", "Sen juda go'zalsan", "Latn", False, 150),
    ("Kyrgyz", "Сен абдан сулуусуң", "Cyrl", False, 130),
    ("Tajik", "Ту бисёр зебоӣ", "Cyrl", False, 130),
    ("Turkmen", "Sen örän owadan", "Latn", False, 120),
    ("Mongolian", "Чи үнэхээр үзэсгэлэнтэй", "Cyrl", False, 140),
    ("Tibetan", "ཁྱེད་རང་མཛེས་པོ་འདུག", "Tibt", False, 120),
    ("Burmese", "မင်းအရမ်းလှတယ်", "Mymr", False, 140),
    ("Lao", "ເຈົ້າງາມຫຼາຍ", "Laoo", False, 130),
    ("Sinhala", "ඔයා හරිම ලස්සනයි", "Sinh", False, 150),
    ("Pashto", "ته ډیره ښکلې یې", "Arab", True, 140),
    ("Kurdish", "Tu pir xweşik î", "Latn", False, 130),
    ("Bosnian", "Prelijepa si", "Latn", False, 130),
    ("Albanian", "Je shumë e bukur", "Latn", False, 140),
    ("Macedonian", "Прекрасна си", "Cyrl", False, 130),
    ("Belarusian", "Ты цудоўная", "Cyrl", False, 130),
    ("Maltese", "Int sabiħa ħafna", "Latn", False, 110),
    ("Luxembourgish", "Du bass wonnerschéin", "Latn", False, 110),
    ("Esperanto", "Vi estas bela", "Latn", False, 110),
    ("Latin", "Pulcherrima es", "Latn", False, 130),
    ("Hawaiian", "U'i loa 'oe", "Latn", False, 120),
    ("Maori", "He ātaahua koe", "Latn", False, 120),
    ("Samoan", "E te aulelei tele", "Latn", False, 110),
    ("Tongan", "Oku ke faka'ofo'ofa", "Latn", False, 100),
    ("Fijian", "O sa rui totoka", "Latn", False, 100),
    ("Tahitian", "E mea nehenehe oe", "Latn", False, 95),
    ("Cebuano", "Gwapa kaayo ka", "Latn", False, 110),
    ("Ilocano", "Napintas ka unay", "Latn", False, 100),
    ("Javanese", "Sampeyan ayu banget", "Latn", False, 130),
    ("Sundanese", "Anjeun geulis pisan", "Latn", False, 120),
    ("Balinese", "Ragane jegeg sajan", "Latn", False, 105),
    ("Malagasy", "Tsara tarehy ianao", "Latn", False, 110),
    ("Shona", "Wakanaka kwazvo", "Latn", False, 105),
    ("Chichewa", "Ndinu okongola", "Latn", False, 100),
    ("Kinyarwanda", "Uri mwiza cyane", "Latn", False, 110),
    ("Kirundi", "Uri mwiza cane", "Latn", False, 95),
    ("Luganda", "Oli mulungi nnyo", "Latn", False, 105),
    ("Oromo", "Baay'ee bareedda", "Latn", False, 105),
    ("Tswana", "O montle thata", "Latn", False, 95),
    ("Sesotho", "O motle haholo", "Latn", False, 95),
    ("Tsonga", "U sasekile swinene", "Latn", False, 90),
    ("Venda", "Vho naka nga maanda", "Latn", False, 85),
    ("Wolof", "Danga rafet lool", "Latn", False, 100),
    ("Bambara", "I ka cɛ ka ɲi", "Latn", False, 95),
    ("Fula", "Aɗa wooɗi sanne", "Latn", False, 90),
    ("Ewe", "Ènya kpɔ ŋutɔ", "Latn", False, 90),
    ("Twi", "Wo ho yɛ fɛ", "Latn", False, 100),
    ("Lingala", "Ozali kitoko mingi", "Latn", False, 100),
    ("Kikuyu", "Wi mwega muno", "Latn", False, 90),
    ("Luo", "Iber ahinya", "Latn", False, 90),
    ("Quechua", "Ancha sumaqmi kanki", "Latn", False, 105),
    ("Guarani", "Nde porãiterei", "Latn", False, 100),
    ("Aymara", "Suma k'achitawa", "Latn", False, 90),
    ("Nahuatl", "Tlahuel ticualli", "Latn", False, 95),
    ("Maya", "Jach ki'ichpam ech", "Latn", False, 90),
    ("Navajo", "Nizhóní yee'", "Latn", False, 85),
    ("Haitian Creole", "Ou bèl anpil", "Latn", False, 105),
    ("Papiamento", "Bo ta masha bunita", "Latn", False, 95),
    ("Jamaican Patois", "Yuh look real nice", "Latn", False, 100),
    ("Corsican", "Sè bellissima", "Latn", False, 90),
    ("Sardinian", "Ses bella meda", "Latn", False, 90),
    ("Sicilian", "Si troppu bedda", "Latn", False, 95),
    ("Venetian", "Te si bełisima", "Latn", False, 90),
    ("Neapolitan", "Si' troppo bella", "Latn", False, 95),
    ("Occitan", "Sès plan polida", "Latn", False, 90),
    ("Breton", "Kaer-tre out", "Latn", False, 90),
    ("Frisian", "Do bist prachtich", "Latn", False, 90),
    ("Faroese", "Tú ert vøkur", "Latn", False, 85),
    ("Sami", "Don leat čáppa", "Latn", False, 85),
    ("Scots", "Ye're bonnie", "Latn", False, 90),
    ("Cornish", "Teg os ta", "Latn", False, 80),
    ("Manx", "T'ou aalin", "Latn", False, 80),
    ("Asturian", "Yes perguapa", "Latn", False, 85),
    ("Aragonese", "Yes bien polida", "Latn", False, 85),
    ("Romansh", "Ti es fitg bella", "Latn", False, 85),
    ("Friulian", "Tu sês une vore biele", "Latn", False, 85),
    ("Ligurian", "Ti t'ê pròpio bèlla", "Latn", False, 80),
    ("Piedmontese", "It ses bin bela", "Latn", False, 80),
    ("Lombard", "Te seet propi bèla", "Latn", False, 85),
    ("Silesian", "Jeżeś piykno", "Latn", False, 80),
    ("Kashubian", "Të jes snôżô", "Latn", False, 80),
    ("Tatar", "Син бик матур", "Cyrl", False, 100),
    ("Bashkir", "Һин бик матур", "Cyrl", False, 90),
    ("Chuvash", "Эсӗ питӗ хитре", "Cyrl", False, 85),
    ("Chechen", "Хьо чIогIа хаза ю", "Cyrl", False, 90),
    ("Yakut", "Эн олус кэрэҕин", "Cyrl", False, 85),
    ("Buryat", "Ши ехэ гоёш", "Cyrl", False, 80),
    ("Udmurt", "Тон туж чебер", "Cyrl", False, 80),
    ("Komi", "Тэ зэв мича", "Cyrl", False, 80),
    ("Mari", "Тый пеш мотор улат", "Cyrl", False, 80),
    ("Ossetian", "Ды тынг рæсугъд дæ", "Cyrl", False, 80),
    ("Abkhaz", "Уара даара уҧшӡоуп", "Cyrl", False, 75),
    ("Avar", "Мун цIакъ берцинай йиго", "Cyrl", False, 75),
    ("Uyghur", "سەن بەك چىرايلىق", "Arab", True, 100),
    ("Dari", "تو بسیار مقبول هستی", "Arab", True, 100),
    ("Balochi", "تو باز زیبا اِت", "Arab", True, 90),
    ("Saraiki", "توں بہوں سوہݨی ہیں", "Arab", True, 95),
    ("Sorani Kurdish", "تۆ زۆر جوانیت", "Arab", True, 95),
    ("Yiddish", "דו ביסט זייער שיין", "Hebr", True, 90),
    ("Mizo", "I hmeltha lutuk", "Latn", False, 95),
    ("Khasi", "Pha bha briew shibun", "Latn", False, 90),
    ("Garo", "Na'a nambegipa", "Latn", False, 85),
    ("Bodo", "नों जोबोद समायना", "Deva", False, 90),
    ("Santali", "आम दो अडी मोंज गेया", "Deva", False, 85),
    ("Dzongkha", "ཁྱོད་གནམ་མེད་ས་མེད་མཛེས་པས", "Tibt", False, 85),
]

TARGET_TOTAL = 23_733


def get_languages() -> list[dict]:
    all_raw = [(n, p, s, rtl, w, True) for (n, p, s, rtl, w) in INDIA_LANGUAGES] + [
        (n, p, s, rtl, w, False) for (n, p, s, rtl, w) in GLOBAL_LANGUAGES
    ]
    assert len(all_raw) == 189, f"Expected 189 languages, got {len(all_raw)}"

    total_w = sum(x[4] for x in all_raw)
    counts = [max(5, int(round(x[4] * TARGET_TOTAL / total_w))) for x in all_raw]
    counts[0] += TARGET_TOTAL - sum(counts)

    entries: list[dict] = []
    for idx, ((name, text, script, rtl, _w, is_india), n) in enumerate(zip(all_raw, counts), start=1):
        entries.append(
            {
                "id": idx,
                "lang": name,
                "n": n,
                "txt": text,
                "script": script,
                "rtl": rtl,
                "india": is_india,
            }
        )
    return entries


def export_json() -> Path:
    entries = get_languages()
    out = BASE_DIR / "admiration.json"
    compact = [{"lang": e["lang"], "n": e["n"], "txt": e["txt"]} for e in entries]
    out.write_text(json.dumps(compact, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Wrote {out} ({len(entries)} languages, {sum(e['n'] for e in entries):,} phrases)")
    return out


if __name__ == "__main__":
    export_json()

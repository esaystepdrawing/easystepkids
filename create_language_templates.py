#!/usr/bin/env python3
"""
Language Template Generator
Creates template JSON files for all 15 languages
"""

import json
import os

LANGUAGES = {
    'en': {'name': 'English', 'title': 'Learn, trace and explore'},
    'hi': {'name': 'हिन्दी (Hindi)', 'title': 'सीखें, ट्रेस करें और खोजें'},
    'te': {'name': 'తెలుగు (Telugu)', 'title': 'నేర్చుకోండి, ట్రేస్ చేయండి మరియు అన్వేషించండి'},
    'ta': {'name': 'தமிழ் (Tamil)', 'title': 'கற்றுக்கொள்ளுங்கள், ட்ரேஸ் செய்யுங்கள் மற்றும் ஆராயுங்கள்'},
    'gu': {'name': 'ગુજરાતી (Gujarati)', 'title': 'શીખો, ટ્રેસ કરો અને અન્વેષણ કરો'},
    'mr': {'name': 'मराठी (Marathi)', 'title': 'शिका, ट्रेस करा आणि शोधा'},
    'ur': {'name': 'اردو (Urdu)', 'title': 'سیکھیں، ٹریس کریں اور تلاش کریں'},
    'ml': {'name': 'മലയാളം (Malayalam)', 'title': 'പഠിക്കുക, ട്രേസ് ചെയ്യുക, കണ്ടെത്തുക'},
    'kn': {'name': 'ಕನ್ನಡ (Kannada)', 'title': 'ಕಲಿತುಕೋ, ಟ್ರೇಸ್ ಮಾಡಿ ಮತ್ತು ಸನ್ನಿವೇಶ ಮಾಡಿ'},
    'es': {'name': 'Español (Spanish)', 'title': 'Aprende, traza y explora'},
    'de': {'name': 'Deutsch (German)', 'title': 'Lernen, nachzeichnen und erkunden'},
    'fr': {'name': 'Français (French)', 'title': 'Apprenez, tracez et explorez'},
    'pt': {'name': 'Português (Portuguese)', 'title': 'Aprenda, trace e explore'},
    'ja': {'name': '日本語 (Japanese)', 'title': '学ぶ、トレース、探索'},
    'zh': {'name': '中文 (Chinese)', 'title': '学习、追踪和探索'},
}

CATEGORY_TRANSLATIONS = {
    'en': {
        'alphabet': {'title': 'Alphabets', 'description': 'Upper & lower case'},
        'numbers': {'title': 'Numbers', 'description': '0 to 20'},
        'words': {'title': 'Words', 'description': 'Simple words'},
        'colors': {'title': 'Colors', 'description': 'Learn colors'},
        'shapes': {'title': 'Shapes', 'description': 'Geometric shapes'},
        'days': {'title': 'Days', 'description': 'Days of the week'},
        'months': {'title': 'Months', 'description': '12 months'},
        'freeDraw': {'title': 'Free Draw', 'description': 'Open canvas'},
    },
    'hi': {
        'alphabet': {'title': 'वर्णमाला', 'description': 'बड़े और छोटे अक्षर'},
        'numbers': {'title': 'संख्याएं', 'description': '0 से 20 तक'},
        'words': {'title': 'शब्द', 'description': 'सरल शब्द'},
        'colors': {'title': 'रंग', 'description': 'रंग सीखें'},
        'shapes': {'title': 'आकार', 'description': 'ज्यामितीय आकार'},
        'days': {'title': 'दिन', 'description': 'सप्ताह के दिन'},
        'months': {'title': 'महीने', 'description': '12 महीने'},
        'freeDraw': {'title': 'मुक्त ड्राइंग', 'description': 'खुला कैनवास'},
    },
    'te': {
        'alphabet': {'title': 'వర్ణమాల', 'description': 'పెద్ద మరియు చిన్న అక్షరాలు'},
        'numbers': {'title': 'సంఖ్యలు', 'description': '0 నుండి 20 వరకు'},
        'words': {'title': 'పదాలు', 'description': 'సాధారణ పదాలు'},
        'colors': {'title': 'రంగులు', 'description': 'రంగులు నేర్చుకోండి'},
        'shapes': {'title': 'ఆకారాలు', 'description': 'రేఖాగణిత ఆకారాలు'},
        'days': {'title': 'రోజులు', 'description': 'వారం రోజులు'},
        'months': {'title': 'నెలలు', 'description': '12 నెలలు'},
        'freeDraw': {'title': 'ఫ్రీ డ్రా', 'description': 'ఓపెన్ క్యాన్వాస్'},
    },
    'ta': {
        'alphabet': {'title': 'எழுத்துக்கள்', 'description': 'பெரிய மற்றும் சிறிய எழுத்துக்கள்'},
        'numbers': {'title': 'எண்கள்', 'description': '0 முதல் 20 வரை'},
        'words': {'title': 'சொற்கள்', 'description': 'எளிய சொற்கள்'},
        'colors': {'title': 'வண்ணங்கள்', 'description': 'வண்ணங்களை கற்றுக்கொள்ளுங்கள்'},
        'shapes': {'title': 'வடிவங்கள்', 'description': 'வடிவியல் வடிவங்கள்'},
        'days': {'title': 'நாட்கள்', 'description': 'வாரத்தின் நாட்கள்'},
        'months': {'title': 'மாதங்கள்', 'description': '12 மாதங்கள்'},
        'freeDraw': {'title': 'இலவச வரை', 'description': 'திறந்த கேनভாஸ்'},
    },
    'es': {
        'alphabet': {'title': 'Alfabetos', 'description': 'Mayúsculas y minúsculas'},
        'numbers': {'title': 'Números', 'description': '0 a 20'},
        'words': {'title': 'Palabras', 'description': 'Palabras simples'},
        'colors': {'title': 'Colores', 'description': 'Aprende colores'},
        'shapes': {'title': 'Formas', 'description': 'Formas geométricas'},
        'days': {'title': 'Días', 'description': 'Días de la semana'},
        'months': {'title': 'Meses', 'description': '12 meses'},
        'freeDraw': {'title': 'Dibujo Libre', 'description': 'Lienzo abierto'},
    },
    'de': {
        'alphabet': {'title': 'Alphabete', 'description': 'Groß- und Kleinbuchstaben'},
        'numbers': {'title': 'Zahlen', 'description': '0 bis 20'},
        'words': {'title': 'Wörter', 'description': 'Einfache Wörter'},
        'colors': {'title': 'Farben', 'description': 'Farben erlernen'},
        'shapes': {'title': 'Formen', 'description': 'Geometrische Formen'},
        'days': {'title': 'Tage', 'description': 'Wochentage'},
        'months': {'title': 'Monate', 'description': '12 Monate'},
        'freeDraw': {'title': 'Freier Zeichnungen', 'description': 'Offene Leinwand'},
    },
    'fr': {
        'alphabet': {'title': 'Alphabets', 'description': 'Majuscules et minuscules'},
        'numbers': {'title': 'Nombres', 'description': '0 à 20'},
        'words': {'title': 'Mots', 'description': 'Mots simples'},
        'colors': {'title': 'Couleurs', 'description': 'Apprenez les couleurs'},
        'shapes': {'title': 'Formes', 'description': 'Formes géométriques'},
        'days': {'title': 'Jours', 'description': 'Jours de la semaine'},
        'months': {'title': 'Mois', 'description': '12 mois'},
        'freeDraw': {'title': 'Dessin Libre', 'description': 'Toile ouverte'},
    },
    'pt': {
        'alphabet': {'title': 'Alfabetos', 'description': 'Maiúsculas e minúsculas'},
        'numbers': {'title': 'Números', 'description': '0 a 20'},
        'words': {'title': 'Palavras', 'description': 'Palavras simples'},
        'colors': {'title': 'Cores', 'description': 'Aprenda cores'},
        'shapes': {'title': 'Formas', 'description': 'Formas geométricas'},
        'days': {'title': 'Dias', 'description': 'Dias da semana'},
        'months': {'title': 'Meses', 'description': '12 meses'},
        'freeDraw': {'title': 'Desenho Livre', 'description': 'Tela aberta'},
    },
    'ja': {
        'alphabet': {'title': 'アルファベット', 'description': '大文字と小文字'},
        'numbers': {'title': '数字', 'description': '0から20まで'},
        'words': {'title': '言葉', 'description': '簡単な言葉'},
        'colors': {'title': '色', 'description': '色を学ぶ'},
        'shapes': {'title': '図形', 'description': '幾何学的図形'},
        'days': {'title': '日', 'description': '曜日'},
        'months': {'title': '月', 'description': '12ヶ月'},
        'freeDraw': {'title': '自由に描画', 'description': 'オープンキャンバス'},
    },
    'zh': {
        'alphabet': {'title': '字母', 'description': '大小字母'},
        'numbers': {'title': '数字', 'description': '0到20'},
        'words': {'title': '单词', 'description': '简单单词'},
        'colors': {'title': '颜色', 'description': '学习颜色'},
        'shapes': {'title': '形状', 'description': '几何形状'},
        'days': {'title': '日期', 'description': '一周的日期'},
        'months': {'title': '月份', 'description': '12个月'},
        'freeDraw': {'title': '自由绘画', 'description': '开放画布'},
    },
}

def create_language_template(lang_code: str) -> dict:
    """Create language template JSON"""
    lang_info = LANGUAGES[lang_code]
    categories_trans = CATEGORY_TRANSLATIONS.get(lang_code, CATEGORY_TRANSLATIONS['en'])
    
    return {
        'categoriesTitle': lang_info['title'],
        'categories': {cat_id: cat_data for cat_id, cat_data in categories_trans.items()}
    }

def generate_all_templates():
    """Generate all language templates"""
    os.makedirs('data/languages', exist_ok=True)
    
    print("📝 Generating language templates...\n")
    
    for lang_code, lang_info in LANGUAGES.items():
        template = create_language_template(lang_code)
        filepath = f"data/languages/{lang_code}.json"
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(template, f, ensure_ascii=False, indent=2)
        
        print(f"✅ Created: {filepath} ({lang_info['name']})")
    
    print("\n✨ All language templates created!")
    print("\n📍 Files created in data/languages/")
    print("   Ready to run: python3 build.py")

if __name__ == '__main__':
    generate_all_templates()

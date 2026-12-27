#!/usr/bin/env python3
"""
EasyStepKids SEO Website Builder
Generates multilingual SEO-optimized HTML pages from JSON data
"""

import json
import os
import shutil
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Any

# Configuration
CONFIG = {
    'base_url': 'https://easystepkids.com',
    'domain': 'easystepkids.com',
    'google_analytics_id': 'G-X678D6LGYP',
    'project_root': os.path.dirname(os.path.abspath(__file__)),
}

# Language mapping
LANGUAGE_MAP = {
    'en': {'code': 'en', 'name': 'English', 'native_name': 'English', 'dir': '.', 'rtl': False},
    'hi': {'code': 'hi', 'name': 'Hindi', 'native_name': 'हिन्दी', 'dir': 'hi', 'rtl': False},
    'te': {'code': 'te', 'name': 'Telugu', 'native_name': 'తెలుగు', 'dir': 'te', 'rtl': False},
    'ta': {'code': 'ta', 'name': 'Tamil', 'native_name': 'தமிழ்', 'dir': 'ta', 'rtl': False},
    'gu': {'code': 'gu', 'name': 'Gujarati', 'native_name': 'ગુજરાતી', 'dir': 'gu', 'rtl': False},
    'mr': {'code': 'mr', 'name': 'Marathi', 'native_name': 'मराठी', 'dir': 'mr', 'rtl': False},
    'ur': {'code': 'ur', 'name': 'Urdu', 'native_name': 'اردو', 'dir': 'ur', 'rtl': True},
    'ml': {'code': 'ml', 'name': 'Malayalam', 'native_name': 'മലയാളം', 'dir': 'ml', 'rtl': False},
    'kn': {'code': 'kn', 'name': 'Kannada', 'native_name': 'ಕನ್ನಡ', 'dir': 'kn', 'rtl': False},
    'es': {'code': 'es', 'name': 'Spanish', 'native_name': 'Español', 'dir': 'es', 'rtl': False},
    'de': {'code': 'de', 'name': 'German', 'native_name': 'Deutsch', 'dir': 'de', 'rtl': False},
    'fr': {'code': 'fr', 'name': 'French', 'native_name': 'Français', 'dir': 'fr', 'rtl': False},
    'pt': {'code': 'pt', 'name': 'Portuguese', 'native_name': 'Português', 'dir': 'pt', 'rtl': False},
    'ja': {'code': 'ja', 'name': 'Japanese', 'native_name': '日本語', 'dir': 'ja', 'rtl': False},
    'zh': {'code': 'zh', 'name': 'Chinese', 'native_name': '中文', 'dir': 'zh', 'rtl': False},
}

FOCUS_COPY = {
  'en': {
    'kicker': 'Learning made playful', 'title': 'Simple learning. Clear focus.',
    'items': [
      ('No More Paper or PDF Needed', 'Everything children need for practice and play is right inside the app.'),
      ('No More Home Screen Cluttering', 'One focused learning space replaces scattered worksheets and downloads.'),
      ('Everything Is FREE', 'All languages, games and activities at no cost. No ads, no purchases.'),
      ('Loved by Parents and Teachers', 'A calm, practical learning tool made for everyday routines.'),
    ],
  },
  'hi': {
    'kicker': 'खेल-खेल में सीखना', 'title': 'सरल सीखना। स्पष्ट ध्यान।',
    'items': [('कागज़ या PDF की ज़रूरत नहीं', 'अभ्यास और खेल के लिए सब कुछ ऐप में है.'), ('होम स्क्रीन पर कोई अव्यवस्था नहीं', 'एक केंद्रित सीखने की जगह बिखरी वर्कशीट और डाउनलोड की जगह लेती है.'), ('सब कुछ मुफ़्त है', 'सभी भाषाएँ, खेल और गतिविधियाँ बिना किसी शुल्क के. कोई विज्ञापन नहीं, कोई खरीदारी नहीं.'), ('माता-पिता और शिक्षकों को पसंद', 'रोज़मर्रा के लिए शांत और उपयोगी सीखने का साधन.')],
  },
  'te': {
    'kicker': 'ఆటపాటలతో అభ్యాసం', 'title': 'సులభమైన అభ్యాసం. స్పష్టమైన దృష్టి.',
    'items': [('పేపర్ లేదా PDF అవసరం లేదు', 'అభ్యాసం మరియు ఆటకు కావలసినవన్నీ యాప్‌లోనే ఉన్నాయి.'), ('హోమ్ స్క్రీన్‌లో గందరగోళం లేదు', 'ఒకే కేంద్రీకృత అభ్యాస స్థలం వర్క్‌షీట్లు మరియు డౌన్‌లోడ్‌లను భర్తీ చేస్తుంది.'), ('అన్నీ ఉచితం', 'అన్ని భాషలు, ఆటలు మరియు కార్యకలాపాలు ఎలాంటి ఖర్చు లేకుండా. ప్రకటనలు లేవు, కొనుగోళ్లు లేవు.'), ('తల్లిదండ్రులు మరియు ఉపాధ్యాయులకు ఇష్టం', 'ప్రతిరోజూ ఉపయోగించడానికి ప్రశాంతమైన, ఆచరణాత్మక సాధనం.')],
  },
  'ta': {
    'kicker': 'விளையாட்டுடன் கற்றல்', 'title': 'எளிய கற்றல். தெளிவான கவனம்.',
    'items': [('காகிதம் அல்லது PDF தேவையில்லை', 'பயிற்சிக்கும் விளையாட்டிற்கும் தேவையான அனைத்தும் செயலியில் உள்ளது.'), ('முகப்புத் திரையில் குழப்பம் இல்லை', 'ஒரே கற்றல் இடம் சிதறிய பணித்தாள்கள் மற்றும் பதிவிறக்கங்களை மாற்றுகிறது.'), ('அனைத்தும் இலவசம்', 'அனைத்து மொழிகள், விளையாட்டுகள் மற்றும் செயல்பாடுகள் கட்டணமின்றி. விளம்பரங்கள் இல்லை, வாங்குதல்கள் இல்லை.'), ('பெற்றோர்களும் ஆசிரியர்களும் விரும்புகின்றனர்', 'தினசரி பயன்பாட்டிற்கான அமைதியான, பயனுள்ள கற்றல் கருவி.')],
  },
  'gu': {
    'kicker': 'રમતિયાળ રીતે શીખવું', 'title': 'સરળ શિક્ષણ. સ્પષ્ટ ધ્યાન.',
    'items': [('કાગળ અથવા PDFની જરૂર નથી', 'અભ્યાસ અને રમત માટે જરૂરી બધું એપમાં જ છે.'), ('હોમ સ્ક્રીન પર અવ્યવસ્થા નથી', 'એક કેન્દ્રિત શીખવાની જગ્યા વર્કશીટ અને ડાઉનલોડને બદલે છે.'), ('બધું જ મફત છે', 'બધી ભાષાઓ, રમતો અને પ્રવૃત્તિઓ કોઈ ખર્ચ વિના. કોઈ જાહેરાત નહીં, કોઈ ખરીદી નહીં.'), ('માતા-પિતા અને શિક્ષકોને ગમે છે', 'રોજિંદા ઉપયોગ માટે શાંત અને ઉપયોગી શીખવાનું સાધન.')],
  },
  'mr': {
    'kicker': 'खेळातून शिकणे', 'title': 'सोपे शिक्षण. स्पष्ट लक्ष.',
    'items': [('कागद किंवा PDFची गरज नाही', 'सराव आणि खेळासाठी आवश्यक सर्व काही अॅपमध्ये आहे.'), ('होम स्क्रीनवर गोंधळ नाही', 'एक केंद्रित शिकण्याची जागा वर्कशीट आणि डाउनलोडची जागा घेते.'), ('सर्व काही मोफत आहे', 'सर्व भाषा, खेळ आणि उपक्रम कोणत्याही शुल्काशिवाय. जाहिराती नाहीत, खरेदी नाही.'), ('पालक आणि शिक्षकांना आवडते', 'दररोजच्या वापरासाठी शांत आणि उपयुक्त शिक्षण साधन.')],
  },
  'ur': {
    'kicker': 'کھیل کھیل میں سیکھیں', 'title': 'آسان سیکھنا۔ واضح توجہ۔',
    'items': [('کاغذ یا PDF کی ضرورت نہیں', 'مشق اور کھیل کے لیے سب کچھ ایپ میں موجود ہے۔'), ('ہوم اسکرین پر کوئی بے ترتیبی نہیں', 'ایک مرکوز تعلیمی جگہ بکھری ورک شیٹس اور ڈاؤن لوڈز کی جگہ لیتی ہے۔'), ('سب کچھ مفت ہے', 'تمام زبانیں، کھیل اور سرگرمیاں بغیر کسی قیمت کے۔ نہ اشتہارات، نہ خریداری۔'), ('والدین اور اساتذہ کو پسند ہے', 'روزمرہ استعمال کے لیے پرسکون اور عملی تعلیمی ذریعہ۔')],
  },
  'ml': {
    'kicker': 'കളിയിലൂടെ പഠനം', 'title': 'ലളിതമായ പഠനം. വ്യക്തമായ ശ്രദ്ധ.',
    'items': [('പേപ്പറോ PDF-ഓ ആവശ്യമില്ല', 'പരിശീലനത്തിനും കളിക്കുമുള്ളതെല്ലാം ആപ്പിൽ തന്നെ ഉണ്ട്.'), ('ഹോം സ്ക്രീനിൽ അലങ്കോലമില്ല', 'ഒറ്റ പഠനസ്ഥലം വർക്ക്‌ഷീറ്റുകളും ഡൗൺലോഡുകളും മാറ്റിസ്ഥാപിക്കുന്നു.'), ('എല്ലാം സൗജന്യം', 'എല്ലാ ഭാഷകളും കളികളും പ്രവർത്തനങ്ങളും ചെലവില്ലാതെ. പരസ്യങ്ങളില്ല, വാങ്ങലുകളില്ല.'), ('മാതാപിതാക്കൾക്കും അധ്യാപകർക്കും ഇഷ്ടം', 'ദൈനംദിന ഉപയോഗത്തിനുള്ള ശാന്തവും പ്രായോഗികവുമായ ഉപകരണം.')],
  },
  'kn': {
    'kicker': 'ಆಟದ ಮೂಲಕ ಕಲಿಕೆ', 'title': 'ಸರಳ ಕಲಿಕೆ. ಸ್ಪಷ್ಟ ಗಮನ.',
    'items': [('ಕಾಗದ ಅಥವಾ PDF ಅಗತ್ಯವಿಲ್ಲ', 'ಅಭ್ಯಾಸ ಮತ್ತು ಆಟಕ್ಕೆ ಬೇಕಾದ ಎಲ್ಲವೂ ಆ್ಯಪ್‌ನಲ್ಲಿದೆ.'), ('ಹೋಮ್ ಸ್ಕ್ರೀನ್‌ನಲ್ಲಿ ಗೊಂದಲವಿಲ್ಲ', 'ಒಂದು ಕೇಂದ್ರೀಕೃತ ಕಲಿಕಾ ಸ್ಥಳವು ವರ್ಕ್‌ಶೀಟ್ ಮತ್ತು ಡೌನ್‌ಲೋಡ್‌ಗಳನ್ನು ಬದಲಿಸುತ್ತದೆ.'), ('ಎಲ್ಲವೂ ಉಚಿತ', 'ಎಲ್ಲಾ ಭಾಷೆಗಳು, ಆಟಗಳು ಮತ್ತು ಚಟುವಟಿಕೆಗಳು ಯಾವುದೇ ವೆಚ್ಚವಿಲ್ಲದೆ. ಜಾಹೀರಾತುಗಳಿಲ್ಲ, ಖರೀದಿಗಳಿಲ್ಲ.'), ('ಪೋಷಕರು ಮತ್ತು ಶಿಕ್ಷಕರು ಮೆಚ್ಚುತ್ತಾರೆ', 'ದೈನಂದಿನ ಬಳಕೆಗೆ ಶಾಂತ ಮತ್ತು ಉಪಯುಕ್ತ ಕಲಿಕಾ ಸಾಧನ.')],
  },
  'es': {
    'kicker': 'Aprender jugando', 'title': 'Aprendizaje sencillo. Enfoque claro.',
    'items': [('No necesitas papel ni PDF', 'Todo lo que necesitan para practicar y jugar está dentro de la app.'), ('Sin desorden en la pantalla de inicio', 'Un espacio de aprendizaje reemplaza las hojas y descargas dispersas.'), ('Todo es GRATIS', 'Todos los idiomas, juegos y actividades sin costo. Sin anuncios ni compras.'), ('Les encanta a padres y profesores', 'Una herramienta tranquila y práctica para cada día.')],
  },
  'de': {
    'kicker': 'Spielerisch lernen', 'title': 'Einfach lernen. Klarer Fokus.',
    'items': [('Kein Papier oder PDF nötig', 'Alles zum Üben und Spielen ist direkt in der App.'), ('Kein Durcheinander auf dem Startbildschirm', 'Ein konzentrierter Lernort ersetzt verstreute Arbeitsblätter und Downloads.'), ('Alles ist KOSTENLOS', 'Alle Sprachen, Spiele und Aktivitäten ohne Kosten. Keine Werbung, keine Käufe.'), ('Von Eltern und Lehrern geliebt', 'Ein ruhiges, praktisches Lernwerkzeug für den Alltag.')],
  },
  'fr': {
    'kicker': 'Apprendre en jouant', 'title': 'Apprentissage simple. Attention claire.',
    'items': [("Plus besoin de papier ni de PDF", "Tout ce qu'il faut pour pratiquer et jouer est dans l'application."), ("Un écran d'accueil sans encombrement", "Un espace d'apprentissage remplace les feuilles et téléchargements dispersés."), ('Tout est GRATUIT', 'Toutes les langues, tous les jeux et toutes les activités sans frais. Sans publicité ni achat.'), ("Adoré par les parents et les enseignants", "Un outil calme et pratique pour le quotidien.")],
  },
  'pt': {
    'kicker': 'Aprender brincando', 'title': 'Aprendizado simples. Foco claro.',
    'items': [('Sem necessidade de papel ou PDF', 'Tudo para praticar e brincar está dentro do aplicativo.'), ('Sem bagunça na tela inicial', 'Um espaço de aprendizagem substitui folhas e downloads espalhados.'), ('Tudo é GRÁTIS', 'Todos os idiomas, jogos e atividades sem custo. Sem anúncios e sem compras.'), ('Adorado por pais e professores', 'Uma ferramenta calma e prática para o dia a dia.')],
  },
  'ja': {
    'kicker': '遊びながら学ぶ', 'title': 'シンプルな学び。明確な集中。',
    'items': [('紙やPDFはもう必要ありません', '練習や遊びに必要なものがすべてアプリにあります。'), ('ホーム画面が散らかりません', 'ひとつの学習スペースでワークシートやダウンロードを整理できます。'), ('すべて無料です', 'すべての言語、ゲーム、アクティビティが無料。広告も課金もありません。'), ('保護者と先生に好評です', '毎日の学習に使える、落ち着いた実用的なツールです。')],
  },
  'zh': {
    'kicker': '寓教于乐', 'title': '简单学习。专注清晰。',
    'items': [('不再需要纸张或 PDF', '练习和游戏所需的一切都在应用中。'), ('主屏幕不再杂乱', '一个专注的学习空间取代分散的练习册和下载内容。'), ('一切完全免费', '所有语言、游戏和活动均免费。无广告，无内购。'), ('深受家长和老师喜爱', '适合日常使用的轻松实用学习工具。')],
  },
}


class EasyStepBuilder:
    def __init__(self):
        self.project_root = CONFIG['project_root']
        self.data_dir = os.path.join(self.project_root, 'data')
        self.dist_dir = os.path.join(self.project_root, 'dist')
        self.assets_dir = os.path.join(self.project_root, 'assets')
        
        self.categories = self._load_json('categories.json')
        self.languages = self._load_all_languages()
        
    def _load_json(self, filename: str, subdir: str = '') -> Any:
        path = os.path.join(self.data_dir, subdir, filename)
        try:
            with open(path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"❌ Error: {filename} not found at {path}")
            return [] if filename.endswith('categories.json') else {}
        except json.JSONDecodeError as e:
            print(f"❌ Error parsing {filename}: {e}")
            return [] if filename.endswith('categories.json') else {}

    def _load_all_languages(self) -> Dict[str, Dict]:
        languages = {}
        lang_dir = os.path.join(self.data_dir, 'languages')
        
        for code in LANGUAGE_MAP.keys():
            filename = f'{code}.json'
            try:
                with open(os.path.join(lang_dir, filename), 'r', encoding='utf-8') as f:
                    languages[code] = json.load(f)
            except FileNotFoundError:
                print(f"⚠️  Missing: {filename}")
            except json.JSONDecodeError as e:
                print(f"❌ Error parsing {filename}: {e}")
        
        return languages

    def _get_page_url(self, lang_code: str) -> str:
        if lang_code == 'en':
            return f"{CONFIG['base_url']}/"
        return f"{CONFIG['base_url']}/{LANGUAGE_MAP[lang_code]['dir']}/"

    def _get_relative_page_url(self, from_lang: str, to_lang: str) -> str:
        prefix = '../' if from_lang != 'en' else ''
        if to_lang == 'en':
            return f'{prefix}./'
        return f'{prefix}{LANGUAGE_MAP[to_lang]["dir"]}/'

    def _get_asset_prefix(self, lang_code: str) -> str:
        return '../' if lang_code != 'en' else ''

    def _generate_hreflang_tags(self) -> str:
        tags = []
        for code in LANGUAGE_MAP.keys():
            url = self._get_page_url(code)
            tags.append(f'  <link rel="alternate" hreflang="{code}" href="{url}">')
        tags.append(f'  <link rel="alternate" hreflang="x-default" href="{CONFIG["base_url"]}/">')
        return '\n'.join(tags)

    def _generate_structured_data(self, lang_code: str, lang_name: str) -> str:
        page_url = self._get_page_url(lang_code)
        
        org_schema = {
            "@context": "https://schema.org",
            "@type": "SoftwareApplication",
            "name": "EasyStepKids",
            "description": self.languages.get(lang_code, {}).get('categoriesTitle', 'Learn and Trace'),
            "applicationCategory": "EducationalApplication",
            "offers": {
                "@type": "Offer",
                "price": "0",
                "priceCurrency": "USD"
            },
            "operatingSystem": ["iOS", "Android"],
            "url": page_url,
            "inLanguage": lang_code,
            "author": {
                "@type": "Organization",
                "name": "EasyStepKids",
                "url": CONFIG['base_url']
            }
        }

        breadcrumb_schema = {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": 1,
                    "name": "Home",
                    "item": CONFIG['base_url']
                },
                {
                    "@type": "ListItem",
                    "position": 2,
                    "name": lang_name,
                    "item": page_url
                }
            ]
        }

        return f'''  <script type="application/ld+json">
{json.dumps(org_schema, ensure_ascii=False, indent=2)}
  </script>
  <script type="application/ld+json">
{json.dumps(breadcrumb_schema, ensure_ascii=False, indent=2)}
  </script>'''

    def _generate_category_cards(self, lang_data: Dict, lang_code: str) -> str:
        cards = []
        for category in self.categories:
            cat_id = category['id']
            cat_data = lang_data.get('categories', {}).get(cat_id, {})
            icon = category.get('icon', '📚')
            color = category.get('color', ['#3B6CF4', '#3B6CF4'])[0]
            
            title = cat_data.get('title', cat_id.capitalize())
            description = cat_data.get('description', '')
            
            card = f'''    <div class="category-card" style="border-left: 4px solid {color}">
      <div class="category-icon">{icon}</div>
      <h3>{title}</h3>
      <p>{description}</p>
    </div>'''
            cards.append(card)
        
        return '\n'.join(cards)

    def _generate_language_links(self, current_lang: str) -> str:
        links = []
        for code, lang in LANGUAGE_MAP.items():
            url = self._get_relative_page_url(current_lang, code)
            links.append(f'        <li><a href="{url}">{lang["native_name"]}</a></li>')
        return '\n'.join(links)

    def _generate_language_options(self, current_lang: str) -> str:
        options = []
        for code, lang in LANGUAGE_MAP.items():
            url = self._get_relative_page_url(current_lang, code)
            options.append(f'      <a href="{url}" lang="{code}">{lang["native_name"]}</a>')
        return '\n'.join(options)

    def _generate_hero_section(self, lang_code: str) -> str:
        asset_prefix = self._get_asset_prefix(lang_code)

        hero_text = {
            'en': {
                'headline': 'Learning Made Fun for Kids',
                'subheading': 'Interactive tracing, drawing, and educational games for toddlers & early learners. 100% offline & ad-free.',
                'badge': '⭐ Loved by Parents & Teachers',
            },
            'hi': {
                'headline': 'बच्चों के लिए मजेदार सीखना',
                'subheading': '2-6 साल के बच्चों के लिए इंटरैक्टिव ट्रेसिंग, ड्राइंग और शैक्षिक खेल। पूरी तरह सुरक्षित और ऑफलाइन।',
                'badge': '⭐ माता-पिता और शिक्षकों की पसंद',
            },
            'te': {
                'headline': 'పిల్లల కోసం సరదా నేర్చుకోవడం',
                'subheading': '2-6 సంవత్సరాల పిల్లల కోసం ఇంటరాక్టివ్ ట్రేసింగ్, డ్రాయింగ్ మరియు విద్యా గేమ్‌లు.',
                'badge': '⭐ తల్లిదండ్రులు & ఉపాధ్యాయుల ఎంపిక',
            },
            'ta': {
                'headline': 'குழந்தைகளுக்கான மகிழ்ச்சியான கற்றல்',
                'subheading': 'குழந்தைகளுக்கான வரைதல், கோடு பயிற்சி மற்றும் கல்வி விளையாட்டுகள்.',
                'badge': '⭐ பெற்றோர் மற்றும் ஆசிரியர்கள் விரும்பும் செயலி',
            },
            'gu': {
                'headline': 'બાળકો માટે રમતિયાળ શિક્ષણ',
                'subheading': 'બાળકો માટે ઇન્ટરેક્ટિવ ટ્રેસિંગ, ડ્રોઇંગ અને શૈક્ષણિક રમતો.',
                'badge': '⭐ માતાપિતા અને શિક્ષકોની પસંદગી',
            },
            'mr': {
                'headline': 'मुलांसाठी आनंददायी शिक्षण',
                'subheading': 'लहान मुलांसाठी परस्परसंवादी रेखाटन, अक्षराभ्यास आणि शैक्षणिक खेळ.',
                'badge': '⭐ पालक आणि शिक्षकांची पसंती',
            },
            'ur': {
                'headline': 'بچوں کے لیے پرلطف تعلیم',
                'subheading': 'چھوٹے بچوں کے لیے انٹرایکٹو ٹریسنگ، ڈرائنگ اور تعلیمی گیمز۔',
                'badge': '⭐ والدین اور اساتذہ کا پسندیدہ',
            },
            'ml': {
                'headline': 'കുട്ടികൾക്കായി രസകരമായ പഠനം',
                'subheading': 'കൊച്ചുകുട്ടികൾക്കായി ഇന്ററാക്ടീവ് ഡ്രോയിംഗ്, ട്രേസിംഗ്, വിദ്യാഭ്യാസ ഗെയിമുകൾ.',
                'badge': '⭐ അധ്യാപകരുടെയും മാതാപിതാക്കളുടെയും ചോയ്സ്',
            },
            'kn': {
                'headline': 'ಮಕ್ಕಳಿಗಾಗಿ ಮೋಜಿನ ಕಲಿಕೆ',
                'subheading': 'ಚಿಕ್ಕ ಮಕ್ಕಳಿಗಾಗಿ ಸಂವಾದಾತ್ಮಕ ಟ್ರೇಸಿಂಗ್, ಡ್ರಾಯಿಂಗ್ ಮತ್ತು ಶೈಕ್ಷಣಿಕ ಆಟಗಳು.',
                'badge': '⭐ ಪೋಷಕರು ಮತ್ತು ಶಿಕ್ಷಕರ ಆಯ್ಕೆ',
            },
            'es': {
                'headline': 'Aprendizaje divertido para niños',
                'subheading': 'Trazado interactivo, dibujo y juegos educativos para niños pequeños. 100% sin conexión y sin anuncios.',
                'badge': '⭐ Amado por padres y maestros',
            },
            'de': {
                'headline': 'Spielerisches Lernen für Kinder',
                'subheading': 'Interaktives Nachspuren, Malen und Lernspiele für Kleinkinder. 100% offline & werbefrei.',
                'badge': '⭐ Beliebt bei Eltern & Lehrern',
            },
            'fr': {
                'headline': 'Apprendre en s’amusant',
                'subheading': 'Tracé interactif, dessin et jeux éducatifs pour les tout-petits. 100% hors ligne et sans publicité.',
                'badge': '⭐ Recommandé par parents et enseignants',
            },
            'pt': {
                'headline': 'Aprendizado divertido para crianças',
                'subheading': 'Traçado interativo, desenho e jogos educativos para crianças. 100% offline e sem anúncios.',
                'badge': '⭐ Adorado por pais e educadores',
            },
            'ja': {
                'headline': '子ども向け たのしい知育アプリ',
                'subheading': '文字のなぞり書き、お絵かき、楽しいパズルゲーム。完全オフライン＆安心設計。',
                'badge': '⭐ 保護者・先生に選ばれています',
            },
            'zh': {
                'headline': '儿童趣味互动启蒙学习',
                'subheading': '专为幼儿设计的描红涂鸦、线条练习与益智游戏。完全离线，安全无广告。',
                'badge': '⭐ 深受家长与教师信赖',
            },
        }

        hero = hero_text.get(lang_code, hero_text['en'])

        return f'''  <section class="hero-section">
    <div class="hero-container">
      <!-- Left: Text & CTA -->
      <div class="hero-text">
        <div class="hero-badge">{hero['badge']}</div>
        <h1>{hero['headline']}</h1>
        <p class="hero-subheading">{hero['subheading']}</p>
        
        <!-- Key Benefits -->
        <div class="hero-benefits">
          <div class="benefit-item">
            <svg class="benefit-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5">
              <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>
            </svg>
            <span>No Ads &amp; No Tracking</span>
          </div>
          <div class="benefit-item">
            <svg class="benefit-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5">
              <circle cx="12" cy="12" r="10"></circle>
              <path d="m4.93 4.93 4.24 4.24m5.66 5.66 4.24 4.24M12 2v4m0 12v4M2 12h4m12 0h4"/>
            </svg>
            <span>100% Offline Play</span>
          </div>
          <div class="benefit-item">
            <svg class="benefit-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5">
              <polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/>
            </svg>
            <span>Bilingual Speech Audio</span>
          </div>
        </div>
        
        <!-- Official Style App Store & Google Play Badges -->
        <div class="hero-downloads">
          <a href="https://apps.apple.com/us/app/easy-step-kids-trace-learn/id6793364206" class="store-badge-btn" target="_blank" rel="noopener">
            <img class="store-icon" src="{asset_prefix}assets/images/appstore.webp" alt="Apple App Store logo">
            <div class="badge-text">
              <span class="badge-sub">Download on the</span>
              <span class="badge-title">App Store</span>
            </div>
          </a>
          <a href="https://play.google.com/store/apps/details?id=com.easystepkids.app" class="store-badge-btn" target="_blank" rel="noopener">
            <img class="store-icon" src="{asset_prefix}assets/images/playstore.webp" alt="Google Play logo">
            <div class="badge-text">
              <span class="badge-sub">GET IT ON</span>
              <span class="badge-title">Google Play</span>
            </div>
          </a>
        </div>
      </div>
      
      <!-- Right: Phone Device Mockup Frame -->
      <div class="hero-visual">
        <div class="phone-mockup">
          <div class="phone-notch"></div>
          <div class="app-carousel">
            <div class="app-carousel-track">
              <div class="app-slide active">
                <img src="{asset_prefix}assets/images/home.webp" alt="EasyStepKids Activity Menu Screen" loading="eager">
              </div>
              <div class="app-slide">
                <img src="{asset_prefix}assets/images/lang.webp" alt="EasyStepKids Multilingual Language Selection" loading="eager">
              </div>
            </div>
            <div class="app-carousel-dots">
              <button class="app-dot active" type="button" aria-label="Slide 1"></button>
              <button class="app-dot" type="button" aria-label="Slide 2"></button>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>'''

    def _generate_html_page(self, lang_code: str) -> str:
        lang_info = LANGUAGE_MAP[lang_code]
        lang_data = self.languages.get(lang_code, {})
        
        if not lang_data:
            print(f"⚠️  Skipping {lang_code} - no data")
            return None

        page_url = self._get_page_url(lang_code)
        lang_name = lang_info['name']
        native_name = lang_info['native_name']
        dir_attr = 'rtl' if lang_info['rtl'] else 'ltr'
        
        page_title = f"EasyStepKids {lang_name} — Learn, Trace & Play"
        page_desc = f"EasyStepKids helps young children learn {lang_name} alphabets, numbers, colors and shapes through interactive tracing, sounds and drawing activities. Download our free offline learning app for kids."
        
        hreflang_tags = self._generate_hreflang_tags()
        structured_data = self._generate_structured_data(lang_code, lang_name)
        category_cards = self._generate_category_cards(lang_data, lang_code)
        language_links = self._generate_language_links(lang_code)
        language_options = self._generate_language_options(lang_code)
        hero_section = self._generate_hero_section(lang_code)
        categories_title = lang_data.get('categoriesTitle', 'Learn, trace and explore')
        asset_prefix = self._get_asset_prefix(lang_code)
        home_url = self._get_relative_page_url(lang_code, 'en')
        legal_prefix = '../' if lang_code != 'en' else ''
        focus = FOCUS_COPY.get(lang_code, FOCUS_COPY['en'])

        return f'''<!DOCTYPE html>
<html lang="{lang_code}" dir="{dir_attr}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{page_title}</title>
  <meta name="description" content="{page_desc}">
  <meta name="keywords" content="kids learning, alphabets, numbers, colors, shapes, tracing, educational app, {native_name}">
  <meta name="robots" content="index,follow">
  <meta name="language" content="{lang_code}">
  <meta name="author" content="EasyStepKids">
  <meta name="theme-color" content="#1a2c42">
  
  <link rel="canonical" href="{page_url}">
  
  <meta property="og:type" content="website">
  <meta property="og:title" content="{page_title}">
  <meta property="og:description" content="{page_desc}">
  <meta property="og:url" content="{page_url}">
  <meta property="og:image" content="{CONFIG['base_url']}/assets/images/og-image.png">
  <meta property="og:locale" content="{lang_code}_{lang_code.upper()}">
  
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{page_title}">
  <meta name="twitter:description" content="{page_desc}">
  <meta name="twitter:image" content="{CONFIG['base_url']}/assets/images/og-image.png">
  
{hreflang_tags}
  
  <link rel="icon" href="{asset_prefix}assets/images/logo.svg">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700;800&display=swap" rel="stylesheet">
  
  <link rel="stylesheet" href="{asset_prefix}assets/css/style.css">
  <style>
    .hero-section {{
      background: radial-gradient(circle at 85% 20%, #2a4365 0%, #1a2c42 100%);
      padding: 70px 5% 90px;
      position: relative;
      overflow: hidden;
    }}

    .hero-container {{
      max-width: 1200px;
      margin: 0 auto;
      display: grid;
      grid-template-columns: 1.15fr 0.85fr;
      gap: 50px;
      align-items: center;
    }}

    .hero-text {{
      color: #ffffff;
      display: flex;
      flex-direction: column;
      gap: 20px;
    }}

    .hero-badge {{
      align-self: flex-start;
      background: rgba(255, 255, 255, 0.12);
      border: 1px solid rgba(255, 255, 255, 0.22);
      backdrop-filter: blur(8px);
      padding: 6px 14px;
      border-radius: 30px;
      font-size: 0.85rem;
      font-weight: 700;
      color: #fed7aa;
      letter-spacing: 0.02em;
    }}

    .hero-text h1 {{
      margin: 0;
      font-size: clamp(2.2rem, 4vw, 3.4rem);
      line-height: 1.12;
      letter-spacing: -0.02em;
      font-weight: 800;
      color: #ffffff;
    }}

    .hero-subheading {{
      margin: 0;
      font-size: 1.15rem;
      line-height: 1.6;
      color: #cbd5e1;
      max-width: 540px;
    }}

    .hero-benefits {{
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      margin: 10px 0 16px;
    }}

    .benefit-item {{
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 8px 14px;
      background: rgba(15, 23, 42, 0.45);
      border-radius: 12px;
      border: 1px solid rgba(255, 255, 255, 0.14);
      font-size: 0.9rem;
      font-weight: 600;
      color: #f1f5f9;
    }}

    .benefit-icon {{
      width: 17px;
      height: 17px;
      color: #38bdf8;
      flex-shrink: 0;
    }}

    .hero-downloads {{
      display: flex;
      gap: 14px;
      flex-wrap: wrap;
      align-items: center;
      margin-top: 6px;
    }}

    .store-badge-btn {{
      display: inline-flex;
      align-items: center;
      gap: 12px;
      background: #000000;
      color: #ffffff;
      padding: 8px 18px;
      border-radius: 12px;
      border: 1.5px solid rgba(255, 255, 255, 0.25);
      text-decoration: none;
      transition: all 0.22s ease-in-out;
      box-shadow: 0 8px 20px rgba(0, 0, 0, 0.35);
      min-width: 175px;
    }}

    .store-badge-btn:hover {{
      transform: translateY(-3px);
      border-color: rgba(255, 255, 255, 0.6);
      box-shadow: 0 12px 28px rgba(0, 0, 0, 0.5);
    }}

    .store-icon {{
      width: 32px;
      height: 32px;
      object-fit: contain;
      flex-shrink: 0;
    }}

    .badge-text {{
      display: flex;
      flex-direction: column;
      line-height: 1.15;
      text-align: left;
    }}

    .badge-sub {{
      font-size: 0.68rem;
      text-transform: uppercase;
      font-weight: 500;
      color: #94a3b8;
      letter-spacing: 0.04em;
    }}

    .badge-title {{
      font-size: 1.15rem;
      font-weight: 700;
      color: #ffffff;
      letter-spacing: -0.01em;
    }}

    .hero-visual {{
      display: flex;
      justify-content: center;
      align-items: center;
    }}

    .phone-mockup {{
      position: relative;
      width: 100%;
      max-width: 290px;
      background: #0f172a;
      border: 10px solid #1e293b;
      border-radius: 46px;
      box-shadow:
        0 30px 60px -15px rgba(0, 0, 0, 0.7),
        0 0 0 1px rgba(255, 255, 255, 0.15) inset;
      padding: 1px;
      overflow: hidden;
    }}

    .phone-notch {{
      position: absolute;
      top: 10px;
      left: 50%;
      transform: translateX(-50%);
      width: 84px;
      height: 20px;
      background: #000000;
      border-radius: 20px;
      z-index: 20;
    }}

    .app-carousel {{
      position: relative;
      width: 100%;
      border-radius: 36px;
      overflow: hidden;
      aspect-ratio: 9 / 19.5;
      background: #f8fafc;
    }}

    .app-carousel-track {{
      position: relative;
      width: 100%;
      height: 100%;
    }}

    .app-slide {{
      position: absolute;
      inset: 0;
      opacity: 0;
      transition: opacity 0.4s ease-in-out;
      pointer-events: none;
    }}

    .app-slide.active {{
      opacity: 1;
      pointer-events: auto;
    }}

    .app-slide img {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      display: block;
    }}

    .app-carousel-dots {{
      position: absolute;
      bottom: 12px;
      left: 50%;
      transform: translateX(-50%);
      display: flex;
      gap: 7px;
      z-index: 25;
      background: rgba(0, 0, 0, 0.3);
      padding: 4px 10px;
      border-radius: 20px;
      backdrop-filter: blur(4px);
    }}

    .app-dot {{
      width: 8px;
      height: 8px;
      border-radius: 50%;
      border: 0;
      background: rgba(255, 255, 255, 0.45);
      cursor: pointer;
      padding: 0;
      transition: all 0.2s ease;
    }}

    .app-dot.active {{
      background: #ffffff;
      transform: scale(1.25);
    }}

    @media (max-width: 960px) {{
      .hero-container {{
        grid-template-columns: 1fr;
        gap: 40px;
        text-align: center;
      }}

      .hero-badge {{
        align-self: center;
      }}

      .hero-subheading {{
        margin: 0 auto;
      }}

      .hero-benefits {{
        justify-content: center;
      }}

      .hero-downloads {{
        justify-content: center;
      }}

      .phone-mockup {{
        max-width: 260px;
      }}
    }}

    @media (max-width: 480px) {{
      .hero-section {{
        padding: 45px 5% 60px;
      }}

      .store-badge-btn {{
        width: 100%;
        justify-content: center;
      }}
    }}
  </style>
  
  <script async src="https://www.googletagmanager.com/gtag/js?id={CONFIG['google_analytics_id']}"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){{dataLayer.push(arguments);}}
    gtag('js', new Date());
    gtag('config', '{CONFIG['google_analytics_id']}');
  </script>

{structured_data}
</head>
<body>

<header class="navbar">
  <a class="nav-logo" href="{home_url}">
    <img src="{asset_prefix}assets/images/logo.svg" alt="EasyStepKids logo">
    <span class="logo-text">Easy<span>Step</span>Kids</span>
  </a>
  <div class="nav-right">
    <div class="nav-downloads" aria-label="Download EasyStepKids">
      <a class="nav-store nav-store-ios" href="https://apps.apple.com/us/app/easy-step-kids-trace-learn/id6793364206">App Store</a>
      <a class="nav-store nav-store-android" href="https://play.google.com/store/apps/details?id=com.easystepkids.app">Google Play</a>
    </div>
    <div class="language-menu">
      <button class="language-toggle" id="langBtn" type="button" aria-expanded="false" aria-controls="languageOptions">🌐 {lang_name}</button>
      <div class="language-options" id="languageOptions" role="menu">
{language_options}
      </div>
    </div>
  </div>
</header>

{hero_section}

<main class="container">

  <section class="categories-section">
    <h2>{categories_title}</h2>
    <div class="categories-grid">
{category_cards}
    </div>
  </section>

  <section class="features-section">
    <h2>Why EasyStepKids?</h2>
    <div class="features-grid">
      <div class="feature">
        <div class="feature-icon">📱</div>
        <h3>Interactive Learning</h3>
        <p>Engage children with tracing, sounds, and drawing activities.</p>
      </div>
      <div class="feature">
        <div class="feature-icon">🎨</div>
        <h3>Colorful &amp; Fun</h3>
        <p>Bright colors and playful designs keep kids engaged.</p>
      </div>
      <div class="feature">
        <div class="feature-icon">🔊</div>
        <h3>Audio Support</h3>
        <p>Native speaker pronunciation in multiple languages.</p>
      </div>
      <div class="feature">
        <div class="feature-icon">📴</div>
        <h3>Offline Mode</h3>
        <p>Works without internet connection - learn anytime, anywhere.</p>
      </div>
    </div>
    <div class="benefit-rail" aria-label="EasyStepKids benefits">
      <div class="benefit-rail-track">
{chr(10).join(f'        <span>{title}</span>' for title, _ in focus['items'])}
{chr(10).join(f'        <span aria-hidden="true">{title}</span>' for title, _ in focus['items'])}
      </div>
    </div>
  </section>

  <section class="download-section">
    <h2>Download EasyStepKids Today</h2>
    <p>Free educational app for iOS and Android</p>
    <div class="download-buttons">
      <a href="https://apps.apple.com/us/app/easy-step-kids-trace-learn/id6793364206" class="btn btn-ios">
        <span>📱</span> Download on App Store
      </a>
      <a href="https://play.google.com/store/apps/details?id=com.easystepkids.app" class="btn btn-android">
        <span>🤖</span> Get on Google Play
      </a>
    </div>
  </section>
</main>

<footer>
  <div class="footer-content">
    <div class="footer-section">
      <h4>EasyStepKids</h4>
      <p>Making learning fun for young children worldwide.</p>
    </div>
    <div class="footer-section">
      <h4>Languages</h4>
      <ul class="languages-list">
{language_links}
      </ul>
    </div>
    <div class="footer-section">
      <h4>Connect</h4>
      <p><a href="mailto:contact@easystepkids.com">contact@easystepkids.com</a></p>
      <div class="social-links" aria-label="EasyStepKids social media">
        <a href="https://www.facebook.com/profile.php?id=61591880087194" target="_blank" rel="noopener">Facebook</a>
        <a href="https://www.instagram.com/easystepkids" target="_blank" rel="noopener">Instagram</a>
        <a href="https://www.youtube.com/@easystepkids" target="_blank" rel="noopener">YouTube</a>
      </div>
    </div>
    <div class="footer-section">
      <h4>Legal</h4>
      <ul>
        <li><a href="{legal_prefix}privacy.html">Privacy Policy</a></li>
        <li><a href="{legal_prefix}terms.html">Terms of Service</a></li>
      </ul>
    </div>
  </div>
  <div class="footer-bottom">
    <p>&copy; {datetime.now().year} EasyStepKids. All rights reserved.</p>
  </div>
</footer>

<script>
  (function() {{
    const appSlides = Array.from(document.querySelectorAll('.app-slide'));
    const appDots = Array.from(document.querySelectorAll('.app-dot'));
    
    if (appSlides.length > 0) {{
      let currentSlide = 0;
      let autoplayId = null;
      
      function showSlide(index) {{
        currentSlide = (index + appSlides.length) % appSlides.length;
        appSlides.forEach((slide, idx) => {{
          slide.classList.toggle('active', idx === currentSlide);
        }});
        appDots.forEach((dot, idx) => {{
          dot.classList.toggle('active', idx === currentSlide);
        }});
      }}
      
      function startAutoplay() {{
        clearInterval(autoplayId);
        autoplayId = setInterval(() => {{
          showSlide(currentSlide + 1);
        }}, 4000);
      }}
      
      appDots.forEach((dot, idx) => {{
        dot.addEventListener('click', () => {{
          showSlide(idx);
          startAutoplay();
        }});
      }});
      
      showSlide(0);
      startAutoplay();
    }}
    
    const languageMenu = document.querySelector('.language-menu');
    const languageButton = document.querySelector('#langBtn');
    
    if (languageButton) {{
      function closeLanguageMenu() {{
        languageMenu && languageMenu.classList.remove('open');
        languageButton.setAttribute('aria-expanded', 'false');
      }}
      
      languageButton.addEventListener('click', () => {{
        const isOpen = languageMenu.classList.toggle('open');
        languageButton.setAttribute('aria-expanded', String(isOpen));
      }});
      
      document.addEventListener('click', (event) => {{
        if (languageMenu && !languageMenu.contains(event.target)) {{
          closeLanguageMenu();
        }}
      }});
      
      document.addEventListener('keydown', (event) => {{
        if (event.key === 'Escape') closeLanguageMenu();
      }});
    }}
  }})();
</script>
<script src="{asset_prefix}assets/js/main.js"></script>
</body>
</html>'''

    def _create_sitemap(self) -> str:
        today = datetime.now().strftime('%Y-%m-%d')
        xml = f'''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
        xmlns:xhtml="http://www.w3.org/1999/xhtml">
  <url>
    <loc>{CONFIG['base_url']}/</loc>
    <lastmod>{today}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>1.0</priority>
  </url>
'''
        for code in LANGUAGE_MAP.keys():
            if code == 'en':
                continue
            url = self._get_page_url(code)
            xml += f'''  <url>
    <loc>{url}</loc>
    <lastmod>{today}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.9</priority>
  </url>
'''
        for page in ['privacy.html', 'terms.html']:
            xml += f'''  <url>
    <loc>{CONFIG['base_url']}/{page}</loc>
    <lastmod>{today}</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.5</priority>
  </url>
'''
        xml += '</urlset>'
        return xml

    def _create_robots_txt(self) -> str:
        return f'''User-agent: *
Allow: /
Disallow: /admin/
Disallow: /.git/
Sitemap: {CONFIG['base_url']}/sitemap.xml
'''

    def build(self):
        print("🚀 Starting EasyStepKids Build...\n")
        
        os.makedirs(self.dist_dir, exist_ok=True)
        if os.path.exists(self.assets_dir):
            shutil.copytree(self.assets_dir, os.path.join(self.dist_dir, 'assets'), dirs_exist_ok=True)

        for legal_page in ('privacy.html', 'terms.html'):
            template_path = os.path.join(self.project_root, 'templates', legal_page)
            if os.path.exists(template_path):
                output_path = os.path.join(self.dist_dir, legal_page)
                shutil.copy2(template_path, output_path)
        
        if not self.categories:
            print("❌ No categories found. Check data/categories.json")
            return
        
        if not self.languages:
            print("❌ No language files found. Check data/languages/")
            return
        
        generated = 0
        failed = 0
        
        for lang_code in LANGUAGE_MAP.keys():
            try:
                html = self._generate_html_page(lang_code)
                if not html:
                    failed += 1
                    continue
                
                if lang_code == 'en':
                    output_path = os.path.join(self.dist_dir, 'index.html')
                else:
                    lang_dir = os.path.join(self.dist_dir, LANGUAGE_MAP[lang_code]['dir'])
                    os.makedirs(lang_dir, exist_ok=True)
                    output_path = os.path.join(lang_dir, 'index.html')
                
                with open(output_path, 'w', encoding='utf-8') as f:
                    f.write(html)
                
                rel_path = output_path.replace(self.project_root, '.')
                print(f"✅ Generated: {LANGUAGE_MAP[lang_code]['name']:15} ({lang_code}) → {rel_path}")
                generated += 1
            except Exception as e:
                print(f"❌ Error generating {lang_code}: {e}")
                failed += 1
        
        try:
            sitemap_path = os.path.join(self.dist_dir, 'sitemap.xml')
            with open(sitemap_path, 'w', encoding='utf-8') as f:
                f.write(self._create_sitemap())
            print(f"\n✅ Generated: sitemap.xml")
        except Exception as e:
            print(f"\n❌ Error generating sitemap: {e}")
        
        try:
            robots_path = os.path.join(self.dist_dir, 'robots.txt')
            with open(robots_path, 'w', encoding='utf-8') as f:
                f.write(self._create_robots_txt())
            print(f"✅ Generated: robots.txt")
        except Exception as e:
            print(f"❌ Error generating robots.txt: {e}")
        
        print(f"\n{'='*60}")
        print(f"📊 Build Summary: Generated {generated} pages, {failed} failed")
        print(f"📁 Output: {self.dist_dir}")
        print(f"{'='*60}\n")
        return generated, failed


if __name__ == '__main__':
    builder = EasyStepBuilder()
    builder.build()
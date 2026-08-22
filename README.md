# EasyStepKids multilingual static website

This is a static, S3-friendly version of EasyStepKids with one SEO page per language.

## Pages
- `/` English
- `/hindi/`
- `/telugu/`
- `/tamil/`
- `/gujarati/`
- `/marathi/`
- `/urdu/`
- `/malayalam/`
- `/kannada/`
- `/spanish/`
- `/german/`
- `/french/`
- `/portuguese/`
- `/japanese/`
- `/chinese/`

## Upload to S3
Upload the CONTENTS of this folder to the root of your S3 website bucket, preserving the directory structure.

Do not upload the parent folder itself unless you want that folder name in the URL.

## Important
- Replace `privacy.html` and `terms.html` with your existing legal pages if you already have them.
- Replace `assets/images/<language>/hero.svg` with real language-specific screenshots/artwork when available.
- The App Store URL and Google Analytics ID are carried over from the supplied HTML.
- The supplied HTML said "20 Languages" in the hero/meta but listed 15 languages. This build uses the 15 languages actually listed in the supplied page.

# עד הגג 🏙️

מזינים עיר ותאריך ומקבלים את מסיבות הרופטופ: תמונה, קומה, שעה, מחיר וקישור.

## הרצה מקומית
צריך [Node.js](https://nodejs.org) בגרסה 20.9 ומעלה.

```bash
npm install
npm run dev
```

האתר עולה בכתובת http://localhost:3000. אפשר לפתוח אותו גם מהטלפון, דרך כתובת ה-Network שמופיעה בטרמינל. אם עברתם לרשת אחרת, מפעילים מחדש את `npm run dev`.

## אירועים חיים (אופציונלי)
בלי מפתח האתר מציג את הקטלוג. כדי להוסיף אירועי רופטופ מ-Ticketmaster:

1. נרשמים ב-https://developer.ticketmaster.com ומקבלים מפתח חינמי.
2. מעתיקים את `.env.example` לקובץ `.env.local` ומדביקים בו את המפתח.
3. מפעילים מחדש את `npm run dev`.

## עדכון הקטלוג
הקטלוג כולל 12 ערים ונבדק ב-24.12.2026. הוא לא מתעדכן לבד.

```bash
pip install cairocffi opencv-python numpy
npm run data   # scripts/build_data.py -> data/parties.json
npm run art    # מצייר את הפוסטרים
npm test
```

להוספת מסיבה: מוסיפים שורה ב-`scripts/build_data.py` ומריצים את הפקודות. לכל מקום חדש מוסיפים מיקום ב-`GEO`. עיר חדשה מוסיפים גם ב-`lib/cities.ts`, ב-`app/page.tsx` וב-`scripts/art/landmarks.py`.

## תמונות ומפה
- תמונת המסיבה נטענת מעמוד המסיבה או המקום (תמונת התצוגה המקדימה שלו). היא לא נשמרת בפרויקט. כשאין תמונה מוצג איור.
- המפה: MapLibre עם אריחים של OpenFreeMap, בלי מפתח. המיקומים מ-OpenStreetMap ומוגדרים ב-`GEO` שבתוך `scripts/build_data.py`.
- תמונת הרקע (`public/hero.webp`) נוצרה ב-AI.

## פקודות נוספות
`npm run build`, `npm start`, `npm run typecheck`

מסמכי המוצר, הארכיטקטורה והעיצוב נמצאים בתיקיית `docs`.

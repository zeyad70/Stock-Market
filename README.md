# 📊 Saudi Stock Market Trading Bot with ML

مشروع متكامل لروبوت تداول آلي في سوق الأسهم السعودي يستخدم تقنيات Machine Learning و Multi-Timeframe Analysis

---

## 🎯 نظرة عامة

هذا المشروع يوفر حل شامل للتداول الآلي في السوق السعودي، مع التركيز على:

- **تحليل متعدد الأطر الزمنية** (Multi-Timeframe Analysis)
- **20+ مؤشر فني** لتحليل السوق
- **نماذج Machine Learning** للتوقع بحركة الأسعار
- **إدارة مخاطر** متقدمة
- **Backtesting** لاختبار الاستراتيجيات

---

## 📁 هيكل المشروع

```
project/
│
├── main.py                          # الملف الرئيسي لتشغيل المشروع
├── stage1_data_preparation.py       # المرحلة 1: تحضير البيانات
├── stage2_technical_indicators.py   # المرحلة 2: المؤشرات الفنية
├── stage3_ml_models.py              # المرحلة 3: نماذج ML
├── stage4_trading_bot.py            # المرحلة 4: روبوت التداول
│
├── data/                            # البيانات المحولة (Time Frames)
│   ├── data_1min.csv
│   ├── data_5min.csv
│   ├── data_15min.csv
│   ├── data_30min.csv
│   ├── data_1hour.csv
│   └── data_4hour.csv
│
├── data_with_indicators/            # البيانات مع المؤشرات
│   ├── data_1min_indicators.csv
│   ├── data_5min_indicators.csv
│   └── ...
│
└── models/                          # نماذج ML المدربة
    ├── model_5min.pkl
    ├── model_15min.pkl
    ├── model_1hour.pkl
    └── model_4hour.pkl
```

---

## 🚀 المراحل

### المرحلة 1️⃣: تحضير البيانات

**الهدف**: تحويل البيانات الخام إلى Time Frames مختلفة

**المدخلات**:
- `Price_points1.xlsx` - `Price_points5.xlsx` (بيانات دقيقة)
- `stocks.csv` (معلومات الشركات)

**المخرجات**:
- 6 ملفات CSV لكل timeframe: 1min, 5min, 15min, 30min, 1hour, 4hour

**ما يتم إنجازه**:
- دمج 391,694 نقطة سعرية من 5 ملفات Excel
- الربط مع أسماء الشركات (384 شركة)
- Resampling إلى 6 أطر زمنية مختلفة
- OHLCV data (Open, High, Low, Close, Volume)

---

### المرحلة 2️⃣: حساب المؤشرات الفنية

**الهدف**: إضافة 20+ مؤشر فني لكل timeframe

**المؤشرات المحسوبة**:

1. **Moving Averages**
   - SMA (7, 20, 50, 200)
   - EMA (7, 20, 50, 200)

2. **Momentum Indicators**
   - RSI (14)
   - MACD (12, 26, 9)
   - Stochastic Oscillator

3. **Volatility Indicators**
   - Bollinger Bands
   - ATR (Average True Range)

4. **Trend Indicators**
   - ADX (Average Directional Index)
   - Plus/Minus DI

5. **Volume Indicators**
   - Volume SMA
   - Volume Ratio
   - OBV (On-Balance Volume)

6. **Price Action**
   - Price Change
   - Momentum
   - Higher High / Lower Low

**التخصيص حسب الاستراتيجية**:
- **Short-term**: مؤشرات سريعة للتداول اليومي
- **Long-term**: مؤشرات اتجاه للتداول المتأرجح

---

### المرحلة 3️⃣: بناء نماذج ML

**الهدف**: تدريب نماذج للتوقع بحركة الأسعار

**النماذج المستخدمة**:
- Random Forest Regressor
- Gradient Boosting Regressor

**عملية التدريب**:
1. Feature Engineering (اختيار أفضل المؤشرات)
2. Time Series Split (احترام الترتيب الزمني)
3. Scaling (StandardScaler)
4. Training & Validation
5. Feature Importance Analysis

**مقاييس التقييم**:
- RMSE (Root Mean Square Error)
- MAE (Mean Absolute Error)
- R² Score
- Direction Accuracy (دقة توقع الاتجاه)

**النماذج المدربة**:
- نموذج للـ 5min (Short-term)
- نموذج للـ 15min (Short-term)
- نموذج للـ 1hour (Long-term)
- نموذج للـ 4hour (Long-term)

---

### المرحلة 4️⃣: روبوت التداول

**الهدف**: تطبيق استراتيجيات التداول واختبارها

**الميزات الرئيسية**:

#### 🔮 Multi-Timeframe Analysis
- يحلل عدة أطر زمنية في نفس الوقت
- يأخذ الاتجاه العام من الـ timeframe الأطول
- ينفذ الدخول على الـ timeframe الأقصر

**مثال**:
- الاتجاه العام: 4hour → صاعد
- إشارة الدخول: 1hour → شراء
- التنفيذ: دخول في صفقة شراء

#### 💰 إدارة المخاطر
- حساب حجم الصفقة بناءً على:
  - نسبة المخاطرة (2% من رأس المال)
  - Stop Loss (وقف الخسارة)
- التحكم في التعرض للمخاطر

#### 📊 استراتيجيات التداول

**Short-term Strategy**:
- Time Frames: 5min, 15min
- نوع التداول: Scalping & Day Trading
- مدة الصفقة: دقائق إلى ساعات
- إشارات الدخول: عندما يتفق 15min و 5min على الاتجاه

**Long-term Strategy**:
- Time Frames: 1hour, 4hour
- نوع التداول: Swing Trading
- مدة الصفقة: ساعات إلى أيام
- إشارات الدخول: اتجاه قوي على 4hour مع تأكيد 1hour

#### 🔙 Backtesting
- اختبار الاستراتيجية على بيانات تاريخية
- تتبع جميع الصفقات
- حساب مقاييس الأداء

**مقاييس الأداء**:
- إجمالي الصفقات
- نسبة النجاح (Win Rate)
- إجمالي الربح/الخسارة
- متوسط الربح لكل صفقة
- أفضل/أسوأ صفقة
- العائد الكلي (Total Return)

---

## 🎮 كيفية الاستخدام

### الطريقة 1: تشغيل المشروع الكامل

```bash
python main.py
```

سيتم تنفيذ جميع المراحل تلقائياً:
1. تحضير البيانات
2. حساب المؤشرات
3. تدريب النماذج
4. Backtesting

### الطريقة 2: تشغيل مرحلة محددة

```python
# المرحلة 1: تحضير البيانات
python stage1_data_preparation.py

# المرحلة 2: المؤشرات الفنية
python stage2_technical_indicators.py

# المرحلة 3: تدريب النماذج
python stage3_ml_models.py

# المرحلة 4: Backtesting
python stage4_trading_bot.py
```

### الطريقة 3: استخدام البوت في كود Python

```python
from stage4_trading_bot import TradingBot

# إنشاء بوت
bot = TradingBot(strategy_type='short', initial_capital=100000)

# تحميل النماذج
bot.load_models('/home/claude/models', '5min')
bot.load_models('/home/claude/models', '15min')

# توليد إشارة تداول
signal = bot.generate_signal(stock_id, stock_data_dict, current_datetime)

# تنفيذ صفقة
if signal['action'] == 'BUY':
    bot.execute_trade(stock_id, stock_name, 'BUY', price, quantity, datetime)
```

---

## 📊 البيانات المستخدمة

### المصدر
- سوق الأسهم السعودية (تداول)
- 384 شركة مدرجة

### الفترة الزمنية
- من 1 يناير 2025 إلى 14 يناير 2026
- سنة كاملة من البيانات

### الحجم
- 391,694 نقطة سعرية
- دقة زمنية: دقيقة واحدة

### التفاصيل
- OHLCV (Open, High, Low, Close, Volume)
- معلومات الشركات (اسم، رمز، نوع السهم)
- بيانات لحظية حقيقية

---

## 🔧 المتطلبات التقنية

### Python Libraries
```
pandas
numpy
openpyxl
scikit-learn
matplotlib
seaborn
```

### تثبيت المكتبات
```bash
pip install pandas numpy openpyxl scikit-learn matplotlib seaborn --break-system-packages
```

---

## 📈 النتائج المتوقعة

بعد تشغيل المشروع، ستحصل على:

1. **بيانات محولة** إلى 6 أطر زمنية مختلفة
2. **20+ مؤشر فني** لكل timeframe
3. **4 نماذج ML مدربة** (5min, 15min, 1hour, 4hour)
4. **تقرير أداء مفصل** للاستراتيجيات

**مثال على مقاييس الأداء**:
```
📊 تقرير أداء روبوت التداول
==================================================
💰 رأس المال الابتدائي: 100,000.00 ريال
💰 رأس المال النهائي: 105,230.50 ريال
📈 العائد الكلي: 5.23%

📊 إحصائيات الصفقات:
   • إجمالي الصفقات: 25
   • صفقات رابحة: 16
   • صفقات خاسرة: 9
   • نسبة النجاح: 64.00%

💵 الربحية:
   • إجمالي الربح: 5,230.50 ريال
   • متوسط الربح: 209.22 ريال
   • أفضل صفقة: 1,250.00 ريال
   • أسوأ صفقة: -450.00 ريال
==================================================
```

---

## ⚠️ تنبيهات مهمة

### 1. للأغراض التعليمية فقط
هذا المشروع مصمم لأغراض **تعليمية وبحثية** فقط. لا يُنصح باستخدامه للتداول الحقيقي دون:
- اختبار شامل على فترات طويلة
- فهم كامل للمخاطر المالية
- استشارة مالية مهنية

### 2. الأداء السابق لا يضمن النتائج المستقبلية
- النتائج في الـ Backtesting لا تعكس بالضرورة الأداء المستقبلي
- ظروف السوق تتغير باستمرار

### 3. إدارة المخاطر
- لا تستثمر أكثر مما يمكنك تحمل خسارته
- قم دائماً بوضع أوامر Stop Loss
- نوّع محفظتك الاستثمارية

---

## 🔮 التطويرات المستقبلية

### الميزات المخططة:
- [ ] إضافة نماذج Deep Learning (LSTM, Transformer)
- [ ] دعم المزيد من المؤشرات الفنية
- [ ] تحسين Multi-Timeframe Analysis
- [ ] إضافة Sentiment Analysis (تحليل المشاعر من الأخبار)
- [ ] واجهة مستخدم رسومية (GUI)
- [ ] API للتكامل مع منصات التداول
- [ ] إشعارات Telegram/WhatsApp للإشارات
- [ ] تحليل القطاعات والارتباط بين الأسهم

---

## 👥 المساهمة

نرحب بالمساهمات! إذا كان لديك اقتراحات أو تحسينات:
1. Fork المشروع
2. أنشئ فرع جديد (`git checkout -b feature/amazing-feature`)
3. Commit التغييرات (`git commit -m 'Add amazing feature'`)
4. Push إلى الفرع (`git push origin feature/amazing-feature`)
5. افتح Pull Request

---

## 📞 الدعم

للأسئلة والاستفسارات:
- افتح Issue في GitHub
- تواصل عبر البريد الإلكتروني

---

## 📝 الترخيص

هذا المشروع مفتوح المصدر ومتاح للاستخدام التعليمي.

---

## 🙏 شكر وتقدير

- بيانات من سوق الأسهم السعودية (تداول)
- مكتبات Python المستخدمة: pandas, scikit-learn, numpy

---

**صُنع بـ ❤️ في السعودية 🇸🇦**

**تحذير**: التداول في الأسواق المالية ينطوي على مخاطر. استخدم هذا المشروع على مسؤوليتك الخاصة.

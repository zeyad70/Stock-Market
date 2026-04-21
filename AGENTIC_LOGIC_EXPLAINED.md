# 🧠 The "Agentic" Logic: Brain of the Trading System

## نظرة عامة: كيف يفكر النظام؟

نظام التداول الآلي الخاص بنا هو **وكيل ذكي (Intelligent Agent)** يتخذ قرارات بناءً على:
1. **الملاحظة** (Observation) - مراقبة السوق والبيانات
2. **التحليل** (Analysis) - استخدام الأدوات للتحليل
3. **القرار** (Decision) - اختيار الإجراء المناسب
4. **التنفيذ** (Action) - تنفيذ الصفقة

---

## 🛠️ The Agent's Toolbox: الأدوات المتاحة

### 1️⃣ **Data Loading Tool** 📊
```python
class DataLoader:
    """
    أداة تحميل البيانات من timeframes مختلفة
    """
    def load_timeframe(self, timeframe, stock_id):
        # تحميل البيانات من CSV
        return stock_data
```

**متى تُستخدم؟**
- عند بدء التداول
- عند الحاجة لبيانات جديدة
- عند التحقق من التاريخ

---

### 2️⃣ **Technical Indicators Calculator** 📈
```python
class TechnicalIndicators:
    """
    أداة حساب المؤشرات الفنية
    """
    def calculate_rsi(self, prices):
        # حساب RSI
        return rsi_value
    
    def calculate_macd(self, prices):
        # حساب MACD
        return macd, signal, histogram
```

**متى تُستخدم؟**
- لتحليل قوة الاتجاه
- لاكتشاف نقاط الدخول/الخروج
- للتأكد من الإشارات

---

### 3️⃣ **ML Prediction Model** 🤖
```python
class MLPredictor:
    """
    أداة التوقع باستخدام Machine Learning
    """
    def predict_price(self, features, timeframe):
        # استخدام النموذج للتوقع
        predicted_price = self.model.predict(features)
        return predicted_price
```

**متى تُستخدم؟**
- عند الحاجة لتوقع السعر المستقبلي
- لتقييم قوة الإشارة
- لاتخاذ قرار الشراء/البيع

---

### 4️⃣ **Multi-Timeframe Analyzer** ⏰
```python
class MultiTimeframeAnalyzer:
    """
    أداة التحليل المتعدد الأطر الزمنية
    """
    def analyze_all_timeframes(self, stock_id, timeframes):
        analysis = {}
        for tf in timeframes:
            # تحليل كل timeframe
            analysis[tf] = self.analyze_single_tf(stock_id, tf)
        
        # تجميع النتائج
        return self.aggregate_signals(analysis)
```

**متى تُستخدم؟**
- قبل اتخاذ أي قرار تداول
- للحصول على رؤية شاملة
- لتأكيد الإشارات

---

### 5️⃣ **Risk Management Tool** 🛡️
```python
class RiskManager:
    """
    أداة إدارة المخاطر
    """
    def calculate_position_size(self, capital, risk_pct, entry_price, stop_loss):
        # حساب حجم الصفقة الآمن
        position_size = (capital * risk_pct) / (entry_price * stop_loss)
        return position_size
    
    def check_risk_limits(self, open_positions, capital):
        # التحقق من حدود المخاطرة
        return within_limits
```

**متى تُستخدم؟**
- قبل فتح أي صفقة
- للتحقق من التعرض للمخاطر
- لحماية رأس المال

---

### 6️⃣ **Trade Executor** 💼
```python
class TradeExecutor:
    """
    أداة تنفيذ الصفقات
    """
    def execute_buy(self, stock_id, quantity, price):
        # تنفيذ صفقة شراء
        return trade_result
    
    def execute_sell(self, stock_id, quantity, price):
        # تنفيذ صفقة بيع
        return trade_result
```

**متى تُستخدم؟**
- عند تأكد الإشارة
- بعد موافقة Risk Manager
- عند توفر رأس المال

---

### 7️⃣ **Performance Analyzer** 📊
```python
class PerformanceAnalyzer:
    """
    أداة تحليل الأداء
    """
    def calculate_metrics(self, trades_history):
        # حساب مقاييس الأداء
        win_rate = winning_trades / total_trades
        return metrics
```

**متى تُستخدم؟**
- بعد كل صفقة
- في نهاية اليوم/الأسبوع
- لتقييم الاستراتيجية

---

## 🧠 Decision Process: كيف يتخذ الوكيل القرارات؟

### **المرحلة 1: الملاحظة (Observation)**
```
┌─────────────────────────────────────┐
│  الوكيل يراقب السوق باستمرار      │
│  ✓ أسعار جديدة متوفرة؟            │
│  ✓ وقت التحديث؟                   │
│  ✓ هل هناك أحداث مهمة؟            │
└─────────────────────────────────────┘
                 │
                 ▼
         [Decision Point 1]
```

### **نقطة القرار 1: هل أحتاج لتحديث البيانات؟**

```python
def should_update_data(self):
    """
    يقرر الوكيل: هل يحتاج لتحديث البيانات؟
    """
    # قاعدة القرار
    if (time_since_last_update > update_interval) or (new_candle_closed):
        # استخدم أداة Data Loading
        self.data_loader.load_timeframe(timeframe, stock_id)
        return True
    else:
        # استخدم البيانات الموجودة في الذاكرة
        return False
```

**الحالات:**
- ✅ **استخدم الأداة**: إذا مرت 5 دقائق من آخر تحديث (للـ 5min timeframe)
- ❌ **من الذاكرة**: إذا البيانات لا تزال حديثة

---

### **المرحلة 2: التحليل (Analysis)**
```
┌─────────────────────────────────────┐
│  الوكيل يحلل البيانات              │
│  ✓ ما هي المؤشرات الحالية؟       │
│  ✓ ما هو التوقع من ML؟            │
│  ✓ ما هو الاتجاه على timeframes؟  │
└─────────────────────────────────────┘
                 │
                 ▼
         [Decision Point 2]
```

### **نقطة القرار 2: أي أداة تحليل أستخدم؟**

```python
def analyze_stock(self, stock_id):
    """
    يقرر الوكيل: أي أدوات تحليل يستخدم؟
    """
    
    # القرار 1: هل البيانات كافية لـ ML؟
    if len(historical_data) >= MIN_DATA_FOR_ML:
        # استخدم ML Model
        prediction = self.ml_predictor.predict_price(features, timeframe)
        confidence = HIGH
    else:
        # استخدم Technical Indicators فقط
        prediction = None
        confidence = MEDIUM
    
    # القرار 2: هل أحتاج Multi-Timeframe Analysis؟
    if self.strategy_type == 'long_term' or confidence < THRESHOLD:
        # استخدم Multi-Timeframe Analyzer
        mtf_analysis = self.mtf_analyzer.analyze_all_timeframes(stock_id)
        # دمج النتائج
        final_signal = self.combine_signals(prediction, mtf_analysis)
    else:
        # استخدم Single Timeframe فقط
        final_signal = self.generate_signal_from_prediction(prediction)
    
    return final_signal
```

**مثال على التفكير:**
```
🤔 الوكيل يفكر:
   "عندي 50 شمعة تاريخية فقط لهذا السهم..."
   "هذا أقل من 100 شمعة المطلوبة للـ ML..."
   "❌ لن استخدم ML Model"
   "✅ سأستخدم Technical Indicators فقط"
   
   "لكن الإشارة من RSI ليست قوية..."
   "✅ سأستخدم Multi-Timeframe Analysis للتأكيد"
```

---

### **المرحلة 3: القرار (Decision)**
```
┌─────────────────────────────────────┐
│  الوكيل يتخذ قرار التداول          │
│  ✓ شراء، بيع، أو انتظار؟          │
│  ✓ كم حجم الصفقة؟                  │
│  ✓ أين Stop Loss؟                  │
└─────────────────────────────────────┘
                 │
                 ▼
         [Decision Point 3]
```

### **نقطة القرار 3: ما هو الإجراء المناسب؟**

```python
def decide_action(self, stock_id, analysis_result):
    """
    يقرر الوكيل: ما هو الإجراء المناسب؟
    """
    
    # استخراج المعلومات من التحليل
    signal = analysis_result['signal']  # BUY, SELL, HOLD
    confidence = analysis_result['confidence']
    
    # القرار 1: هل الإشارة قوية بما يكفي؟
    if confidence < self.min_confidence_threshold:
        # ❌ الإشارة ضعيفة - لا تفعل شيء
        return {'action': 'HOLD', 'reason': 'Low confidence'}
    
    # القرار 2: هل لدي صفقة مفتوحة؟
    if self.has_open_position(stock_id):
        # لدي صفقة مفتوحة
        if signal == 'SELL' or self.should_take_profit(stock_id):
            # ✅ استخدم Trade Executor للبيع
            return {'action': 'SELL', 'reason': 'Take profit or exit signal'}
        else:
            # انتظر
            return {'action': 'HOLD', 'reason': 'Holding position'}
    
    else:
        # لا توجد صفقة مفتوحة
        if signal == 'BUY':
            # قبل الشراء، استشر Risk Manager
            if self.risk_manager.can_open_position():
                # ✅ آمن للشراء
                position_size = self.risk_manager.calculate_position_size(...)
                return {
                    'action': 'BUY',
                    'quantity': position_size,
                    'reason': 'Strong buy signal'
                }
            else:
                # ❌ تجاوزنا حد المخاطرة
                return {'action': 'HOLD', 'reason': 'Risk limit reached'}
        else:
            # إشارة HOLD أو SELL (ولا توجد صفقة للبيع)
            return {'action': 'HOLD', 'reason': 'No signal'}
```

**مثال على سلسلة القرارات:**
```
🤔 الوكيل يفكر خطوة بخطوة:

1. "تحليل Multi-Timeframe يقول: شراء بثقة 75%"
   ✅ الثقة أعلى من الحد الأدنى (60%)

2. "هل لدي صفقة مفتوحة لهذا السهم؟"
   ❌ لا

3. "إذاً الإشارة هي: شراء"
   ⏩ استشير Risk Manager

4. Risk Manager يقول:
   "✓ لديك رأس مال: 95,000 ريال"
   "✓ صفقات مفتوحة: 2 من 5"
   "✓ يمكنك فتح صفقة جديدة"
   ✅ موافقة

5. "كم أشتري؟"
   ⏩ احسب Position Size:
   - رأس المال: 95,000
   - مخاطرة: 2% = 1,900 ريال
   - سعر السهم: 50 ريال
   - Stop Loss: 2% = 1 ريال
   - الكمية = 1,900 / 1 = 1,900 سهم
   ✅ اشتري 1,900 سهم

6. "جاهز للتنفيذ!"
   ⏩ استخدم Trade Executor
```

---

### **المرحلة 4: التنفيذ (Action)**
```
┌─────────────────────────────────────┐
│  الوكيل ينفذ القرار                │
│  ✓ إرسال أمر الشراء/البيع         │
│  ✓ تسجيل الصفقة                    │
│  ✓ تحديث المحفظة                   │
└─────────────────────────────────────┘
                 │
                 ▼
         [Decision Point 4]
```

### **نقطة القرار 4: هل التنفيذ ناجح؟**

```python
def execute_decision(self, decision):
    """
    يقرر الوكيل: كيف أتعامل مع نتيجة التنفيذ؟
    """
    
    # تنفيذ الأمر
    if decision['action'] == 'BUY':
        success, result = self.trade_executor.execute_buy(
            stock_id=decision['stock_id'],
            quantity=decision['quantity'],
            price=decision['price']
        )
    
    # القرار: ماذا أفعل بعد التنفيذ؟
    if success:
        # ✅ نجح التنفيذ
        # احفظ الصفقة في التاريخ
        self.save_trade(result)
        
        # استخدم Performance Analyzer
        self.performance_analyzer.update_metrics(result)
        
        # عرض تقرير
        self.log_trade(result)
        
        return True
    
    else:
        # ❌ فشل التنفيذ
        # سجل الخطأ
        self.log_error(result)
        
        # أعد المحاولة؟
        if self.should_retry(result):
            # ✅ أعد المحاولة
            return self.execute_decision(decision)
        else:
            # ❌ تجاهل هذه الصفقة
            return False
```

---

## 🔄 The Complete Decision Flow: التدفق الكامل

```
START
  │
  ▼
┌─────────────────────┐
│  1. Observation     │ ◄───┐
│  مراقبة السوق      │     │
└─────────────────────┘     │
  │                         │
  ▼                         │
[هل البيانات محدثة؟]        │
  │                         │
  ├─YES─► من الذاكرة         │
  │                         │
  └─NO──► Data Loader Tool  │
  │                         │
  ▼                         │
┌─────────────────────┐     │
│  2. Analysis        │     │
│  التحليل            │     │
└─────────────────────┘     │
  │                         │
  ▼                         │
[كم البيانات المتوفرة؟]     │
  │                         │
  ├─>100─► ML Model         │
  │                         │
  └─<100─► Indicators Only  │
  │                         │
  ▼                         │
[ما مستوى الثقة؟]           │
  │                         │
  ├─High─► Single TF        │
  │                         │
  └─Low──► Multi-TF Analyzer│
  │                         │
  ▼                         │
┌─────────────────────┐     │
│  3. Decision        │     │
│  القرار             │     │
└─────────────────────┘     │
  │                         │
  ▼                         │
[ما الإشارة؟]               │
  │                         │
  ├─BUY──► Risk Manager     │
  │        │                │
  │        ▼                │
  │   [موافقة؟]            │
  │        │                │
  │   ├─YES─► Trade Executor│
  │   │                     │
  │   └─NO──┐               │
  │         │               │
  ├─SELL─► Trade Executor   │
  │                         │
  └─HOLD──┐                 │
          │                 │
          ▼                 │
┌─────────────────────┐     │
│  4. Action          │     │
│  التنفيذ            │     │
└─────────────────────┘     │
  │                         │
  ▼                         │
[نجح؟]                      │
  │                         │
  ├─YES─► Performance Analyzer
  │                         │
  └─NO──► Log & Retry?      │
          │                 │
          └─────────────────┘
```

---

## 📝 Example: Real Decision Scenario

### **السيناريو: الساعة 10:30 صباحاً - سهم الراجحي**

```python
# ======== الوقت: 10:30 AM ========

# 1. الملاحظة
agent.observe()
# Output: "شمعة جديدة 5min اغلقت للتو"

# 2. القرار: تحديث البيانات
if agent.should_update_data():
    # ✅ استخدم Data Loader
    data = agent.data_loader.load_timeframe('5min', 'alrajhi_bank_id')
    print("✓ تم تحميل بيانات جديدة")

# 3. التحليل
# القرار: استخدم ML لأن لدينا بيانات كافية
if len(data) >= 100:
    # ✅ استخدم ML Model
    prediction = agent.ml_predictor.predict_price(
        features=data.iloc[-1],
        timeframe='5min'
    )
    print(f"✓ ML Prediction: {prediction:.2f} SAR")
    print(f"✓ Current Price: {data.iloc[-1]['close']:.2f} SAR")
    print(f"✓ Expected Change: {((prediction - data.iloc[-1]['close']) / data.iloc[-1]['close'] * 100):.2f}%")

# القرار: الثقة منخفضة، استخدم Multi-TF
confidence = abs((prediction - data.iloc[-1]['close']) / data.iloc[-1]['close'])
if confidence < 0.01:  # أقل من 1%
    # ✅ استخدم Multi-Timeframe Analyzer
    print("⚠️ ثقة منخفضة، استخدم Multi-Timeframe Analysis")
    
    mtf_analysis = agent.mtf_analyzer.analyze_all_timeframes(
        stock_id='alrajhi_bank_id',
        timeframes=['5min', '15min', '1hour']
    )
    
    print("\n📊 Multi-Timeframe Analysis:")
    for tf, result in mtf_analysis.items():
        print(f"   {tf}: {result['signal']} (confidence: {result['confidence']:.0f}%)")

# 4. القرار النهائي
final_decision = agent.decide_action('alrajhi_bank_id', mtf_analysis)

print(f"\n💡 القرار النهائي: {final_decision['action']}")
print(f"   السبب: {final_decision['reason']}")

# 5. التنفيذ (إذا كان BUY أو SELL)
if final_decision['action'] in ['BUY', 'SELL']:
    # ✅ استخدم Risk Manager أولاً
    if agent.risk_manager.can_open_position():
        position_size = agent.risk_manager.calculate_position_size(
            capital=agent.capital,
            risk_pct=0.02,
            entry_price=data.iloc[-1]['close'],
            stop_loss_pct=0.02
        )
        
        print(f"\n🛡️ Risk Manager موافق:")
        print(f"   حجم الصفقة: {position_size} سهم")
        
        # ✅ استخدم Trade Executor
        success, result = agent.trade_executor.execute_buy(
            stock_id='alrajhi_bank_id',
            quantity=position_size,
            price=data.iloc[-1]['close']
        )
        
        if success:
            print(f"\n✅ تم التنفيذ بنجاح!")
            print(f"   شراء {result['quantity']} سهم @ {result['price']:.2f} SAR")
            
            # ✅ استخدم Performance Analyzer
            agent.performance_analyzer.update_metrics(result)
```

### **Output المتوقع:**
```
✓ تم تحميل بيانات جديدة
✓ ML Prediction: 87.50 SAR
✓ Current Price: 87.20 SAR
✓ Expected Change: +0.34%

⚠️ ثقة منخفضة، استخدم Multi-Timeframe Analysis

📊 Multi-Timeframe Analysis:
   5min: BUY (confidence: 60%)
   15min: BUY (confidence: 75%)
   1hour: BUY (confidence: 80%)

💡 القرار النهائي: BUY
   السبب: Strong buy signal across all timeframes

🛡️ Risk Manager موافق:
   حجم الصفقة: 217 سهم

✅ تم التنفيذ بنجاح!
   شراء 217 سهم @ 87.20 SAR
```

---

## 🎯 Key Decision Rules: قواعد القرار الرئيسية

### **Rule 1: Data Freshness**
```python
if time_elapsed > timeframe_interval:
    use_tool(DataLoader)
else:
    use_memory()
```

### **Rule 2: Analysis Method**
```python
if historical_data >= MIN_DATA_FOR_ML:
    use_tool(MLModel)
else:
    use_tool(TechnicalIndicators)
```

### **Rule 3: Confidence Check**
```python
if confidence < THRESHOLD:
    use_tool(MultiTimeframeAnalyzer)
else:
    proceed_with_single_timeframe()
```

### **Rule 4: Risk Verification**
```python
before_any_trade:
    if not risk_manager.approve():
        reject_trade()
    else:
        use_tool(TradeExecutor)
```

### **Rule 5: Performance Tracking**
```python
after_every_trade:
    use_tool(PerformanceAnalyzer)
    log_results()
```

---

## 📊 Tool Usage Statistics (Example)

```
Tool Usage Over 100 Trading Decisions:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
DataLoader:              100 times (100%)
TechnicalIndicators:      85 times  (85%)
MLModel:                  75 times  (75%)
MultiTimeframeAnalyzer:   45 times  (45%)
RiskManager:              30 times  (30%)
TradeExecutor:            25 times  (25%)
PerformanceAnalyzer:      25 times  (25%)

Decision Outcomes:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
BUY:   25 (25%)
SELL:  20 (20%)
HOLD:  55 (55%)
```

---

## 🔑 Key Takeaways

1. **الوكيل يستخدم الأدوات حسب الحاجة** - ليس كل أداة تُستخدم في كل قرار
2. **القرارات متسلسلة ومنطقية** - كل قرار يبني على السابق
3. **الذاكرة تُستخدم للبيانات الحديثة** - لتوفير الوقت والموارد
4. **الأدوات تُستخدم للتحليل العميق** - عند الحاجة لدقة أعلى
5. **إدارة المخاطر دائماً أولوية** - لا صفقة بدون موافقة Risk Manager

---

**🧠 هذا هو "دماغ" النظام - منطق واضح ومنظم لاتخاذ قرارات تداول ذكية!**

"""
أمثلة عملية لاستخدام المشروع
==============================

هذا الملف يحتوي على أمثلة جاهزة يمكنك تشغيلها مباشرة
"""

import sys
sys.path.append('/home/claude')

import pandas as pd
import numpy as np
import pickle
import os


# ==================== مثال 1: تحليل بيانات سهم معين ====================

def example1_analyze_single_stock():
    """
    مثال 1: تحليل سهم واحد على timeframes مختلفة
    """
    print("\n" + "="*70)
    print("مثال 1: تحليل سهم واحد")
    print("="*70)
    
    # تحميل بيانات 5min
    data_5min = pd.read_csv('/home/claude/data_with_indicators/data_5min_indicators.csv')
    
    # اختيار سهم (مثلاً: أرامكو)
    stock_name = 'Saudi Arabian Oil Co.'
    stock_data = data_5min[data_5min['name'] == stock_name].copy()
    
    print(f"\n📊 تحليل سهم: {stock_name}")
    print(f"عدد الشموع: {len(stock_data)}")
    print(f"الفترة: {stock_data['datetime'].min()} إلى {stock_data['datetime'].max()}")
    
    # آخر 5 شموع
    print("\n📈 آخر 5 شموع:")
    cols = ['datetime', 'open', 'high', 'low', 'close', 'volume', 'RSI', 'MACD']
    print(stock_data[cols].tail(5).to_string(index=False))
    
    # إحصائيات
    print(f"\n📊 إحصائيات السعر:")
    print(f"   • الحد الأدنى: {stock_data['close'].min():.2f} ريال")
    print(f"   • الحد الأقصى: {stock_data['close'].max():.2f} ريال")
    print(f"   • المتوسط: {stock_data['close'].mean():.2f} ريال")
    print(f"   • السعر الحالي: {stock_data['close'].iloc[-1]:.2f} ريال")
    
    # تحليل المؤشرات
    current = stock_data.iloc[-1]
    print(f"\n📊 المؤشرات الحالية:")
    print(f"   • RSI: {current['RSI']:.2f}")
    print(f"   • MACD: {current['MACD']:.4f}")
    print(f"   • Volume Ratio: {current['Volume_Ratio']:.2f}")
    
    # تفسير
    print(f"\n💡 التفسير:")
    if current['RSI'] > 70:
        print("   • RSI > 70: السهم في منطقة التشبع الشرائي (قد يكون وقت البيع)")
    elif current['RSI'] < 30:
        print("   • RSI < 30: السهم في منطقة التشبع البيعي (قد يكون وقت الشراء)")
    else:
        print("   • RSI في المنطقة المحايدة")
    
    if current['MACD'] > 0:
        print("   • MACD > 0: إشارة صعود")
    else:
        print("   • MACD < 0: إشارة هبوط")


# ==================== مثال 2: مقارنة أداء عدة أسهم ====================

def example2_compare_stocks():
    """
    مثال 2: مقارنة أداء عدة أسهم
    """
    print("\n" + "="*70)
    print("مثال 2: مقارنة أداء الأسهم")
    print("="*70)
    
    # تحميل البيانات
    data = pd.read_csv('/home/claude/data_with_indicators/data_1hour_indicators.csv')
    data['datetime'] = pd.to_datetime(data['datetime'])
    
    # اختيار أسهم للمقارنة
    stocks_to_compare = [
        'Saudi Arabian Oil Co.',
        'Al Rajhi Bank',
        'Saudi Telecom Company',
        'Saudi Basic Industries Corporation',
        'Almarai Co. Ltd.'
    ]
    
    print("\n📊 مقارنة العائد على الاستثمار (آخر 30 يوم):\n")
    
    results = []
    for stock in stocks_to_compare:
        stock_data = data[data['name'] == stock].copy()
        
        if len(stock_data) > 30:
            # حساب العائد
            start_price = stock_data.iloc[-30]['close']
            end_price = stock_data.iloc[-1]['close']
            return_pct = ((end_price - start_price) / start_price) * 100
            
            results.append({
                'stock': stock,
                'start_price': start_price,
                'end_price': end_price,
                'return': return_pct
            })
    
    # ترتيب حسب العائد
    results_df = pd.DataFrame(results).sort_values('return', ascending=False)
    
    for _, row in results_df.iterrows():
        emoji = "📈" if row['return'] > 0 else "📉"
        print(f"{emoji} {row['stock'][:30]:30s} | العائد: {row['return']:+6.2f}% | {row['start_price']:.2f} → {row['end_price']:.2f}")


# ==================== مثال 3: استخدام النموذج للتوقع ====================

def example3_predict_with_model():
    """
    مثال 3: استخدام نموذج ML للتوقع
    """
    print("\n" + "="*70)
    print("مثال 3: التوقع باستخدام ML")
    print("="*70)
    
    # تحميل النموذج
    timeframe = '5min'
    model_path = f'/home/claude/models/model_{timeframe}.pkl'
    scaler_path = f'/home/claude/models/scaler_{timeframe}.pkl'
    features_path = f'/home/claude/models/features_{timeframe}.pkl'
    
    if not os.path.exists(model_path):
        print("⚠️ النموذج غير موجود. يرجى تشغيل المرحلة 3 أولاً.")
        return
    
    with open(model_path, 'rb') as f:
        model = pickle.load(f)
    
    with open(scaler_path, 'rb') as f:
        scaler = pickle.load(f)
    
    with open(features_path, 'rb') as f:
        features = pickle.load(f)
    
    print(f"✅ تم تحميل نموذج {timeframe}")
    
    # تحميل البيانات
    data = pd.read_csv(f'/home/claude/data_with_indicators/data_{timeframe}_indicators.csv')
    
    # اختيار سهم
    stock_name = 'Al Rajhi Bank'
    stock_data = data[data['name'] == stock_name].copy()
    
    if len(stock_data) < 10:
        print(f"⚠️ لا توجد بيانات كافية لـ {stock_name}")
        return
    
    # آخر صف (البيانات الحالية)
    current_data = stock_data.iloc[-1]
    
    # استخراج Features
    X = current_data[features].values.reshape(1, -1)
    
    # Scaling
    X_scaled = scaler.transform(X)
    
    # التوقع
    predicted_price = model.predict(X_scaled)[0]
    current_price = current_data['close']
    
    # حساب التغير المتوقع
    change_pct = ((predicted_price - current_price) / current_price) * 100
    
    print(f"\n📊 نتيجة التوقع لـ {stock_name}:")
    print(f"   • السعر الحالي: {current_price:.2f} ريال")
    print(f"   • السعر المتوقع: {predicted_price:.2f} ريال")
    print(f"   • التغير المتوقع: {change_pct:+.2f}%")
    
    # تفسير
    print(f"\n💡 التوصية:")
    if change_pct > 1:
        print(f"   🟢 إشارة شراء قوية (+{change_pct:.2f}%)")
    elif change_pct > 0.3:
        print(f"   🟢 إشارة شراء ({change_pct:+.2f}%)")
    elif change_pct < -1:
        print(f"   🔴 إشارة بيع قوية ({change_pct:.2f}%)")
    elif change_pct < -0.3:
        print(f"   🔴 إشارة بيع ({change_pct:.2f}%)")
    else:
        print(f"   ⚪ انتظر ({change_pct:+.2f}%)")


# ==================== مثال 4: Multi-Timeframe Analysis ====================

def example4_multi_timeframe_analysis():
    """
    مثال 4: تحليل متعدد الأطر الزمنية
    """
    print("\n" + "="*70)
    print("مثال 4: Multi-Timeframe Analysis")
    print("="*70)
    
    # تحميل البيانات من timeframes مختلفة
    stock_name = 'Saudi Telecom Company'
    
    timeframes = ['5min', '15min', '1hour']
    analysis = {}
    
    for tf in timeframes:
        data = pd.read_csv(f'/home/claude/data_with_indicators/data_{tf}_indicators.csv')
        stock_data = data[data['name'] == stock_name].copy()
        
        if len(stock_data) > 0:
            current = stock_data.iloc[-1]
            
            # تحديد الاتجاه
            if current['close'] > current['SMA_20']:
                trend = 'صاعد 📈'
            else:
                trend = 'هابط 📉'
            
            # قوة الاتجاه
            rsi = current['RSI']
            if rsi > 70:
                strength = 'قوي جداً (تشبع شرائي)'
            elif rsi > 50:
                strength = 'قوي'
            elif rsi > 30:
                strength = 'ضعيف'
            else:
                strength = 'ضعيف جداً (تشبع بيعي)'
            
            analysis[tf] = {
                'trend': trend,
                'strength': strength,
                'rsi': rsi,
                'price': current['close']
            }
    
    # عرض التحليل
    print(f"\n📊 تحليل متعدد الأطر لـ {stock_name}:\n")
    
    for tf, data in analysis.items():
        print(f"⏰ {tf:7s} | {data['trend']:8s} | قوة: {data['strength']:25s} | RSI: {data['rsi']:.1f}")
    
    # الخلاصة
    print(f"\n💡 الخلاصة:")
    trends = [d['trend'] for d in analysis.values()]
    
    if all('صاعد' in t for t in trends):
        print("   🟢 الاتجاه العام: صاعد على جميع الأطر الزمنية - إشارة شراء قوية")
    elif all('هابط' in t for t in trends):
        print("   🔴 الاتجاه العام: هابط على جميع الأطر الزمنية - إشارة بيع قوية")
    else:
        print("   ⚪ الأطر الزمنية متضاربة - يُنصح بالانتظار")


# ==================== مثال 5: محاكاة صفقة ====================

def example5_simulate_trade():
    """
    مثال 5: محاكاة صفقة واحدة
    """
    print("\n" + "="*70)
    print("مثال 5: محاكاة صفقة تداول")
    print("="*70)
    
    # معلومات الصفقة
    stock_name = "Saudi Aramco"
    entry_price = 27.50
    quantity = 100
    capital = 100000
    
    print(f"\n📝 تفاصيل الصفقة:")
    print(f"   • السهم: {stock_name}")
    print(f"   • سعر الدخول: {entry_price:.2f} ريال")
    print(f"   • الكمية: {quantity} سهم")
    print(f"   • رأس المال: {capital:,.2f} ريال")
    
    # تكلفة الصفقة
    cost = entry_price * quantity
    print(f"   • تكلفة الصفقة: {cost:,.2f} ريال")
    print(f"   • نسبة من رأس المال: {(cost/capital)*100:.2f}%")
    
    # Stop Loss & Take Profit
    stop_loss = entry_price * 0.98  # 2% stop loss
    take_profit = entry_price * 1.04  # 4% take profit
    
    print(f"\n🛡️ إدارة المخاطر:")
    print(f"   • Stop Loss: {stop_loss:.2f} ريال (-2%)")
    print(f"   • Take Profit: {take_profit:.2f} ريال (+4%)")
    
    # محاكاة سيناريوهات
    scenarios = [
        ("أسوأ سيناريو (Stop Loss)", stop_loss),
        ("سيناريو محايد (+1%)", entry_price * 1.01),
        ("أفضل سيناريو (Take Profit)", take_profit),
    ]
    
    print(f"\n📊 السيناريوهات المحتملة:\n")
    
    for scenario_name, exit_price in scenarios:
        profit = (exit_price - entry_price) * quantity
        profit_pct = ((exit_price - entry_price) / entry_price) * 100
        new_capital = capital + profit
        
        emoji = "🔴" if profit < 0 else "🟢"
        print(f"{emoji} {scenario_name:30s}")
        print(f"     سعر الخروج: {exit_price:.2f} ريال")
        print(f"     الربح/الخسارة: {profit:+,.2f} ريال ({profit_pct:+.2f}%)")
        print(f"     رأس المال الجديد: {new_capital:,.2f} ريال")
        print()


# ==================== القائمة الرئيسية ====================

def main():
    """
    تشغيل جميع الأمثلة
    """
    print("\n" + "🎯"*35)
    print("="*70)
    print(" "*20 + "أمثلة عملية")
    print("="*70)
    print("🎯"*35)
    
    examples = {
        '1': ('تحليل سهم واحد', example1_analyze_single_stock),
        '2': ('مقارنة أداء الأسهم', example2_compare_stocks),
        '3': ('التوقع باستخدام ML', example3_predict_with_model),
        '4': ('Multi-Timeframe Analysis', example4_multi_timeframe_analysis),
        '5': ('محاكاة صفقة', example5_simulate_trade),
    }
    
    print("\nاختر مثال لتشغيله:")
    for key, (name, _) in examples.items():
        print(f"   {key}. {name}")
    print("   0. تشغيل جميع الأمثلة")
    print("   q. خروج")
    
    choice = input("\nالخيار: ").strip()
    
    if choice == '0':
        # تشغيل جميع الأمثلة
        for _, (_, func) in examples.items():
            try:
                func()
            except Exception as e:
                print(f"❌ خطأ: {str(e)}")
            input("\n⏸️  اضغط Enter للمثال التالي...")
    
    elif choice in examples:
        _, func = examples[choice]
        try:
            func()
        except Exception as e:
            print(f"❌ خطأ: {str(e)}")
    
    elif choice.lower() == 'q':
        print("\n👋 مع السلامة!")
    
    else:
        print("\n⚠️ خيار غير صحيح")


if __name__ == "__main__":
    main()

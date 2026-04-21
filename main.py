"""
📊 Saudi Stock Market Trading Bot with ML
=========================================

مشروع متكامل لروبوت تداول آلي في سوق الأسهم السعودي
يستخدم Machine Learning و Multi-Timeframe Analysis

المراحل:
---------
1. تحضير البيانات (Data Preparation)
2. حساب المؤشرات الفنية (Technical Indicators)
3. بناء نماذج ML (Machine Learning Models)
4. روبوت التداول (Trading Bot + Backtesting)

الاستراتيجيات:
-------------
- Short-term: 1min, 5min, 15min (Scalping & Day Trading)
- Long-term: 30min, 1hour, 4hour (Swing Trading)

المميزات:
--------
✓ Multi-Timeframe Analysis
✓ 20+ Technical Indicators
✓ ML-based Price Prediction
✓ Risk Management
✓ Backtesting Engine
✓ Performance Analytics
"""

import sys
import os
from datetime import datetime

# إضافة المسار الحالي إلى sys.path
sys.path.append('/home/claude')

# استيراد المراحل
from stage1_data_preparation import DataPreparation, main as stage1_main
from stage2_technical_indicators import process_all_timeframes as stage2_main
from stage3_ml_models import train_all_models as stage3_main
from stage4_trading_bot import backtest_strategy


def print_header(title):
    """طباعة رأس جميل"""
    print("\n" + "="*70)
    print(f"{'='*5} {title} {'='*5}")
    print("="*70 + "\n")


def run_complete_pipeline():
    """
    تشغيل المشروع الكامل من البداية إلى النهاية
    """
    
    start_time = datetime.now()
    
    print("\n" + "🚀"*35)
    print("="*70)
    print(" "*15 + "Saudi Stock Trading Bot")
    print(" "*15 + "مشروع روبوت التداول الآلي")
    print("="*70)
    print("🚀"*35 + "\n")
    
    print("📋 سيتم تنفيذ المراحل التالية:")
    print("   1️⃣  تحضير البيانات وتحويلها إلى Time Frames")
    print("   2️⃣  حساب المؤشرات الفنية")
    print("   3️⃣  تدريب نماذج Machine Learning")
    print("   4️⃣  اختبار استراتيجيات التداول (Backtesting)")
    
    input("\n⏸️  اضغط Enter للبدء...")
    
    try:
        # ==================== المرحلة 1 ====================
        print_header("المرحلة 1: تحضير البيانات")
        
        prep = stage1_main()
        
        print("\n✅ المرحلة 1 مكتملة!")
        input("\n⏸️  اضغط Enter للمتابعة إلى المرحلة 2...")
        
        # ==================== المرحلة 2 ====================
        print_header("المرحلة 2: حساب المؤشرات الفنية")
        
        stage2_main()
        
        print("\n✅ المرحلة 2 مكتملة!")
        input("\n⏸️  اضغط Enter للمتابعة إلى المرحلة 3...")
        
        # ==================== المرحلة 3 ====================
        print_header("المرحلة 3: تدريب نماذج ML")
        
        results = stage3_main()
        
        print("\n✅ المرحلة 3 مكتملة!")
        input("\n⏸️  اضغط Enter للمتابعة إلى المرحلة 4...")
        
        # ==================== المرحلة 4 ====================
        print_header("المرحلة 4: Backtesting")
        
        print("\n🔄 اختبار Short-term Strategy...")
        bot_short = backtest_strategy(strategy_type='short')
        
        print("\n" + "-"*70 + "\n")
        
        print("🔄 اختبار Long-term Strategy...")
        bot_long = backtest_strategy(strategy_type='long')
        
        print("\n✅ المرحلة 4 مكتملة!")
        
        # ==================== النتيجة النهائية ====================
        end_time = datetime.now()
        duration = end_time - start_time
        
        print("\n" + "🎉"*35)
        print("="*70)
        print(" "*20 + "تم الانتهاء بنجاح!")
        print("="*70)
        print(f"\n⏱️  الوقت المستغرق: {duration}")
        print("\n📁 الملفات المحفوظة:")
        print("   • /home/claude/data/ - البيانات المحولة")
        print("   • /home/claude/data_with_indicators/ - البيانات مع المؤشرات")
        print("   • /home/claude/models/ - نماذج ML المدربة")
        print("\n" + "🎉"*35 + "\n")
        
        return True
        
    except Exception as e:
        print(f"\n❌ حدث خطأ: {str(e)}")
        import traceback
        traceback.print_exc()
        return False


def run_quick_demo():
    """
    نسخة سريعة للاختبار (بدون المرحلة 1 والمرحلة 2 إذا كانت البيانات موجودة)
    """
    
    print("\n" + "🚀"*35)
    print("="*70)
    print(" "*20 + "نسخة تجريبية سريعة")
    print("="*70)
    print("🚀"*35 + "\n")
    
    # التحقق من وجود البيانات الجاهزة
    if os.path.exists('/home/claude/data_with_indicators'):
        print("✅ تم العثور على بيانات جاهزة، سيتم تخطي المرحلتين 1 و 2")
        
        print_header("المرحلة 3: تدريب نماذج ML")
        results = stage3_main()
        
        print_header("المرحلة 4: Backtesting")
        bot_short = backtest_strategy(strategy_type='short')
        bot_long = backtest_strategy(strategy_type='long')
        
    else:
        print("⚠️ لم يتم العثور على بيانات جاهزة")
        print("   يرجى تشغيل run_complete_pipeline() أولاً")
        return False
    
    return True


def main():
    """
    القائمة الرئيسية
    """
    
    print("\n" + "="*70)
    print("📊 مشروع روبوت التداول الآلي - السوق السعودي")
    print("="*70)
    print("\nاختر أحد الخيارات:")
    print("   1. تشغيل المشروع الكامل (جميع المراحل)")
    print("   2. نسخة تجريبية سريعة (المراحل 3 و 4 فقط)")
    print("   3. تشغيل مرحلة محددة")
    print("   0. خروج")
    
    choice = input("\nالخيار: ").strip()
    
    if choice == '1':
        run_complete_pipeline()
    
    elif choice == '2':
        run_quick_demo()
    
    elif choice == '3':
        print("\nاختر المرحلة:")
        print("   1. تحضير البيانات")
        print("   2. المؤشرات الفنية")
        print("   3. تدريب النماذج")
        print("   4. Backtesting")
        
        stage = input("\nالمرحلة: ").strip()
        
        if stage == '1':
            stage1_main()
        elif stage == '2':
            stage2_main()
        elif stage == '3':
            stage3_main()
        elif stage == '4':
            print("\nاختر الاستراتيجية:")
            print("   1. Short-term")
            print("   2. Long-term")
            print("   3. كلاهما")
            
            strategy = input("\nالاستراتيجية: ").strip()
            
            if strategy == '1':
                backtest_strategy(strategy_type='short')
            elif strategy == '2':
                backtest_strategy(strategy_type='long')
            elif strategy == '3':
                backtest_strategy(strategy_type='short')
                backtest_strategy(strategy_type='long')
    
    elif choice == '0':
        print("\n👋 مع السلامة!")
        return
    
    else:
        print("\n⚠️ خيار غير صحيح")


if __name__ == "__main__":
    # لتشغيل المشروع الكامل مباشرة، قم بإلغاء التعليق على السطر التالي:
    run_complete_pipeline()
    
    # أو استخدم القائمة التفاعلية:
    main()

"""
ملف التكوين - إعدادات المشروع
=============================

يمكنك تعديل هذه الإعدادات حسب احتياجاتك
"""

# ==================== إعدادات البيانات ====================

DATA_CONFIG = {
    # مسار البيانات الخام
    'upload_dir': '/mnt/user-data/uploads',
    
    # مسار حفظ البيانات المعالجة
    'output_dir': '/home/claude/data',
    
    # مسار حفظ البيانات مع المؤشرات
    'indicators_dir': '/home/claude/data_with_indicators',
    
    # مسار حفظ النماذج
    'models_dir': '/home/claude/models',
}

# ==================== Time Frames ====================

TIMEFRAMES = {
    'short_term': ['1min', '5min', '15min'],
    'long_term': ['30min', '1hour', '4hour']
}

# رموز pandas للـ resampling
TIMEFRAME_CODES = {
    '1min': '1min',    # تم تعديلها من '1T'
    '5min': '5min',
    '15min': '15min',
    '30min': '30min',
    '1hour': '1H',
    '4hour': '4H'
}

# ==================== إعدادات المؤشرات الفنية ====================

INDICATORS_CONFIG = {
    # Moving Averages
    'sma_periods': {
        'short_term': [7, 20, 50],
        'long_term': [20, 50, 200]
    },
    
    'ema_periods': {
        'short_term': [7, 20, 50],
        'long_term': [20, 50, 200]
    },
    
    # RSI
    'rsi_period': 14,
    
    # MACD
    'macd': {
        'fast': 12,
        'slow': 26,
        'signal': 9
    },
    
    # Bollinger Bands
    'bollinger_bands': {
        'period': 20,
        'std_dev': 2
    },
    
    # ATR
    'atr_period': 14,
    
    # Stochastic
    'stochastic': {
        'k_period': 14,
        'd_period': 3
    },
    
    # Volume
    'volume_sma_period': 20,
}

# ==================== إعدادات ML ====================

ML_CONFIG = {
    # نسبة بيانات الاختبار
    'test_size': 0.2,
    
    # أفق التوقع (عدد الفترات)
    'prediction_horizon': {
        'short_term': 1,   # توقع الشمعة التالية
        'long_term': 1
    },
    
    # Random Forest
    'random_forest': {
        'n_estimators': 100,
        'max_depth': 20,
        'min_samples_split': 10,
        'min_samples_leaf': 5,
        'random_state': 42,
        'n_jobs': -1
    },
    
    # Gradient Boosting
    'gradient_boosting': {
        'n_estimators': 100,
        'max_depth': 5,
        'learning_rate': 0.1,
        'random_state': 42
    },
    
    # النموذج المفضل
    'preferred_model': 'random_forest'  # or 'gradient_boosting'
}

# ==================== إعدادات التداول ====================

TRADING_CONFIG = {
    # رأس المال الابتدائي
    'initial_capital': 100000,  # 100,000 ريال
    
    # إدارة المخاطر
    'risk_management': {
        'risk_per_trade': 0.02,      # 2% من رأس المال لكل صفقة
        'stop_loss_pct': 0.02,        # 2% stop loss
        'take_profit_pct': 0.04,      # 4% take profit
        'max_open_positions': 5,      # أقصى عدد صفقات مفتوحة
    },
    
    # إعدادات استراتيجية Short-term
    'short_term_strategy': {
        'timeframes': ['5min', '15min'],
        'min_signal_strength': 0.5,   # الحد الأدنى لقوة الإشارة (%)
        'require_confirmation': True,  # يتطلب تأكيد من timeframe آخر
    },
    
    # إعدادات استراتيجية Long-term
    'long_term_strategy': {
        'timeframes': ['1hour', '4hour'],
        'min_signal_strength': 1.0,   # الحد الأدنى لقوة الإشارة (%)
        'require_confirmation': True,
    },
    
    # Multi-Timeframe Analysis
    'multi_timeframe': {
        'use_higher_tf_filter': True,  # استخدم timeframe أعلى كفلتر
        'higher_tf_weight': 0.6,       # وزن الـ timeframe الأعلى
        'lower_tf_weight': 0.4,        # وزن الـ timeframe الأقل
    }
}

# ==================== إعدادات Backtesting ====================

BACKTEST_CONFIG = {
    # عدد الأسهم للاختبار
    'num_stocks_to_test': 1,  # للاختبار السريع، استخدم سهم واحد
    
    # طول فترة الاختبار
    'test_length': 100,  # عدد الشموع للاختبار
    
    # عرض تفاصيل الصفقات
    'show_trade_details': True,
    
    # حفظ النتائج
    'save_results': True,
    'results_dir': '/home/claude/backtest_results',
}

# ==================== إعدادات التقارير ====================

REPORTING_CONFIG = {
    # عرض الرسوم البيانية
    'show_charts': False,  # اجعلها True لعرض الرسوم
    
    # حفظ الرسوم البيانية
    'save_charts': True,
    'charts_dir': '/home/claude/charts',
    
    # مستوى التفاصيل
    'verbosity': 'normal',  # 'minimal', 'normal', 'detailed'
}

# ==================== إعدادات متقدمة ====================

ADVANCED_CONFIG = {
    # استخدام التوازي في المعالجة
    'use_multiprocessing': False,  # تجريبي
    
    # حجم الدفعة للمعالجة
    'batch_size': 50,
    
    # حفظ نقاط التفتيش
    'save_checkpoints': True,
    'checkpoint_dir': '/home/claude/checkpoints',
    
    # مستوى التحذيرات
    'warnings': 'ignore',  # 'ignore', 'default', 'error'
}

# ==================== الدوال المساعدة ====================

def get_config(section):
    """
    الحصول على إعدادات قسم معين
    
    Parameters:
    -----------
    section : str
        اسم القسم ('data', 'ml', 'trading', etc.)
    """
    configs = {
        'data': DATA_CONFIG,
        'timeframes': TIMEFRAMES,
        'indicators': INDICATORS_CONFIG,
        'ml': ML_CONFIG,
        'trading': TRADING_CONFIG,
        'backtest': BACKTEST_CONFIG,
        'reporting': REPORTING_CONFIG,
        'advanced': ADVANCED_CONFIG,
    }
    
    return configs.get(section.lower())


def update_config(section, key, value):
    """
    تحديث إعداد معين
    
    Parameters:
    -----------
    section : str
        اسم القسم
    key : str
        اسم الإعداد
    value : any
        القيمة الجديدة
    """
    config = get_config(section)
    if config is not None and key in config:
        config[key] = value
        print(f"✅ تم تحديث {section}.{key} = {value}")
        return True
    else:
        print(f"⚠️ لم يتم العثور على {section}.{key}")
        return False


def print_config(section=None):
    """
    طباعة الإعدادات
    
    Parameters:
    -----------
    section : str, optional
        اسم قسم معين، أو None لطباعة جميع الإعدادات
    """
    if section:
        config = get_config(section)
        if config:
            print(f"\n{'='*60}")
            print(f"إعدادات {section.upper()}")
            print(f"{'='*60}")
            for key, value in config.items():
                print(f"{key}: {value}")
        else:
            print(f"⚠️ القسم '{section}' غير موجود")
    else:
        # طباعة جميع الإعدادات
        print("\n" + "="*60)
        print("جميع إعدادات المشروع")
        print("="*60)
        
        print_config('data')
        print_config('ml')
        print_config('trading')
        print_config('backtest')


# ==================== أمثلة الاستخدام ====================

if __name__ == "__main__":
    # عرض الإعدادات
    print_config('trading')
    
    # تحديث إعداد
    update_config('trading', 'initial_capital', 200000)
    
    # الحصول على إعداد
    ml_config = get_config('ml')
    print(f"\nTest size: {ml_config['test_size']}")

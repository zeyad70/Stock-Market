import pandas as pd
import numpy as np
import os

class TechnicalIndicators:
    """
    كلاس لحساب المؤشرات الفنية - نسخة مطورة ومتوافقة مع نظام التشغيل
    """
    
    def __init__(self):
        self.data = None
    
    def load_data(self, filepath):
        """تحميل البيانات مع التأكد من وجود الأعمدة المطلوبة"""
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"⚠️ الملف غير موجود في المسار: {filepath}")
            
        self.data = pd.read_csv(filepath)
        
        # التأكد من عمود التاريخ
        if 'datetime' in self.data.columns:
            self.data['datetime'] = pd.to_datetime(self.data['datetime'])
        
        # إذا لم يوجد stock_id (أحياناً في ملفات الدمج البسيطة)، نقوم بإنشائه كقيمة افتراضية
        if 'stock_id' not in self.data.columns:
            self.data['stock_id'] = 'TASI_STOCK'
            
        return self.data
    
    # ==================== Moving Averages ====================
    def add_sma(self, periods=[7, 20, 50, 200]):
        for period in periods:
            self.data[f'SMA_{period}'] = self.data.groupby('stock_id')['close'].transform(
                lambda x: x.rolling(window=period, min_periods=1).mean()
            )
        return self.data
    
    def add_ema(self, periods=[7, 20, 50, 200]):
        for period in periods:
            self.data[f'EMA_{period}'] = self.data.groupby('stock_id')['close'].transform(
                lambda x: x.ewm(span=period, adjust=False).mean()
            )
        return self.data
    
    # ==================== RSI ====================
    def calculate_rsi(self, period=14):
        def rsi_calc(prices):
            delta = prices.diff()
            gain = (delta.where(delta > 0, 0)).rolling(window=period, min_periods=1).mean()
            loss = (-delta.where(delta < 0, 0)).rolling(window=period, min_periods=1).mean()
            rs = gain / loss
            return 100 - (100 / (1 + rs))
        
        self.data['RSI'] = self.data.groupby('stock_id')['close'].transform(rsi_calc)
        return self.data
    
    # ==================== MACD ====================
    def calculate_macd(self, fast=12, slow=26, signal=9):
        def macd_calc(prices):
            ema_fast = prices.ewm(span=fast, adjust=False).mean()
            ema_slow = prices.ewm(span=slow, adjust=False).mean()
            macd_line = ema_fast - ema_slow
            signal_line = macd_line.ewm(span=signal, adjust=False).mean()
            return macd_line, signal_line, macd_line - signal_line
        
        grouped = self.data.groupby('stock_id')['close']
        self.data['MACD'] = grouped.transform(lambda x: macd_calc(x)[0])
        self.data['MACD_Signal'] = grouped.transform(lambda x: macd_calc(x)[1])
        self.data['MACD_Histogram'] = grouped.transform(lambda x: macd_calc(x)[2])
        return self.data

    # ==================== Bollinger Bands ====================
    def calculate_bollinger_bands(self, period=20, std_dev=2):
        def bb_calc(prices):
            sma = prices.rolling(window=period, min_periods=1).mean()
            std = prices.rolling(window=period, min_periods=1).std()
            return sma, sma + (std * std_dev), sma - (std * std_dev)
        
        grouped = self.data.groupby('stock_id')['close']
        self.data['BB_Middle'] = grouped.transform(lambda x: bb_calc(x)[0])
        self.data['BB_Upper'] = grouped.transform(lambda x: bb_calc(x)[1])
        self.data['BB_Lower'] = grouped.transform(lambda x: bb_calc(x)[2])
        self.data['BB_Width'] = (self.data['BB_Upper'] - self.data['BB_Lower']) / self.data['BB_Middle']
        return self.data

    # ==================== ATR ====================
    def calculate_atr(self, period=14):
        def atr_calc(group):
            high, low, close = group['high'], group['low'], group['close'].shift(1)
            tr = pd.concat([high - low, abs(high - close), abs(low - close)], axis=1).max(axis=1)
            return tr.rolling(window=period, min_periods=1).mean()
        
        self.data['ATR'] = self.data.groupby('stock_id', group_keys=False).apply(atr_calc).values
        return self.data

    # ==================== Stochastic & Volume & Trend ====================
    def calculate_stochastic(self, k_period=14, d_period=3):
        def stoch_calc(group):
            low_roll = group['low'].rolling(window=k_period, min_periods=1).min()
            high_roll = group['high'].rolling(window=k_period, min_periods=1).max()
            k = 100 * (group['close'] - low_roll) / (high_roll - low_roll)
            return k, k.rolling(window=d_period, min_periods=1).mean()
        
        res = self.data.groupby('stock_id', group_keys=False).apply(lambda x: pd.DataFrame({'K': stoch_calc(x)[0], 'D': stoch_calc(x)[1]}))
        self.data['Stoch_K'], self.data['Stoch_D'] = res['K'].values, res['D'].values
        return self.data

    def calculate_volume_indicators(self):
        self.data['Volume_SMA_20'] = self.data.groupby('stock_id')['volume'].transform(lambda x: x.rolling(window=20, min_periods=1).mean())
        self.data['Volume_Ratio'] = self.data['volume'] / self.data['Volume_SMA_20']
        self.data['OBV'] = self.data.groupby('stock_id', group_keys=False).apply(lambda x: (np.sign(x['close'].diff()) * x['volume']).fillna(0).cumsum()).values
        return self.data

    def calculate_price_action(self):
        self.data['Price_Change'] = self.data.groupby('stock_id')['close'].transform(lambda x: x.pct_change())
        self.data['Momentum_5'] = self.data.groupby('stock_id')['close'].transform(lambda x: x.diff(5))
        return self.data

    def calculate_all_indicators(self, timeframe_type='short'):
        print(f"🔄 حساب المؤشرات للـ {timeframe_type}-term...")
        if timeframe_type == 'short':
            self.add_sma(periods=[7, 20, 50])
            self.add_ema(periods=[7, 20, 50])
            self.calculate_stochastic()
        else:
            self.add_sma(periods=[20, 50, 200])
            self.add_ema(periods=[20, 50, 200])
            
        self.calculate_rsi()
        self.calculate_macd()
        self.calculate_bollinger_bands()
        self.calculate_atr()
        self.calculate_volume_indicators()
        self.calculate_price_action()
        return self.data

    def save_data(self, output_path):
        self.data.to_csv(output_path, index=False)
        print(f"💾 تم حفظ البيانات: {output_path}")

# ==================== دالة التشغيل الرئيسية المصلحة ====================
def process_all_timeframes():
    print("🚀 المرحلة 2: حساب المؤشرات الفنية")
    
    # --- إصلاح المسارات تلقائياً ---
    base_dir = os.getcwd() # المجلد الحالي للمشروع
    data_dir = os.path.join(base_dir, 'data')
    output_dir = os.path.join(base_dir, 'data_with_indicators')
    
    os.makedirs(output_dir, exist_ok=True)
    
    timeframes = {
        'short': ['1min', '5min', '15min'],
        'long': ['30min', '1hour', '4hour']
    }
    
    for tf_type, tf_list in timeframes.items():
        for tf in tf_list:
            input_path = os.path.join(data_dir, f'data_{tf}.csv')
            output_path = os.path.join(output_dir, f'data_{tf}_indicators.csv')
            
            if os.path.exists(input_path):
                print(f"\n⏰ معالجة {tf}...")
                ti = TechnicalIndicators()
                ti.load_data(input_path)
                ti.calculate_all_indicators(timeframe_type=tf_type)
                ti.save_data(output_path)
            else:
                print(f"⚠️ تخطي {tf}: الملف غير موجود في {input_path}")

    print("\n🎉 تم الانتهاء من المرحلة 2 بنجاح!")

if __name__ == "__main__":
    process_all_timeframes()
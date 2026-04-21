"""
المرحلة 3: بناء نماذج Machine Learning للتوقع
===========================================
- Feature Engineering
- نموذج للـ Short-term Trading
- نموذج للـ Long-term Trading
- Training & Evaluation
- Model Saving
"""

import pandas as pd
import numpy as np
import os
import pickle
from sklearn.model_selection import train_test_split, TimeSeriesSplit
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import warnings
warnings.filterwarnings('ignore')


class MLPredictor:
    """
    كلاس لبناء نماذج التوقع
    """
    
    def __init__(self, timeframe_type='short'):
        self.timeframe_type = timeframe_type
        self.data = None
        self.model = None
        self.scaler = StandardScaler()
        self.feature_columns = []
        
    def load_data(self, filepath):
        """تحميل البيانات"""
        print(f"📂 تحميل البيانات من: {filepath}")
        self.data = pd.read_csv(filepath)
        self.data['datetime'] = pd.to_datetime(self.data['datetime'])
        print(f"✅ تم تحميل {len(self.data):,} صف")
        return self.data
    
    def prepare_features(self):
        """
        تجهيز الـ Features للنموذج
        """
        print("\n🔧 تجهيز Features...")
        
        # إزالة الصفوف التي بها NaN
        initial_len = len(self.data)
        self.data = self.data.dropna()
        print(f"   تم حذف {initial_len - len(self.data):,} صف يحتوي على NaN")
        
        # اختيار Features حسب نوع الـ timeframe
        if self.timeframe_type == 'short':
            self.feature_columns = [
                # Moving Averages
                'SMA_7', 'SMA_20', 'SMA_50',
                'EMA_7', 'EMA_20', 'EMA_50',
                
                # Momentum Indicators
                'RSI', 'MACD', 'MACD_Signal', 'MACD_Histogram',
                'Stoch_K', 'Stoch_D',
                
                # Volatility
                'BB_Width', 'ATR',
                
                # Volume
                'Volume_Ratio', 'OBV',
                
                # Price Action
                'Price_Change', 'Momentum_5',
                
                # OHLC
                'open', 'high', 'low', 'volume'
            ]
        else:  # long
            self.feature_columns = [
                # Moving Averages
                'SMA_20', 'SMA_50', 'SMA_200',
                'EMA_20', 'EMA_50', 'EMA_200',
                
                # Momentum
                'RSI', 'MACD', 'MACD_Signal',
                
                # Trend
                'ADX', 'Plus_DI', 'Minus_DI',
                
                # Volatility
                'BB_Width', 'ATR',
                
                # Volume
                'Volume_Ratio', 'OBV',
                
                # Price Action
                'Price_Change', 'Momentum_5',
                
                # OHLC
                'open', 'high', 'low', 'volume'
            ]
        
        # التأكد من وجود جميع الأعمدة
        available_features = [col for col in self.feature_columns if col in self.data.columns]
        self.feature_columns = available_features
        
        print(f"✅ تم اختيار {len(self.feature_columns)} feature")
        
        return self.data
    
    def create_target(self, prediction_horizon=1):
        """
        إنشاء الـ Target (السعر المستقبلي)
        
        Parameters:
        -----------
        prediction_horizon : int
            عدد الفترات للتوقع (1 = الشمعة التالية)
        """
        print(f"\n🎯 إنشاء Target (توقع {prediction_horizon} فترة مستقبلية)...")
        
        # التوقع: السعر في الفترة القادمة
        self.data['target'] = self.data.groupby('stock_id')['close'].shift(-prediction_horizon)
        
        # حذف الصفوف التي ليس لها target
        self.data = self.data.dropna(subset=['target'])
        
        print(f"✅ تم إنشاء {len(self.data):,} عينة تدريب")
        
        return self.data
    
    def split_data(self, test_size=0.2):
        """
        تقسيم البيانات إلى تدريب واختبار
        """
        print(f"\n✂️ تقسيم البيانات (test_size={test_size})...")
        
        # استخراج Features و Target
        X = self.data[self.feature_columns]
        y = self.data['target']
        
        # Time Series Split (احترام الترتيب الزمني)
        # نستخدم آخر 20% من البيانات للاختبار
        split_idx = int(len(X) * (1 - test_size))
        
        X_train = X.iloc[:split_idx]
        X_test = X.iloc[split_idx:]
        y_train = y.iloc[:split_idx]
        y_test = y.iloc[split_idx:]
        
        print(f"   📊 بيانات التدريب: {len(X_train):,} عينة")
        print(f"   📊 بيانات الاختبار: {len(X_test):,} عينة")
        
        return X_train, X_test, y_train, y_test
    
    def train_model(self, X_train, y_train, model_type='random_forest'):
        """
        تدريب النموذج
        """
        print(f"\n🤖 تدريب نموذج {model_type}...")
        
        # Scaling
        X_train_scaled = self.scaler.fit_transform(X_train)
        
        # اختيار النموذج
        if model_type == 'random_forest':
            self.model = RandomForestRegressor(
                n_estimators=100,
                max_depth=20,
                min_samples_split=10,
                min_samples_leaf=5,
                random_state=42,
                n_jobs=-1
            )
        elif model_type == 'gradient_boosting':
            self.model = GradientBoostingRegressor(
                n_estimators=100,
                max_depth=5,
                learning_rate=0.1,
                random_state=42
            )
        
        # التدريب
        self.model.fit(X_train_scaled, y_train)
        
        print("✅ تم التدريب بنجاح")
        
        return self.model
    
    def evaluate_model(self, X_test, y_test):
        """
        تقييم النموذج
        """
        print("\n📊 تقييم النموذج...")
        
        # Scaling
        X_test_scaled = self.scaler.transform(X_test)
        
        # التوقع
        y_pred = self.model.predict(X_test_scaled)
        
        # حساب المقاييس
        mse = mean_squared_error(y_test, y_pred)
        rmse = np.sqrt(mse)
        mae = mean_absolute_error(y_test, y_pred)
        r2 = r2_score(y_test, y_pred)
        
        # حساب دقة الاتجاه (هل توقع الصعود/الهبوط صحيح؟)
        actual_direction = np.sign(y_test.values - X_test['close'].values)
        predicted_direction = np.sign(y_pred - X_test['close'].values)
        direction_accuracy = np.mean(actual_direction == predicted_direction) * 100
        
        print("\n" + "="*70)
        print("📈 نتائج التقييم:")
        print("="*70)
        print(f"   RMSE: {rmse:.4f}")
        print(f"   MAE: {mae:.4f}")
        print(f"   R² Score: {r2:.4f}")
        print(f"   دقة التوقع بالاتجاه: {direction_accuracy:.2f}%")
        print("="*70)
        
        metrics = {
            'rmse': rmse,
            'mae': mae,
            'r2': r2,
            'direction_accuracy': direction_accuracy
        }
        
        return metrics, y_pred
    
    def get_feature_importance(self):
        """
        عرض أهمية الـ Features
        """
        if hasattr(self.model, 'feature_importances_'):
            importance = pd.DataFrame({
                'feature': self.feature_columns,
                'importance': self.model.feature_importances_
            }).sort_values('importance', ascending=False)
            
            print("\n" + "="*70)
            print("🔝 أهم 10 Features:")
            print("="*70)
            print(importance.head(10).to_string(index=False))
            
            return importance
        else:
            print("⚠️ النموذج لا يدعم feature importance")
            return None
    
    def save_model(self, output_dir, timeframe):
        """
        حفظ النموذج والـ Scaler
        """
        os.makedirs(output_dir, exist_ok=True)
        
        # حفظ النموذج
        model_path = os.path.join(output_dir, f'model_{timeframe}.pkl')
        with open(model_path, 'wb') as f:
            pickle.dump(self.model, f)
        
        # حفظ الـ Scaler
        scaler_path = os.path.join(output_dir, f'scaler_{timeframe}.pkl')
        with open(scaler_path, 'wb') as f:
            pickle.dump(self.scaler, f)
        
        # حفظ feature columns
        features_path = os.path.join(output_dir, f'features_{timeframe}.pkl')
        with open(features_path, 'wb') as f:
            pickle.dump(self.feature_columns, f)
        
        print(f"\n💾 تم حفظ النموذج: {model_path}")
        
        return model_path


def train_all_models():
    """
    تدريب نماذج لجميع الـ Time Frames
    """
    
    print("="*70)
    print("🚀 المرحلة 3: بناء نماذج ML")
    print("="*70)
    
    data_dir = '/home/claude/data_with_indicators'
    models_dir = '/home/claude/models'
    
    timeframes_config = {
        'short': {
            'timeframes': ['5min', '15min'],  # نختار timeframes معينة للتدريب
            'prediction_horizon': 1  # توقع الشمعة التالية
        },
        'long': {
            'timeframes': ['1hour', '4hour'],
            'prediction_horizon': 1
        }
    }
    
    all_results = {}
    
    for tf_type, config in timeframes_config.items():
        print(f"\n{'='*70}")
        print(f"📊 تدريب نماذج {tf_type.upper()}-TERM")
        print(f"{'='*70}")
        
        for tf in config['timeframes']:
            print(f"\n{'='*70}")
            print(f"⏰ Timeframe: {tf}")
            print(f"{'='*70}")
            
            # تحميل البيانات
            input_path = os.path.join(data_dir, f'data_{tf}_indicators.csv')
            
            if not os.path.exists(input_path):
                print(f"⚠️ الملف غير موجود: {input_path}")
                continue
            
            # إنشاء وتدريب النموذج
            predictor = MLPredictor(timeframe_type=tf_type)
            predictor.load_data(input_path)
            predictor.prepare_features()
            predictor.create_target(prediction_horizon=config['prediction_horizon'])
            
            X_train, X_test, y_train, y_test = predictor.split_data(test_size=0.2)
            
            predictor.train_model(X_train, y_train, model_type='random_forest')
            
            metrics, predictions = predictor.evaluate_model(X_test, y_test)
            
            predictor.get_feature_importance()
            
            predictor.save_model(models_dir, tf)
            
            all_results[tf] = metrics
    
    # عرض ملخص النتائج
    print("\n" + "="*70)
    print("📊 ملخص نتائج جميع النماذج")
    print("="*70)
    
    results_df = pd.DataFrame(all_results).T
    print(results_df.to_string())
    
    print("\n🎉 تم الانتهاء من المرحلة 3!")
    
    return all_results


if __name__ == "__main__":
    results = train_all_models()

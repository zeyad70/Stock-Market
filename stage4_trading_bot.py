"""
المرحلة 4: Trading Bot مع Multi-Timeframe Analysis
================================================
- استراتيجيات تداول متعددة
- Multi-Timeframe Analysis
- إدارة المخاطر
- Backtesting
- Signal Generation
"""

import pandas as pd
import numpy as np
import pickle
import os
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')


class TradingBot:
    """
    روبوت التداول الآلي
    """
    
    def __init__(self, strategy_type='short', initial_capital=100000):
        """
        Parameters:
        -----------
        strategy_type : str
            'short' or 'long'
        initial_capital : float
            رأس المال الابتدائي
        """
        self.strategy_type = strategy_type
        self.initial_capital = initial_capital
        self.capital = initial_capital
        self.positions = {}  # {stock_id: {'quantity': x, 'entry_price': y, 'entry_time': z}}
        self.trades_history = []
        self.models = {}
        self.scalers = {}
        self.feature_columns = {}
        
    def load_models(self, models_dir, timeframe):
        """تحميل نماذج ML"""
        print(f"🤖 تحميل نموذج {timeframe}...")
        
        model_path = os.path.join(models_dir, f'model_{timeframe}.pkl')
        scaler_path = os.path.join(models_dir, f'scaler_{timeframe}.pkl')
        features_path = os.path.join(models_dir, f'features_{timeframe}.pkl')
        
        with open(model_path, 'rb') as f:
            self.models[timeframe] = pickle.load(f)
        
        with open(scaler_path, 'rb') as f:
            self.scalers[timeframe] = pickle.load(f)
        
        with open(features_path, 'rb') as f:
            self.feature_columns[timeframe] = pickle.load(f)
        
        print(f"✅ تم تحميل النموذج")
    
    def predict_price(self, data_row, timeframe):
        """
        توقع السعر المستقبلي
        """
        # استخراج Features
        features = data_row[self.feature_columns[timeframe]].values.reshape(1, -1)
        
        # Scaling
        features_scaled = self.scalers[timeframe].transform(features)
        
        # التوقع
        predicted_price = self.models[timeframe].predict(features_scaled)[0]
        
        return predicted_price
    
    def multi_timeframe_analysis(self, stock_data_dict):
        """
        تحليل متعدد الأطر الزمنية
        
        Parameters:
        -----------
        stock_data_dict : dict
            {timeframe: latest_data_row}
        
        Returns:
        --------
        dict : نتائج التحليل
        """
        
        analysis = {
            'trend': None,
            'strength': 0,
            'signals': {}
        }
        
        # تحليل كل timeframe
        for tf, data in stock_data_dict.items():
            if tf not in self.models:
                continue
            
            # التوقع
            predicted_price = self.predict_price(data, tf)
            current_price = data['close']
            
            # حساب التغير المتوقع
            price_change_pct = ((predicted_price - current_price) / current_price) * 100
            
            # تحديد الإشارة
            if price_change_pct > 0.5:
                signal = 'BUY'
            elif price_change_pct < -0.5:
                signal = 'SELL'
            else:
                signal = 'HOLD'
            
            analysis['signals'][tf] = {
                'signal': signal,
                'predicted_price': predicted_price,
                'current_price': current_price,
                'change_pct': price_change_pct
            }
        
        # تحديد الاتجاه العام (من أطول timeframe)
        if self.strategy_type == 'long':
            # استخدم 4hour للاتجاه العام
            if '4hour' in analysis['signals']:
                main_signal = analysis['signals']['4hour']
                analysis['trend'] = main_signal['signal']
                analysis['strength'] = abs(main_signal['change_pct'])
        else:
            # استخدم 15min للاتجاه العام
            if '15min' in analysis['signals']:
                main_signal = analysis['signals']['15min']
                analysis['trend'] = main_signal['signal']
                analysis['strength'] = abs(main_signal['change_pct'])
        
        return analysis
    
    def calculate_position_size(self, entry_price, stop_loss_pct=0.02, risk_per_trade=0.02):
        """
        حساب حجم الصفقة بناءً على إدارة المخاطر
        
        Parameters:
        -----------
        entry_price : float
            سعر الدخول
        stop_loss_pct : float
            نسبة وقف الخسارة (مثلاً 2% = 0.02)
        risk_per_trade : float
            نسبة المخاطرة من رأس المال (مثلاً 2% = 0.02)
        """
        # المبلغ المخاطر به
        risk_amount = self.capital * risk_per_trade
        
        # حساب عدد الأسهم
        quantity = int(risk_amount / (entry_price * stop_loss_pct))
        
        return max(1, quantity)  # على الأقل سهم واحد
    
    def generate_signal(self, stock_id, stock_data_dict, current_datetime):
        """
        توليد إشارة تداول
        
        Returns:
        --------
        dict : {'action': 'BUY'/'SELL'/'HOLD', 'reason': str, 'analysis': dict}
        """
        
        # Multi-Timeframe Analysis
        analysis = self.multi_timeframe_analysis(stock_data_dict)
        
        # قواعد التداول
        signal = {
            'action': 'HOLD',
            'reason': 'No clear signal',
            'analysis': analysis,
            'datetime': current_datetime
        }
        
        # الاستراتيجية الأساسية: اتبع الاتجاه من الـ timeframe الأطول
        if self.strategy_type == 'short':
            # Short-term: ابحث عن إشارات قوية على 15min و 5min
            signals_15 = analysis['signals'].get('15min', {})
            signals_5 = analysis['signals'].get('5min', {})
            
            # شروط الشراء
            if (signals_15.get('signal') == 'BUY' and 
                signals_5.get('signal') == 'BUY' and
                stock_id not in self.positions):
                
                signal['action'] = 'BUY'
                signal['reason'] = 'Strong buy signal on 15min and 5min'
            
            # شروط البيع
            elif (signals_15.get('signal') == 'SELL' or 
                  signals_5.get('signal') == 'SELL') and stock_id in self.positions:
                
                signal['action'] = 'SELL'
                signal['reason'] = 'Sell signal detected'
        
        else:  # long-term
            # Long-term: ابحث عن اتجاهات قوية على 4hour
            signals_4h = analysis['signals'].get('4hour', {})
            signals_1h = analysis['signals'].get('1hour', {})
            
            # شروط الشراء
            if (signals_4h.get('signal') == 'BUY' and 
                signals_1h.get('signal') == 'BUY' and
                stock_id not in self.positions and
                analysis['strength'] > 1.0):  # قوة الإشارة أكثر من 1%
                
                signal['action'] = 'BUY'
                signal['reason'] = 'Strong uptrend on 4hour and 1hour'
            
            # شروط البيع
            elif (signals_4h.get('signal') == 'SELL' or 
                  signals_1h.get('signal') == 'SELL') and stock_id in self.positions:
                
                signal['action'] = 'SELL'
                signal['reason'] = 'Downtrend detected'
        
        return signal
    
    def execute_trade(self, stock_id, stock_name, action, price, quantity, datetime):
        """
        تنفيذ صفقة
        """
        
        if action == 'BUY':
            # التحقق من توفر رأس المال
            cost = price * quantity
            
            if cost <= self.capital:
                # فتح صفقة
                self.positions[stock_id] = {
                    'stock_name': stock_name,
                    'quantity': quantity,
                    'entry_price': price,
                    'entry_time': datetime
                }
                
                self.capital -= cost
                
                trade = {
                    'datetime': datetime,
                    'stock_id': stock_id,
                    'stock_name': stock_name,
                    'action': 'BUY',
                    'quantity': quantity,
                    'price': price,
                    'cost': cost,
                    'capital_after': self.capital
                }
                
                self.trades_history.append(trade)
                
                return True, trade
            else:
                return False, "رأس المال غير كافٍ"
        
        elif action == 'SELL':
            # التحقق من وجود صفقة مفتوحة
            if stock_id in self.positions:
                position = self.positions[stock_id]
                
                # حساب الربح/الخسارة
                profit = (price - position['entry_price']) * position['quantity']
                profit_pct = ((price - position['entry_price']) / position['entry_price']) * 100
                
                # إغلاق الصفقة
                revenue = price * position['quantity']
                self.capital += revenue
                
                trade = {
                    'datetime': datetime,
                    'stock_id': stock_id,
                    'stock_name': position['stock_name'],
                    'action': 'SELL',
                    'quantity': position['quantity'],
                    'price': price,
                    'entry_price': position['entry_price'],
                    'revenue': revenue,
                    'profit': profit,
                    'profit_pct': profit_pct,
                    'capital_after': self.capital,
                    'holding_period': datetime - position['entry_time']
                }
                
                self.trades_history.append(trade)
                
                # حذف الصفقة من المحفظة
                del self.positions[stock_id]
                
                return True, trade
            else:
                return False, "لا توجد صفقة مفتوحة"
        
        return False, "Action not recognized"
    
    def get_portfolio_value(self, current_prices):
        """
        حساب قيمة المحفظة الحالية
        """
        portfolio_value = self.capital
        
        for stock_id, position in self.positions.items():
            if stock_id in current_prices:
                portfolio_value += current_prices[stock_id] * position['quantity']
        
        return portfolio_value
    
    def get_performance_metrics(self):
        """
        حساب مقاييس الأداء
        """
        if len(self.trades_history) == 0:
            return None
        
        # استخراج الصفقات المغلقة فقط
        closed_trades = [t for t in self.trades_history if t['action'] == 'SELL']
        
        if len(closed_trades) == 0:
            return None
        
        # حساب المقاييس
        total_trades = len(closed_trades)
        winning_trades = len([t for t in closed_trades if t['profit'] > 0])
        losing_trades = len([t for t in closed_trades if t['profit'] < 0])
        
        win_rate = (winning_trades / total_trades) * 100 if total_trades > 0 else 0
        
        total_profit = sum([t['profit'] for t in closed_trades])
        avg_profit = total_profit / total_trades if total_trades > 0 else 0
        
        # أفضل وأسوأ صفقة
        best_trade = max(closed_trades, key=lambda x: x['profit'])
        worst_trade = min(closed_trades, key=lambda x: x['profit'])
        
        # العائد الكلي
        total_return = ((self.capital - self.initial_capital) / self.initial_capital) * 100
        
        metrics = {
            'total_trades': total_trades,
            'winning_trades': winning_trades,
            'losing_trades': losing_trades,
            'win_rate': win_rate,
            'total_profit': total_profit,
            'avg_profit': avg_profit,
            'best_trade': best_trade['profit'],
            'worst_trade': worst_trade['profit'],
            'total_return': total_return,
            'final_capital': self.capital
        }
        
        return metrics
    
    def print_performance_report(self):
        """
        طباعة تقرير الأداء
        """
        metrics = self.get_performance_metrics()
        
        if metrics is None:
            print("⚠️ لا توجد صفقات مغلقة للتقييم")
            return
        
        print("\n" + "="*70)
        print("📊 تقرير أداء روبوت التداول")
        print("="*70)
        print(f"💰 رأس المال الابتدائي: {self.initial_capital:,.2f} ريال")
        print(f"💰 رأس المال النهائي: {metrics['final_capital']:,.2f} ريال")
        print(f"📈 العائد الكلي: {metrics['total_return']:.2f}%")
        print(f"\n📊 إحصائيات الصفقات:")
        print(f"   • إجمالي الصفقات: {metrics['total_trades']}")
        print(f"   • صفقات رابحة: {metrics['winning_trades']}")
        print(f"   • صفقات خاسرة: {metrics['losing_trades']}")
        print(f"   • نسبة النجاح: {metrics['win_rate']:.2f}%")
        print(f"\n💵 الربحية:")
        print(f"   • إجمالي الربح: {metrics['total_profit']:,.2f} ريال")
        print(f"   • متوسط الربح: {metrics['avg_profit']:,.2f} ريال")
        print(f"   • أفضل صفقة: {metrics['best_trade']:,.2f} ريال")
        print(f"   • أسوأ صفقة: {metrics['worst_trade']:,.2f} ريال")
        print("="*70)


def backtest_strategy(strategy_type='short', test_period_days=30):
    """
    اختبار الاستراتيجية على البيانات التاريخية
    """
    
    print("="*70)
    print(f"🚀 المرحلة 4: Backtesting - {strategy_type.upper()}-TERM Strategy")
    print("="*70)
    
    # تحميل البيانات
    data_dir = '/home/claude/data_with_indicators'
    models_dir = '/home/claude/models'
    
    # اختيار timeframes حسب الاستراتيجية
    if strategy_type == 'short':
        timeframes = ['5min', '15min']
    else:
        timeframes = ['1hour', '4hour']
    
    # تحميل البيانات
    data_dict = {}
    for tf in timeframes:
        filepath = os.path.join(data_dir, f'data_{tf}_indicators.csv')
        if os.path.exists(filepath):
            data_dict[tf] = pd.read_csv(filepath)
            data_dict[tf]['datetime'] = pd.to_datetime(data_dict[tf]['datetime'])
            print(f"✅ تم تحميل بيانات {tf}")
    
    # إنشاء البوت
    bot = TradingBot(strategy_type=strategy_type, initial_capital=100000)
    
    # تحميل النماذج
    for tf in timeframes:
        if os.path.exists(os.path.join(models_dir, f'model_{tf}.pkl')):
            bot.load_models(models_dir, tf)
    
    print(f"\n🔄 بدء Backtesting...")
    print(f"   (هذا قد يستغرق بعض الوقت...)\n")
    
    # محاكاة التداول (نأخذ عينة من البيانات للسرعة)
    # نختار سهم واحد للاختبار السريع
    sample_stock = data_dict[timeframes[0]]['stock_id'].value_counts().index[0]
    
    # استخراج بيانات السهم
    stock_data_by_tf = {}
    for tf in timeframes:
        stock_data_by_tf[tf] = data_dict[tf][data_dict[tf]['stock_id'] == sample_stock].copy()
        stock_data_by_tf[tf] = stock_data_by_tf[tf].sort_values('datetime')
    
    # محاكاة التداول
    # نأخذ آخر 100 صف للاختبار السريع
    test_length = min(100, len(stock_data_by_tf[timeframes[0]]))
    
    for i in range(test_length - 1):
        # الحصول على البيانات الحالية من كل timeframe
        current_data = {}
        for tf in timeframes:
            if i < len(stock_data_by_tf[tf]):
                current_data[tf] = stock_data_by_tf[tf].iloc[i]
        
        if len(current_data) == 0:
            continue
        
        # توليد إشارة
        current_datetime = current_data[timeframes[0]]['datetime']
        signal = bot.generate_signal(sample_stock, current_data, current_datetime)
        
        # تنفيذ الصفقة
        if signal['action'] == 'BUY':
            price = current_data[timeframes[0]]['close']
            stock_name = current_data[timeframes[0]]['name']
            quantity = bot.calculate_position_size(price)
            
            success, result = bot.execute_trade(
                sample_stock, stock_name, 'BUY', 
                price, quantity, current_datetime
            )
            
            if success:
                print(f"✅ {current_datetime.strftime('%Y-%m-%d %H:%M')} | BUY {stock_name} | {quantity} shares @ {price:.2f}")
        
        elif signal['action'] == 'SELL' and sample_stock in bot.positions:
            price = current_data[timeframes[0]]['close']
            stock_name = current_data[timeframes[0]]['name']
            
            success, result = bot.execute_trade(
                sample_stock, stock_name, 'SELL', 
                bot.positions[sample_stock]['quantity'], 
                price, current_datetime
            )
            
            if success:
                profit_emoji = "📈" if result['profit'] > 0 else "📉"
                print(f"{profit_emoji} {current_datetime.strftime('%Y-%m-%d %H:%M')} | SELL {stock_name} | Profit: {result['profit']:.2f} ({result['profit_pct']:.2f}%)")
    
    # عرض تقرير الأداء
    bot.print_performance_report()
    
    return bot


if __name__ == "__main__":
    # اختبار الاستراتيجيتين
    print("\n" + "="*70)
    print("اختبار Short-term Strategy")
    print("="*70)
    bot_short = backtest_strategy(strategy_type='short')
    
    print("\n" + "="*70)
    print("اختبار Long-term Strategy")
    print("="*70)
    bot_long = backtest_strategy(strategy_type='long')
    
    print("\n🎉 تم الانتهاء من المرحلة 4!")

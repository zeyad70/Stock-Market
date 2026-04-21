import pandas as pd
import numpy as np
from datetime import datetime
import os

class DataPreparation:
    def __init__(self, upload_dir='.'): # البحث في المجلد الحالي
        self.upload_dir = upload_dir
        self.raw_data = None
        self.stocks_info = None
        self.timeframes = {}
        
    def load_all_data(self):
        print("🔄 جاري تحميل البيانات...")
        all_dfs = []
        for i in range(1, 6):
            filename = f'Price_points{i}.xlsx'
            if os.path.exists(filename): # التأكد من وجود الملف
                df = pd.read_excel(filename)
                all_dfs.append(df)
                print(f"   ✅ تم تحميل {filename}")
        
        if not all_dfs:
            raise FileNotFoundError("❌ لم يتم العثور على ملفات Price_points.xlsx في المجلد!")
            
        self.raw_data = pd.concat(all_dfs, ignore_index=True)
        self.raw_data['datetime'] = pd.to_datetime(self.raw_data['datetime'])
        self.raw_data = self.raw_data.sort_values(['stock_id', 'datetime'])
        return self.raw_data
    
    def load_stocks_info(self):
        stocks_path = 'stocks.csv'
        if os.path.exists(stocks_path):
            self.stocks_info = pd.read_csv(stocks_path)
            return self.stocks_info
        raise FileNotFoundError("❌ لم يتم العثور على stocks.csv")
    
    def merge_with_stock_names(self):
        self.raw_data = self.raw_data.merge(
            self.stocks_info[['id', 'name', 'symbol', 'type']], 
            left_on='stock_id', right_on='id', how='left'
        )
        if 'id_y' in self.raw_data.columns:
            self.raw_data = self.raw_data.drop(columns=['id_y'])
        self.raw_data = self.raw_data.rename(columns={'id_x': 'id'})
        return self.raw_data
    
    def resample_to_timeframe(self, stock_data, timeframe):
        stock_data = stock_data.set_index('datetime')
        resampled = stock_data.resample(timeframe).agg({
            'open': 'first', 'high': 'max', 'low': 'min',
            'close': 'last', 'volume': 'sum', 'stock_id': 'first',
            'name': 'first', 'symbol': 'first'
        })
        return resampled.dropna(subset=['close']).reset_index()
    
    def create_all_timeframes(self):
        # سنكتفي بـ 1hour للسرعة وتوافقاً مع التطبيق
        tf_code = '1H'
        all_stocks_tf = []
        for stock_id in self.raw_data['stock_id'].unique():
            stock_data = self.raw_data[self.raw_data['stock_id'] == stock_id].copy()
            resampled = self.resample_to_timeframe(stock_data, tf_code)
            all_stocks_tf.append(resampled)
        
        self.timeframes['1hour'] = pd.concat(all_stocks_tf, ignore_index=True)
        return self.timeframes
    
    def save_timeframes(self, output_dir='.'): # الحفظ في المجلد الحالي
        for tf_name, df in self.timeframes.items():
            filepath = os.path.join(output_dir, f'data_{tf_name}.csv')
            df.to_csv(filepath, index=False)
            print(f"   ✅ تم حفظ: {filepath}")

def main():
    prep = DataPreparation()
    prep.load_all_data()
    prep.load_stocks_info()
    prep.merge_with_stock_names()
    prep.create_all_timeframes()
    prep.save_timeframes()
    print("🎉 تم تجهيز الملفات للإطلاق!")

if __name__ == "__main__":
    main()
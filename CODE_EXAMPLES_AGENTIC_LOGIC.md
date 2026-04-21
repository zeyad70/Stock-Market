# 💻 Code Examples: Agentic Logic Implementation

## How the Agent Makes Decisions in Code

---

## 🧠 The Main Agent Class

```python
class IntelligentTradingAgent:
    """
    The brain of our trading system.
    Decides when to use tools vs memory.
    """
    
    def __init__(self):
        # Memory (cached state)
        self.memory = {
            'last_data_update': None,
            'cached_data': {},
            'open_positions': {},
            'capital': 100000,
            'last_analysis': {}
        }
        
        # Tools (external actions)
        self.tools = {
            'data_loader': DataLoader(),
            'ml_predictor': MLPredictor(),
            'indicators': TechnicalIndicators(),
            'multi_tf_analyzer': MultiTimeframeAnalyzer(),
            'risk_manager': RiskManager(),
            'trade_executor': TradeExecutor(),
            'performance': PerformanceAnalyzer()
        }
```

---

## 🔀 Decision Point 1: Data Update

```python
def should_update_data(self, stock_id, timeframe):
    """
    DECISION: Do I need to fetch new data or use cached?
    
    Rule:
    - If data is older than timeframe interval → USE TOOL
    - If data is fresh → USE MEMORY
    """
    
    # Check memory first
    last_update = self.memory['last_data_update'].get(stock_id)
    
    if last_update is None:
        # Never loaded before → USE TOOL
        print("🔧 USE TOOL: Data Loader (first time)")
        return True
    
    # Calculate time elapsed
    time_elapsed = datetime.now() - last_update
    timeframe_interval = self.get_interval(timeframe)  # e.g., 5 minutes
    
    if time_elapsed >= timeframe_interval:
        # Data is stale → USE TOOL
        print(f"🔧 USE TOOL: Data Loader (stale data: {time_elapsed})")
        return True
    else:
        # Data is fresh → USE MEMORY
        print(f"🧠 USE MEMORY: Cached data (fresh: {time_elapsed})")
        return False


def get_latest_data(self, stock_id, timeframe):
    """
    Get data using the decision from should_update_data()
    """
    
    if self.should_update_data(stock_id, timeframe):
        # ✅ USE TOOL: Data Loader
        new_data = self.tools['data_loader'].load_timeframe(
            timeframe=timeframe,
            stock_id=stock_id
        )
        
        # Update memory
        self.memory['cached_data'][stock_id] = new_data
        self.memory['last_data_update'][stock_id] = datetime.now()
        
        return new_data
    else:
        # ✅ USE MEMORY: Return cached data
        return self.memory['cached_data'][stock_id]
```

---

## 🤖 Decision Point 2: Analysis Method

```python
def analyze_stock(self, stock_id, timeframe):
    """
    DECISION: Which analysis method to use?
    
    Rules:
    - If data >= 100 candles → USE TOOL: ML Predictor
    - If data < 100 candles → USE TOOL: Technical Indicators only
    """
    
    # Get data (using Decision Point 1)
    data = self.get_latest_data(stock_id, timeframe)
    
    # Decision: Do we have enough data for ML?
    MIN_DATA_FOR_ML = 100
    
    if len(data) >= MIN_DATA_FOR_ML:
        # ✅ USE TOOL: ML Predictor
        print(f"🔧 USE TOOL: ML Predictor (data: {len(data)} candles)")
        
        # Prepare features
        features = self.prepare_features(data.iloc[-1])
        
        # Use ML Model
        prediction = self.tools['ml_predictor'].predict_price(
            features=features,
            timeframe=timeframe
        )
        
        current_price = data.iloc[-1]['close']
        change_pct = ((prediction - current_price) / current_price) * 100
        
        analysis = {
            'method': 'ML',
            'predicted_price': prediction,
            'current_price': current_price,
            'change_pct': change_pct,
            'confidence': abs(change_pct)
        }
        
    else:
        # ✅ USE TOOL: Technical Indicators only
        print(f"🔧 USE TOOL: Technical Indicators (insufficient data: {len(data)} candles)")
        
        # Calculate indicators
        indicators = self.tools['indicators'].calculate_all(data)
        
        # Generate signal from indicators
        signal = self.generate_signal_from_indicators(indicators)
        
        analysis = {
            'method': 'Indicators',
            'signal': signal,
            'rsi': indicators['RSI'],
            'macd': indicators['MACD'],
            'confidence': self.calculate_indicator_confidence(indicators)
        }
    
    # Cache the analysis
    self.memory['last_analysis'][stock_id] = analysis
    
    return analysis
```

---

## ⏰ Decision Point 3: Multi-Timeframe

```python
def should_use_multi_timeframe(self, analysis, strategy_type):
    """
    DECISION: Do I need multi-timeframe confirmation?
    
    Rules:
    - If confidence < 70% → USE TOOL: Multi-TF Analyzer
    - If confidence >= 70% → USE MEMORY: Trust single TF
    - If strategy = long-term → ALWAYS USE TOOL
    """
    
    confidence = analysis.get('confidence', 0)
    CONFIDENCE_THRESHOLD = 0.70  # 70%
    
    # Long-term strategy always needs multi-TF
    if strategy_type == 'long_term':
        print("🔧 USE TOOL: Multi-TF (long-term strategy)")
        return True
    
    # Check confidence level
    if confidence < CONFIDENCE_THRESHOLD:
        print(f"🔧 USE TOOL: Multi-TF (low confidence: {confidence:.2f})")
        return True
    else:
        print(f"🧠 USE MEMORY: Single TF sufficient (high confidence: {confidence:.2f})")
        return False


def get_trading_signal(self, stock_id, strategy_type):
    """
    Generate final trading signal with optional multi-TF
    """
    
    # Primary timeframe analysis
    if strategy_type == 'short_term':
        primary_tf = '5min'
    else:
        primary_tf = '1hour'
    
    # Analyze primary timeframe
    analysis = self.analyze_stock(stock_id, primary_tf)
    
    # Decision: Need multi-timeframe?
    if self.should_use_multi_timeframe(analysis, strategy_type):
        # ✅ USE TOOL: Multi-Timeframe Analyzer
        
        if strategy_type == 'short_term':
            timeframes = ['5min', '15min']
        else:
            timeframes = ['1hour', '4hour']
        
        mtf_analysis = self.tools['multi_tf_analyzer'].analyze_all(
            stock_id=stock_id,
            timeframes=timeframes
        )
        
        # Combine signals
        final_signal = self.combine_multi_tf_signals(mtf_analysis)
        
    else:
        # ✅ USE MEMORY: Single timeframe is enough
        final_signal = self.convert_to_signal(analysis)
    
    return final_signal
```

---

## 🛡️ Decision Point 4: Risk Check (ALWAYS TOOL)

```python
def can_execute_trade(self, stock_id, action, price):
    """
    DECISION: Is this trade safe?
    
    Rule:
    - ALWAYS USE TOOL: Risk Manager
    - This is never skipped (safety first!)
    """
    
    # ✅ ALWAYS USE TOOL: Risk Manager
    print("🔧 USE TOOL: Risk Manager (ALWAYS)")
    
    # Check if we can open new position
    if action == 'BUY':
        # Check limits
        can_open = self.tools['risk_manager'].can_open_position(
            current_positions=len(self.memory['open_positions']),
            max_positions=5
        )
        
        if not can_open:
            print("❌ Risk Manager REJECTED: Too many open positions")
            return False, None
        
        # Calculate position size
        position_size = self.tools['risk_manager'].calculate_position_size(
            capital=self.memory['capital'],
            risk_per_trade=0.02,  # 2%
            entry_price=price,
            stop_loss_pct=0.02    # 2%
        )
        
        # Check if we have enough capital
        required_capital = price * position_size
        
        if required_capital > self.memory['capital']:
            print("❌ Risk Manager REJECTED: Insufficient capital")
            return False, None
        
        print(f"✅ Risk Manager APPROVED: {position_size} shares")
        return True, position_size
    
    elif action == 'SELL':
        # Check if we have this position
        if stock_id not in self.memory['open_positions']:
            print("❌ Risk Manager REJECTED: No open position")
            return False, None
        
        position = self.memory['open_positions'][stock_id]
        print(f"✅ Risk Manager APPROVED: Sell {position['quantity']} shares")
        return True, position['quantity']
    
    else:  # HOLD
        # No action needed
        print("🧠 USE MEMORY: HOLD (no execution)")
        return False, None
```

---

## 💼 Decision Point 5: Trade Execution

```python
def execute_decision(self, stock_id, signal):
    """
    DECISION: Should I execute or just hold?
    
    Rules:
    - If action = BUY/SELL and approved → USE TOOL: Trade Executor
    - If action = HOLD → USE MEMORY: Do nothing
    """
    
    action = signal['action']
    price = signal['price']
    
    # Decision: What action?
    if action in ['BUY', 'SELL']:
        # Check with Risk Manager first (Decision Point 4)
        approved, quantity = self.can_execute_trade(stock_id, action, price)
        
        if not approved:
            # Risk Manager rejected
            print("⚠️ Trade rejected by Risk Manager")
            return False
        
        # ✅ USE TOOL: Trade Executor
        print(f"🔧 USE TOOL: Trade Executor ({action})")
        
        if action == 'BUY':
            success, result = self.tools['trade_executor'].execute_buy(
                stock_id=stock_id,
                quantity=quantity,
                price=price,
                timestamp=datetime.now()
            )
        else:  # SELL
            success, result = self.tools['trade_executor'].execute_sell(
                stock_id=stock_id,
                quantity=quantity,
                price=price,
                timestamp=datetime.now()
            )
        
        if success:
            # Update memory
            if action == 'BUY':
                self.memory['open_positions'][stock_id] = {
                    'quantity': quantity,
                    'entry_price': price,
                    'entry_time': datetime.now()
                }
                self.memory['capital'] -= (price * quantity)
            else:  # SELL
                position = self.memory['open_positions'][stock_id]
                self.memory['capital'] += (price * quantity)
                del self.memory['open_positions'][stock_id]
            
            # ✅ USE TOOL: Performance Analyzer
            print("🔧 USE TOOL: Performance Analyzer")
            self.tools['performance'].record_trade(result)
            
            return True
        else:
            print(f"❌ Trade execution failed: {result}")
            return False
    
    else:  # HOLD
        # ✅ USE MEMORY: Do nothing
        print("🧠 USE MEMORY: HOLD (no action needed)")
        return False
```

---

## 🔄 Complete Trading Cycle

```python
def trading_cycle(self, stock_id, strategy_type='short_term'):
    """
    Complete decision cycle from observation to execution
    """
    
    print(f"\n{'='*60}")
    print(f"🤖 TRADING CYCLE: {stock_id}")
    print(f"{'='*60}\n")
    
    # ============ STAGE 1: OBSERVATION ============
    print("📡 STAGE 1: Observation")
    
    # Decision Point 1: Data Update
    data = self.get_latest_data(stock_id, timeframe='5min')
    print(f"   Data points: {len(data)}")
    
    # ============ STAGE 2: ANALYSIS ============
    print("\n📊 STAGE 2: Analysis")
    
    # Decision Point 2: Analysis Method
    # Decision Point 3: Multi-Timeframe
    signal = self.get_trading_signal(stock_id, strategy_type)
    print(f"   Signal: {signal['action']}")
    print(f"   Confidence: {signal.get('confidence', 0):.2f}")
    
    # ============ STAGE 3: DECISION ============
    print("\n💡 STAGE 3: Decision")
    
    # Decision Point 4: Risk Check
    current_price = data.iloc[-1]['close']
    signal['price'] = current_price
    
    # ============ STAGE 4: EXECUTION ============
    print("\n⚡ STAGE 4: Execution")
    
    # Decision Point 5: Execute or Hold
    success = self.execute_decision(stock_id, signal)
    
    if success:
        print(f"\n✅ Trade executed successfully!")
    else:
        print(f"\n⏸️  No trade executed (HOLD or rejected)")
    
    print(f"\n{'='*60}\n")
    
    return success
```

---

## 📝 Real Example Usage

```python
# Initialize the agent
agent = IntelligentTradingAgent()

# Run a trading cycle
result = agent.trading_cycle(
    stock_id='alrajhi_bank_id',
    strategy_type='short_term'
)

# Example Output:
"""
============================================================
🤖 TRADING CYCLE: alrajhi_bank_id
============================================================

📡 STAGE 1: Observation
🔧 USE TOOL: Data Loader (stale data: 0:05:23)
   Data points: 150

📊 STAGE 2: Analysis
🔧 USE TOOL: ML Predictor (data: 150 candles)
   Predicted: 87.50 SAR (Current: 87.20)
   Change: +0.34%
🔧 USE TOOL: Multi-TF (low confidence: 0.34)
   5min:  BUY (60%)
   15min: BUY (75%)
   1hour: BUY (80%)
   Signal: BUY
   Confidence: 0.72

💡 STAGE 3: Decision
🔧 USE TOOL: Risk Manager (ALWAYS)
✅ Risk Manager APPROVED: 1092 shares

⚡ STAGE 4: Execution
🔧 USE TOOL: Trade Executor (BUY)
   ORDER FILLED: BUY 1092 @ 87.20 SAR
🔧 USE TOOL: Performance Analyzer
   Trade recorded

✅ Trade executed successfully!

============================================================
"""
```

---

## 🎯 Key Code Patterns

### Pattern 1: Check Memory First
```python
def get_data(self, key):
    # Try memory first
    if key in self.memory['cache']:
        return self.memory['cache'][key]  # Fast
    else:
        return self.tools['loader'].fetch(key)  # Slower but fresh
```

### Pattern 2: Conditional Tool Usage
```python
def analyze(self, data):
    if len(data) >= threshold:
        return self.tools['advanced_analyzer'].analyze(data)  # Use tool
    else:
        return self.simple_analysis(data)  # Use built-in method
```

### Pattern 3: Always Use Safety Tools
```python
def execute_trade(self, order):
    # ALWAYS check with risk manager
    if not self.tools['risk_manager'].approve(order):
        return False
    
    # Only then execute
    return self.tools['executor'].execute(order)
```

### Pattern 4: Update Memory After Tool Use
```python
def fetch_fresh_data(self, stock_id):
    # Use tool to get new data
    new_data = self.tools['data_loader'].load(stock_id)
    
    # Update memory so we don't fetch again soon
    self.memory['cached_data'][stock_id] = new_data
    self.memory['last_update'][stock_id] = datetime.now()
    
    return new_data
```

---

## 🧠 Memory Structure

```python
memory = {
    # Data cache
    'cached_data': {
        'stock_1': DataFrame,
        'stock_2': DataFrame,
    },
    'last_data_update': {
        'stock_1': datetime,
        'stock_2': datetime,
    },
    
    # Trading state
    'open_positions': {
        'stock_1': {
            'quantity': 1000,
            'entry_price': 87.20,
            'entry_time': datetime
        }
    },
    'capital': 95000.00,
    
    # Analysis cache
    'last_analysis': {
        'stock_1': {
            'signal': 'BUY',
            'confidence': 0.72,
            'timestamp': datetime
        }
    }
}
```

---

**💡 This is the practical implementation of the agentic logic - smart decisions through code!**

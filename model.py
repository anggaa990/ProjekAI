# ============================================================
# model.py - Machine Learning Model
# ============================================================

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error
import numpy as np
import sys

def train_model(X, y):
    """Train Linear Regression model"""
    try:
        print("📊 Membagi data training dan testing...")
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
        print(f"✓ Data training: {len(X_train)} | Data testing: {len(X_test)}\n")
        
        print("🤖 Melatih model Linear Regression...")
        model = LinearRegression()
        model.fit(X_train, y_train)
        print("✓ Model berhasil dilatih!\n")
        
        return model, X_train, X_test, y_train, y_test
        
    except Exception as e:
        print(f"❌ Error saat training model: {e}")
        sys.exit(1)

def evaluate_model(model, X_test, y_test):
    """Evaluasi model"""
    try:
        y_pred = model.predict(X_test)
        mae = mean_absolute_error(y_test, y_pred)
        rmse = np.sqrt(mean_squared_error(y_test, y_pred))
        r2 = model.score(X_test, y_test)
        
        print("="*60)
        print("  EVALUASI MODEL")
        print("="*60)
        print(f"MAE   : Rp {mae:,.0f}")
        print(f"RMSE  : Rp {rmse:,.0f}")
        print(f"R²    : {r2*100:.2f}%")
        print("="*60)
        
        return mae, rmse, r2
        
    except Exception as e:
        print(f"❌ Error saat evaluasi model: {e}")
        sys.exit(1)
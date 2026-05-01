import streamlit as st
from bot.client import get_testnet_client
from bot.orders import place_order
from binance.exceptions import BinanceAPIException, BinanceRequestException

st.set_page_config(page_title="Binance Futures Testnet Bot", page_icon="📈", layout="centered")

st.title("📈 Binance Futures Testnet Bot")
st.markdown("Easily place MARKET and LIMIT orders on the Binance Futures Testnet (USDT-M) directly from this visual dashboard.")

# Initialize the client (handles API keys gracefully via dotenv)
try:
    client = get_testnet_client()
    st.success("Connected to Binance Testnet Successfully!")
except ValueError as e:
    st.error(f"Configuration Error: {e}")
    st.stop()
except Exception as e:
    st.error(f"Failed to connect to Binance: {e}")
    st.stop()

# --- User Inputs ---
with st.form("order_form"):
    st.subheader("Order Details")
    
    col1, col2 = st.columns(2)
    with col1:
        symbol = st.text_input("Symbol", value="BTCUSDT").upper()
        order_type = st.selectbox("Order Type", ["MARKET", "LIMIT"])
        
    with col2:
        side = st.selectbox("Side", ["BUY", "SELL"])
        quantity = st.number_input("Quantity", min_value=0.001, value=0.01, step=0.001, format="%.3f")
        
    price = st.number_input("Price (Required for LIMIT)", min_value=0.0, value=0.0, step=10.0, format="%.2f")
    
    submit_button = st.form_submit_button(label="Place Order 🚀")

# --- Form Submission Logic ---
if submit_button:
    if not symbol.isalnum():
        st.error("Symbol must be alphanumeric (e.g., BTCUSDT).")
    elif quantity <= 0:
        st.error("Quantity must be greater than 0.")
    elif order_type == "LIMIT" and price <= 0:
        st.error("LIMIT orders require a positive price.")
    else:
        with st.spinner("Placing order..."):
            try:
                # Prepare price for LIMIT
                final_price = price if order_type == "LIMIT" else None
                
                # Execute trade
                response = place_order(
                    client=client,
                    symbol=symbol,
                    side=side,
                    order_type=order_type,
                    quantity=quantity,
                    price=final_price
                )
                
                st.success(f"Order successfully placed! 🎉")
                
                # Display metrics neatly
                st.subheader("Order Response Details")
                st.json({
                    "Order ID": response.get('orderId'),
                    "Status": response.get('status'),
                    "Executed Qty": response.get('executedQty'),
                    "Avg Price": response.get('avgPrice')
                })
                
            except ValueError as e:
                st.error(f"Validation Error: {e}")
            except BinanceAPIException as e:
                st.error(f"Binance API Error: {e.message} (Code: {e.code})")
            except BinanceRequestException as e:
                st.error(f"Binance Request Error: {e}")
            except Exception as e:
                st.error(f"Unexpected Error: {e}")

st.markdown("---")
st.caption("Logs are continuously written to `trading_bot.log`.")

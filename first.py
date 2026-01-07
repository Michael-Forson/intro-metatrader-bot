import MetaTrader5 as mt5
import time
from mt5_trade_functions import market_order, close_position

if __name__ == "__main__":
    login=100697280
    password='!j0xEwIc'
    server='MetaQuotes-Demo'

    # Initialize MT5
    if not mt5.initialize(run_test=True):
        print("MT5 initialization failed")
        exit(1)

    # Login to account
    if not mt5.login(login, password, server):
        print("MT5 login failed")
        mt5.shutdown()
        exit(1)

    print("MT5 initialized and logged in successfully")

    """
    Trading bot logic
    1)Opens a Trade on  Euro/USD 1 lot
    """
    symbol='EURUSD'
    volume=1.0
    order_type='buy'
    # Open position
    result = market_order(symbol, volume, order_type)
    if result is None or result.retcode != mt5.TRADE_RETCODE_DONE:
        print(f"Failed to open position: {result}")
        mt5.shutdown()
        exit(1)

    print(f"Position opened successfully: {result}")

    # Wait
    time.sleep(10)

    # Get the position we just opened
    positions = mt5.positions_get(symbol=symbol)
    if positions is None or len(positions) == 0:
        print("No positions found to close")
        mt5.shutdown()
        exit(1)

    # Close the first position (assuming we only have one)
    position = positions[0]
    close_result = close_position(position, symbol)
    if close_result is None or close_result.retcode != mt5.TRADE_RETCODE_DONE:
        print(f"Failed to close position: {close_result}")
    else:
        print(f"Position closed successfully: {close_result}")

    # Cleanup
    mt5.shutdown()
    print("MT5 connection closed")
    
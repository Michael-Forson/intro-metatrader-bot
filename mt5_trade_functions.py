import MetaTrader5 as mt5
import pandas as pd


def market_order(symbol, volume, order_type, deviation=20,magic=15, stoploss= 0.0, strategy_name='Trading Bot'):
    order_type_dict ={
        'buy': mt5.ORDER_TYPE_BUY,
        'sell': mt5.ORDER_TYPE_SELL,
    }
    price_dict ={
        'buy':mt5.symbol_info_tick(symbol).ask,
        'sell':mt5.symbol_info_tick(symbol).bid,
    }
    request={
        'action': mt5.TRADE_ACTION_DEAL,
        'symbol': symbol,
        'volume': volume,
        'type': order_type_dict[order_type],
        'price': price_dict[order_type],
        'deviation': deviation,
        'magic': magic,
        'comment': strategy_name,
        'sl': stoploss,
        'tp': 0.0,
        'type_time': mt5.ORDER_TIME_GTC,
        'type_filling': 0,
    }
    order_result = mt5.order_send(request)
    return order_result

def close_position(position,symbol,deviation=20,magic=15,strategy_name='Trading Bot'):
    order_type_dict ={
        0: mt5.ORDER_TYPE_SELL,
        1: mt5.ORDER_TYPE_BUY,
    }
    price_dict ={
        0: mt5.symbol_info_tick(symbol).bid,
        1: mt5.symbol_info_tick(symbol).ask,
    }
    request={
        'action': mt5.TRADE_ACTION_DEAL,
        'position': position.ticket,
        'symbol': symbol,
        'volume': position.volume,
        'type': order_type_dict[position.type],
        'price': price_dict[position.type],
        'deviation': deviation,
        'magic': magic,
        'comment': strategy_name,
        'type_time': mt5.ORDER_TIME_GTC,
        'type_filling': 0,
    }

    order_result = mt5.order_send(request)
    return order_result
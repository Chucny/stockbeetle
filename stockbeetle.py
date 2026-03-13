from yfinance import *

def current_price(stock):
    stock = Ticker(stock)
    data = stock.history(period = "1d")
    return data

def multi_stock(stocks, period="12mo"):
    data = download(stocks, period)
    return data

def period_price(stock, period2="12mo"):
    stock = Ticker(stock)
    data = stock.history(period = period2)
    return(data)

def highest_price(stock, period="12mo"):
    stock = Ticker(stock)
    data = stock.history(period=period)
    return data["High"].max()

def lowest_price(stock, period="12mo"):
    stock = Ticker(stock)
    data = stock.history(period=period)
    return data["Low"].min()

def average_price(stock, period="12mo"):
    stock = Ticker(stock)
    data = stock.history(period=period)
    return data["Close"].mean()

def company_info(stock):
    stock = Ticker(stock)
    return stock.info

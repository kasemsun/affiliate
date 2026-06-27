import pandas as pd
from pytrends.request import TrendReq
import logging

def get_daily_trends(country='thailand'):
    """
    Fetches daily trending searches from Google Trends.
    Returns a list of trending keywords.
    """
    try:
        pytrend = TrendReq(hl='th-TH', tz=420) # UTC+7
        trending_searches_df = pytrend.trending_searches(pn=country)
        # The dataframe has one column containing the trending keywords
        trends = trending_searches_df[0].tolist()
        return trends[:10] # Return top 10 trends
    except Exception as e:
        logging.error(f"Error fetching trends: {e}")
        # Fallback trends for robust execution
        return ["ของขวัญ", "โปรโมชั่น", "ส่วนลด", "ไอเทมฮิต"]

if __name__ == '__main__':
    print(get_daily_trends())

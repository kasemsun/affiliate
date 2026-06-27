import logging
from dotenv import load_dotenv
import os

from trends_fetcher import get_daily_trends
from sheet_reader import get_products_from_sheet
from ai_content_gen import generate_post_content
from fb_poster import post_to_facebook

# Load environment variables from .env file for local testing
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def run_pipeline():
    logging.info("Starting Affiliate Automation Pipeline...")
    
    # 1. Fetch Trends
    logging.info("Fetching Google Trends...")
    trends = get_daily_trends()
    logging.info(f"Found trends: {trends[:5]}...")
    
    # 2. Get Products from Sheet
    logging.info("Reading products from Google Sheet...")
    products = get_products_from_sheet()
    if not products:
        logging.error("No products found. Aborting.")
        return
    logging.info(f"Found {len(products)} products.")
    
    # 3. Generate Content with AI
    logging.info("Generating content with AI...")
    content_data = generate_post_content(trends, products)
    if not content_data or not content_data.get('caption'):
        logging.error("Failed to generate content. Aborting.")
        return
    
    caption = content_data['caption']
    selected_product = content_data['product']
    logging.info(f"AI selected product: {selected_product.get('name')}")
    
    # 4. Post to Facebook
    logging.info("Posting to Facebook...")
    success = post_to_facebook(caption)
    
    if success:
        logging.info("Pipeline completed successfully!")
    else:
        logging.error("Pipeline failed at Facebook posting stage.")

if __name__ == '__main__':
    run_pipeline()

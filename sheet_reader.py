import gspread
import os
import json
import logging

def get_products_from_sheet():
    """
    Reads products from Google Sheet.
    Expects columns: Product Name, Category, Affiliate Link, Description (optional)
    """
    try:
        # For local testing without service account, return mock data
        if not os.environ.get('GOOGLE_SERVICE_ACCOUNT_JSON'):
            logging.info("GOOGLE_SERVICE_ACCOUNT_JSON not found. Using mock data.")
            return [
                {"name": "ร่มกันฝนพับได้ สไตล์มินิมอล", "category": "Fashion", "link": "https://shope.ee/mock1"},
                {"name": "พัดลมพกพา ชาร์จ USB", "category": "Electronics", "link": "https://shope.ee/mock2"},
                {"name": "ครีมกันแดด SPF50 PA+++", "category": "Beauty", "link": "https://shope.ee/mock3"},
                {"name": "เสื้อกันฝน แฟชั่นเกาหลี", "category": "Fashion", "link": "https://shope.ee/mock4"}
            ]

        # In production, credentials should be parsed from environment variable
        creds_json = json.loads(os.environ.get('GOOGLE_SERVICE_ACCOUNT_JSON'))
        gc = gspread.service_account_from_dict(creds_json)
        
        sheet_id = os.environ.get('GOOGLE_SHEET_ID')
        if not sheet_id:
            raise ValueError("GOOGLE_SHEET_ID is missing")
            
        sh = gc.open_by_key(sheet_id)
        worksheet = sh.sheet1
        
        # Get all records as a list of dictionaries
        raw_records = worksheet.get_all_records()
        
        records = []
        for row in raw_records:
            # Map Google Sheet headers to internal keys
            record = {
                "name": row.get("Product Name", ""),
                "category": row.get("Category", ""),
                "link": row.get("Affiliate Link", ""),
                "description": row.get("Description", "")
            }
            if record["name"] and record["link"]:
                records.append(record)
                
        return records
    except Exception as e:
        logging.error(f"Error reading from sheet: {e}")
        return []

if __name__ == '__main__':
    print(get_products_from_sheet())

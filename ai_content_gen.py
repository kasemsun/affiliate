import google.generativeai as genai
import os
import logging
import json

def generate_post_content(trends, products):
    """
    Uses Gemini to select a product and generate a Facebook post based on trends.
    """
    api_key = os.environ.get('GEMINI_API_KEY')
    if not api_key:
        logging.info("GEMINI_API_KEY not found. Returning fallback content.")
        if not products:
            return None
        product = products[0]
        return {
            "caption": f"🌟 ห้ามพลาด! {product['name']} ไอเทมเด็ดที่ต้องมี!\n\n🛒 ช้อปเลย: {product['link']}",
            "product": product
        }

    try:
        genai.configure(api_key=api_key)
        # Use a stable model
        model = genai.GenerativeModel('gemini-1.5-flash')
        
        prompt = f"""
        คุณคือผู้เชี่ยวชาญด้าน Affiliate Marketing บน Facebook ของประเทศไทย
        
        ข้อมูลเทรนด์ยอดฮิตวันนี้ (Google Trends):
        {json.dumps(trends, ensure_ascii=False)}
        
        รายการสินค้าที่มีให้โปรโมท (จาก Google Sheet):
        {json.dumps(products, ensure_ascii=False)}
        
        คำสั่ง:
        1. เลือกสินค้า 1 ชิ้นจากรายการ ที่สามารถโยงเข้ากับเทรนด์ข้อใดข้อหนึ่งได้อย่างแนบเนียนและน่าสนใจที่สุด หรือเข้ากับฤดูกาลปัจจุบันที่สุด
        2. เขียนแคปชั่นสำหรับโพสต์ลง Facebook ความยาวพอเหมาะ (3-5 บรรทัด)
        3. แคปชั่นต้องดึงดูดใจ มีการใช้อีโมจิที่เหมาะสม
        4. ต้องมี Call to Action ชัดเจน และมีตำแหน่งสำหรับใส่ 'Affiliate Link' ท้ายโพสต์
        5. ตอบกลับในรูปแบบ JSON เท่านั้น (ไม่ต้องมี markdown code blocks ครอบ) โดยมีโครงสร้างดังนี้:
        {{
            "selected_product_name": "ชื่อสินค้าที่เลือก",
            "selected_affiliate_link": "ลิงก์ Affiliate ของสินค้า",
            "facebook_caption": "ข้อความแคปชั่นทั้งหมดรวมถึงลิงก์ด้วย"
        }}
        """
        
        response = model.generate_content(prompt)
        # Parse JSON
        response_text = response.text.strip()
        if response_text.startswith("```json"):
            response_text = response_text[7:-3]
        elif response_text.startswith("```"):
            response_text = response_text[3:-3]
            
        data = json.loads(response_text)
        return {
            "caption": data.get("facebook_caption"),
            "product": {
                "name": data.get("selected_product_name"),
                "link": data.get("selected_affiliate_link")
            }
        }
    except Exception as e:
        logging.error(f"Error generating content: {e}")
        # Fallback
        product = products[0] if products else {"name": "สินค้าแนะนำ", "link": "#"}
        return {
            "caption": f"🔥 ไอเทมฮิตที่ต้องมี! {product['name']}\nช้อปเลยก่อนของหมด: {product['link']}",
            "product": product
        }

if __name__ == '__main__':
    print(generate_post_content(["ฝนตกหนัก", "ลดราคา"], [{"name": "ร่มกันฝน", "link": "http://mock"}]))

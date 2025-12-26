"""
خدمة WhatsApp Business API
"""

import logging
import httpx
from typing import Optional, Dict
from app.core.config import settings

logger = logging.getLogger(__name__)


class WhatsAppService:
    """خدمة WhatsApp Business"""
    
    def __init__(self):
        self.phone_number_id = settings.WHATSAPP_PHONE_NUMBER_ID
        self.access_token = settings.WHATSAPP_ACCESS_TOKEN
        self.verify_token = settings.WHATSAPP_WEBHOOK_VERIFY_TOKEN
        self.api_version = settings.WHATSAPP_API_VERSION
        self.base_url = f"https://graph.facebook.com/{self.api_version}"
    
    async def send_message(self, phone: str, message: str) -> Dict:
        """إرسال رسالة WhatsApp"""
        try:
            if not self.phone_number_id or not self.access_token:
                logger.warning("WhatsApp غير مكون")
                return {"success": False, "error": "WhatsApp غير مكون"}
            
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.base_url}/{self.phone_number_id}/messages",
                    headers={
                        "Authorization": f"Bearer {self.access_token}",
                        "Content-Type": "application/json",
                    },
                    json={
                        "messaging_product": "whatsapp",
                        "to": phone,
                        "type": "text",
                        "text": {"body": message},
                    },
                    timeout=10.0
                )
                
                if response.status_code == 200:
                    return {"success": True, "data": response.json()}
                else:
                    return {"success": False, "error": response.text}
        
        except Exception as e:
            logger.error(f"خطأ في إرسال رسالة WhatsApp: {str(e)}")
            return {"success": False, "error": str(e)}
    
    async def send_template_message(self, phone: str, template_name: str, parameters: list = None) -> Dict:
        """إرسال رسالة قالب"""
        try:
            if not self.phone_number_id or not self.access_token:
                return {"success": False, "error": "WhatsApp غير مكون"}
            
            async with httpx.AsyncClient() as client:
                payload = {
                    "messaging_product": "whatsapp",
                    "to": phone,
                    "type": "template",
                    "template": {
                        "name": template_name,
                    }
                }
                
                if parameters:
                    payload["template"]["parameters"] = {"body": {"parameters": parameters}}
                
                response = await client.post(
                    f"{self.base_url}/{self.phone_number_id}/messages",
                    headers={
                        "Authorization": f"Bearer {self.access_token}",
                        "Content-Type": "application/json",
                    },
                    json=payload,
                    timeout=10.0
                )
                
                if response.status_code == 200:
                    return {"success": True, "data": response.json()}
                else:
                    return {"success": False, "error": response.text}
        
        except Exception as e:
            logger.error(f"خطأ في إرسال رسالة القالب: {str(e)}")
            return {"success": False, "error": str(e)}
    
    def verify_webhook(self, mode: str, token: str, challenge: str) -> Optional[str]:
        """التحقق من webhook"""
        if mode == "subscribe" and token == self.verify_token:
            return challenge
        return None
    
    async def process_webhook(self, body: Dict) -> Dict:
        """معالجة webhook"""
        try:
            entry = body.get("entry", [{}])[0]
            changes = entry.get("changes", [{}])[0]
            value = changes.get("value", {})
            messages = value.get("messages", [])
            
            if not messages:
                return {"success": False, "error": "لا توجد رسائل"}
            
            message = messages[0]
            from_phone = message.get("from")
            text = message.get("text", {}).get("body", "")
            
            return {
                "success": True,
                "from": from_phone,
                "text": text,
                "timestamp": message.get("timestamp")
            }
        
        except Exception as e:
            logger.error(f"خطأ في معالجة webhook: {str(e)}")
            return {"success": False, "error": str(e)}

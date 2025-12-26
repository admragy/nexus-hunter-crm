"""
خدمة Webhooks
"""

import logging
import httpx
import uuid
from typing import Dict, List

logger = logging.getLogger(__name__)


class WebhookService:
    """خدمة Webhooks"""
    
    def __init__(self):
        self.webhooks = {}  # تخزين مؤقت للـ webhooks
    
    async def create_webhook(self, data: Dict) -> Dict:
        """إنشاء webhook جديد"""
        try:
            webhook_id = str(uuid.uuid4())
            webhook = {
                "id": webhook_id,
                "name": data.get("name"),
                "url": data.get("url"),
                "events": data.get("events", []),
                "is_active": True,
                "secret": str(uuid.uuid4()),
                "created_at": str(__import__("datetime").datetime.utcnow()),
            }
            
            self.webhooks[webhook_id] = webhook
            
            return {
                "success": True,
                "webhook": webhook,
            }
        
        except Exception as e:
            logger.error(f"خطأ في إنشاء webhook: {str(e)}")
            return {"success": False, "error": str(e)}
    
    async def list_webhooks(self) -> Dict:
        """الحصول على قائمة الـ webhooks"""
        try:
            return {
                "success": True,
                "webhooks": list(self.webhooks.values()),
            }
        
        except Exception as e:
            logger.error(f"خطأ في الحصول على قائمة الـ webhooks: {str(e)}")
            return {"success": False, "error": str(e)}
    
    async def trigger_webhook(self, event: str, data: Dict) -> Dict:
        """تشغيل webhook"""
        try:
            triggered = 0
            
            for webhook in self.webhooks.values():
                if not webhook["is_active"]:
                    continue
                
                if event not in webhook["events"]:
                    continue
                
                # إرسال الـ webhook
                async with httpx.AsyncClient() as client:
                    try:
                        await client.post(
                            webhook["url"],
                            json={
                                "event": event,
                                "data": data,
                                "timestamp": __import__("datetime").datetime.utcnow().isoformat(),
                            },
                            headers={
                                "X-Webhook-Secret": webhook["secret"],
                            },
                            timeout=10.0
                        )
                        triggered += 1
                    except Exception as e:
                        logger.warning(f"خطأ في إرسال webhook: {str(e)}")
            
            return {
                "success": True,
                "triggered": triggered,
            }
        
        except Exception as e:
            logger.error(f"خطأ في تشغيل webhook: {str(e)}")
            return {"success": False, "error": str(e)}
    
    async def delete_webhook(self, webhook_id: str) -> Dict:
        """حذف webhook"""
        try:
            if webhook_id in self.webhooks:
                del self.webhooks[webhook_id]
                return {"success": True}
            else:
                return {"success": False, "error": "Webhook غير موجود"}
        
        except Exception as e:
            logger.error(f"خطأ في حذف webhook: {str(e)}")
            return {"success": False, "error": str(e)}

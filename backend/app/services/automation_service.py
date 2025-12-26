"""
خدمة الأتمتة
"""

import logging
import httpx
from typing import Dict
from app.core.config import settings

logger = logging.getLogger(__name__)


class AutomationService:
    """خدمة الأتمتة (n8n)"""
    
    def __init__(self):
        self.n8n_url = settings.N8N_URL
        self.n8n_webhook_url = settings.N8N_WEBHOOK_URL
        self.workflows = {}
    
    async def trigger_workflow(self, data: Dict) -> Dict:
        """تشغيل تدفق عمل"""
        try:
            workflow_id = data.get("workflow_id")
            payload = data.get("payload", {})
            
            if not self.n8n_url:
                return {"success": False, "error": "n8n غير مكون"}
            
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.n8n_webhook_url}/{workflow_id}",
                    json=payload,
                    timeout=30.0
                )
                
                if response.status_code in [200, 201]:
                    return {
                        "success": True,
                        "workflow_id": workflow_id,
                        "result": response.json()
                    }
                else:
                    return {
                        "success": False,
                        "error": response.text
                    }
        
        except Exception as e:
            logger.error(f"خطأ في تشغيل تدفق العمل: {str(e)}")
            return {"success": False, "error": str(e)}
    
    async def get_workflows(self) -> Dict:
        """الحصول على قائمة التدفقات"""
        try:
            if not self.n8n_url:
                return {"success": False, "workflows": []}
            
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.n8n_url}/api/v1/workflows",
                    timeout=10.0
                )
                
                if response.status_code == 200:
                    return {
                        "success": True,
                        "workflows": response.json().get("data", [])
                    }
                else:
                    return {"success": False, "workflows": []}
        
        except Exception as e:
            logger.error(f"خطأ في الحصول على التدفقات: {str(e)}")
            return {"success": False, "workflows": []}
    
    async def create_workflow(self, data: Dict) -> Dict:
        """إنشاء تدفق عمل جديد"""
        try:
            workflow_name = data.get("name")
            trigger = data.get("trigger")
            actions = data.get("actions", [])
            
            # حفظ التدفق محلياً
            workflow_id = f"workflow_{len(self.workflows) + 1}"
            self.workflows[workflow_id] = {
                "id": workflow_id,
                "name": workflow_name,
                "trigger": trigger,
                "actions": actions,
                "is_active": True,
            }
            
            return {
                "success": True,
                "workflow": self.workflows[workflow_id]
            }
        
        except Exception as e:
            logger.error(f"خطأ في إنشاء تدفق العمل: {str(e)}")
            return {"success": False, "error": str(e)}

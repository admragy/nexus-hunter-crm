"""
خدمة Facebook Ads و Pixel
"""

import logging
import hashlib
import httpx
from typing import Dict, Optional
from app.core.config import settings

logger = logging.getLogger(__name__)


class FacebookAdsService:
    """خدمة Facebook Ads"""
    
    def __init__(self):
        self.access_token = settings.FACEBOOK_ACCESS_TOKEN
        self.ad_account_id = settings.FACEBOOK_AD_ACCOUNT_ID
        self.pixel_id = settings.FACEBOOK_PIXEL_ID
        self.api_version = settings.FACEBOOK_API_VERSION
        self.base_url = f"https://graph.facebook.com/{self.api_version}"
    
    async def get_campaigns(self) -> Dict:
        """الحصول على الحملات"""
        try:
            if not self.access_token or not self.ad_account_id:
                return {"success": False, "campaigns": []}
            
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.base_url}/act_{self.ad_account_id}/campaigns",
                    params={
                        "access_token": self.access_token,
                        "fields": "id,name,status,budget,spent,objective"
                    },
                    timeout=10.0
                )
                
                if response.status_code == 200:
                    return {"success": True, "campaigns": response.json().get("data", [])}
                else:
                    return {"success": False, "campaigns": []}
        
        except Exception as e:
            logger.error(f"خطأ في الحصول على الحملات: {str(e)}")
            return {"success": False, "campaigns": []}
    
    async def track_event(self, event_data: Dict) -> Dict:
        """تتبع حدث (CAPI - Conversion API)"""
        try:
            if not self.access_token or not self.pixel_id:
                return {"success": False, "error": "Facebook غير مكون"}
            
            # تجزئة البيانات الحساسة
            user_data = {}
            if "email" in event_data:
                user_data["em"] = self._hash_value(event_data["email"])
            if "phone" in event_data:
                user_data["ph"] = self._hash_value(event_data["phone"])
            if "first_name" in event_data:
                user_data["fn"] = self._hash_value(event_data["first_name"])
            if "last_name" in event_data:
                user_data["ln"] = self._hash_value(event_data["last_name"])
            
            payload = {
                "data": [{
                    "event_name": event_data.get("event_name", "Purchase"),
                    "event_time": event_data.get("event_time", 0),
                    "user_data": user_data,
                    "custom_data": {
                        "value": event_data.get("value", 0),
                        "currency": event_data.get("currency", "USD"),
                    },
                    "action_source": "website",
                }],
                "access_token": self.access_token,
            }
            
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.base_url}/{self.pixel_id}/events",
                    json=payload,
                    timeout=10.0
                )
                
                if response.status_code == 200:
                    return {"success": True, "data": response.json()}
                else:
                    return {"success": False, "error": response.text}
        
        except Exception as e:
            logger.error(f"خطأ في تتبع الحدث: {str(e)}")
            return {"success": False, "error": str(e)}
    
    def _hash_value(self, value: str) -> str:
        """تجزئة القيمة"""
        return hashlib.sha256(value.strip().lower().encode()).hexdigest()
    
    async def create_lookalike_audience(self, name: str, source_id: str, country: str) -> Dict:
        """إنشاء جمهور متشابه"""
        try:
            if not self.access_token or not self.ad_account_id:
                return {"success": False, "error": "Facebook غير مكون"}
            
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.base_url}/act_{self.ad_account_id}/audiences",
                    json={
                        "name": name,
                        "lookalike_spec": {
                            "type": "similarity",
                            "origin": source_id,
                            "country": country,
                            "ratio": 0.1,
                        },
                        "access_token": self.access_token,
                    },
                    timeout=10.0
                )
                
                if response.status_code == 200:
                    return {"success": True, "audience": response.json()}
                else:
                    return {"success": False, "error": response.text}
        
        except Exception as e:
            logger.error(f"خطأ في إنشاء جمهور متشابه: {str(e)}")
            return {"success": False, "error": str(e)}

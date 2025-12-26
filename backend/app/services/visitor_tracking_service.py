"""
خدمة تتبع الزوار
"""

import logging
from typing import Dict, List
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class VisitorTrackingService:
    """خدمة تتبع الزوار"""
    
    def __init__(self):
        self.visitors = {}  # تخزين مؤقت للزوار
    
    async def track_visitor(self, data: Dict) -> Dict:
        """تتبع زائر"""
        try:
            session_id = data.get("session_id")
            url = data.get("url")
            device_info = data.get("device_info", {})
            
            if session_id not in self.visitors:
                self.visitors[session_id] = {
                    "session_id": session_id,
                    "pages": [],
                    "device": device_info,
                    "first_visit": datetime.utcnow(),
                    "last_visit": datetime.utcnow(),
                }
            
            self.visitors[session_id]["pages"].append({
                "url": url,
                "timestamp": datetime.utcnow(),
            })
            self.visitors[session_id]["last_visit"] = datetime.utcnow()
            
            return {
                "success": True,
                "session_id": session_id,
                "pages_count": len(self.visitors[session_id]["pages"])
            }
        
        except Exception as e:
            logger.error(f"خطأ في تتبع الزائر: {str(e)}")
            return {"success": False, "error": str(e)}
    
    async def get_analytics(self) -> Dict:
        """الحصول على تحليلات الزوار"""
        try:
            now = datetime.utcnow()
            last_5_minutes = now - timedelta(minutes=5)
            
            active_visitors = sum(
                1 for v in self.visitors.values()
                if v["last_visit"] > last_5_minutes
            )
            
            total_pages = sum(
                len(v["pages"]) for v in self.visitors.values()
            )
            
            return {
                "success": True,
                "total_visitors": len(self.visitors),
                "active_visitors": active_visitors,
                "total_pages_visited": total_pages,
                "average_pages_per_visitor": total_pages / len(self.visitors) if self.visitors else 0,
            }
        
        except Exception as e:
            logger.error(f"خطأ في الحصول على تحليلات الزوار: {str(e)}")
            return {"success": False, "error": str(e)}
    
    async def get_visitor_sources(self) -> Dict:
        """الحصول على مصادر الزوار"""
        try:
            sources = {}
            for visitor in self.visitors.values():
                device = visitor.get("device", {}).get("source", "direct")
                sources[device] = sources.get(device, 0) + 1
            
            return {
                "success": True,
                "sources": sources,
            }
        
        except Exception as e:
            logger.error(f"خطأ في الحصول على مصادر الزوار: {str(e)}")
            return {"success": False, "error": str(e)}

"""
Nexus Hunter CRM - Backend API
نظام CRM متقدم يجمع بين Hunter Pro و Nexus Pro
"""

import os
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
import logging

# إعداد Logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# استيراد الخدمات
from app.core.config import settings
from app.core.database import init_db, get_db
from app.services.ai_service import AIService
from app.services.whatsapp_service import WhatsAppService
from app.services.facebook_ads_service import FacebookAdsService
from app.services.visitor_tracking_service import VisitorTrackingService
from app.services.webhook_service import WebhookService
from app.services.automation_service import AutomationService
from app.services.analytics_service import AnalyticsService

# متغيرات عامة
ai_service = None
whatsapp_service = None
facebook_service = None
visitor_service = None
webhook_service = None
automation_service = None
analytics_service = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    """إدارة دورة حياة التطبيق"""
    global ai_service, whatsapp_service, facebook_service, visitor_service, webhook_service, automation_service, analytics_service
    
    # Startup
    logger.info("🚀 بدء تشغيل Nexus Hunter CRM...")
    
    # تهيئة قاعدة البيانات
    await init_db()
    logger.info("✅ تم تهيئة قاعدة البيانات")
    
    # تهيئة الخدمات
    ai_service = AIService()
    whatsapp_service = WhatsAppService()
    facebook_service = FacebookAdsService()
    visitor_service = VisitorTrackingService()
    webhook_service = WebhookService()
    automation_service = AutomationService()
    analytics_service = AnalyticsService()
    
    logger.info("✅ تم تهيئة جميع الخدمات")
    
    yield
    
    # Shutdown
    logger.info("🛑 إيقاف التطبيق...")


# إنشاء تطبيق FastAPI
app = FastAPI(
    title="Nexus Hunter CRM API",
    description="نظام CRM متقدم مع AI والأتمتة",
    version="1.0.0",
    lifespan=lifespan
)

# إضافة CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==================== Routes ====================

# Health Check
@app.get("/health")
async def health_check():
    """فحص صحة التطبيق"""
    return {
        "status": "healthy",
        "version": "1.0.0",
        "app": "Nexus Hunter CRM",
        "services": {
            "ai": ai_service is not None,
            "whatsapp": whatsapp_service is not None,
            "facebook": facebook_service is not None,
            "visitors": visitor_service is not None,
        }
    }


# ==================== AI Chat Routes ====================

@app.post("/api/chat")
async def chat(request: Request):
    """نقطة نهاية الشات الذكي"""
    try:
        data = await request.json()
        message = data.get("message", "")
        
        if not ai_service:
            return JSONResponse({"error": "خدمة الذكاء الاصطناعي غير متاحة"}, status_code=503)
        
        response = await ai_service.chat(message)
        return {"success": True, "response": response}
    except Exception as e:
        logger.error(f"خطأ في الشات: {str(e)}")
        return JSONResponse({"error": str(e)}, status_code=500)


@app.post("/api/chat/analyze-lead")
async def analyze_lead(request: Request):
    """تحليل العميل باستخدام الذكاء الاصطناعي"""
    try:
        data = await request.json()
        
        if not ai_service:
            return JSONResponse({"error": "خدمة الذكاء الاصطناعي غير متاحة"}, status_code=503)
        
        analysis = await ai_service.analyze_lead(data)
        return {"success": True, "analysis": analysis}
    except Exception as e:
        logger.error(f"خطأ في تحليل العميل: {str(e)}")
        return JSONResponse({"error": str(e)}, status_code=500)


# ==================== WhatsApp Routes ====================

@app.post("/api/whatsapp/send")
async def send_whatsapp_message(request: Request):
    """إرسال رسالة WhatsApp"""
    try:
        data = await request.json()
        phone = data.get("phone")
        message = data.get("message")
        
        if not whatsapp_service:
            return JSONResponse({"error": "خدمة WhatsApp غير متاحة"}, status_code=503)
        
        result = await whatsapp_service.send_message(phone, message)
        return {"success": True, "result": result}
    except Exception as e:
        logger.error(f"خطأ في إرسال رسالة WhatsApp: {str(e)}")
        return JSONResponse({"error": str(e)}, status_code=500)


@app.post("/api/whatsapp/webhook")
async def whatsapp_webhook(request: Request):
    """Webhook لاستقبال رسائل WhatsApp"""
    try:
        data = await request.json()
        
        if not whatsapp_service:
            return JSONResponse({"error": "خدمة WhatsApp غير متاحة"}, status_code=503)
        
        # معالجة الرسالة
        result = await whatsapp_service.process_webhook(data)
        return {"success": True, "result": result}
    except Exception as e:
        logger.error(f"خطأ في معالجة webhook WhatsApp: {str(e)}")
        return JSONResponse({"error": str(e)}, status_code=500)


# ==================== Facebook Ads Routes ====================

@app.get("/api/facebook/campaigns")
async def get_facebook_campaigns():
    """الحصول على حملات Facebook"""
    try:
        if not facebook_service:
            return JSONResponse({"error": "خدمة Facebook غير متاحة"}, status_code=503)
        
        campaigns = await facebook_service.get_campaigns()
        return {"success": True, "campaigns": campaigns}
    except Exception as e:
        logger.error(f"خطأ في الحصول على حملات Facebook: {str(e)}")
        return JSONResponse({"error": str(e)}, status_code=500)


@app.post("/api/facebook/track-event")
async def track_facebook_event(request: Request):
    """تتبع حدث Facebook (CAPI)"""
    try:
        data = await request.json()
        
        if not facebook_service:
            return JSONResponse({"error": "خدمة Facebook غير متاحة"}, status_code=503)
        
        result = await facebook_service.track_event(data)
        return {"success": True, "result": result}
    except Exception as e:
        logger.error(f"خطأ في تتبع حدث Facebook: {str(e)}")
        return JSONResponse({"error": str(e)}, status_code=500)


# ==================== Visitor Tracking Routes ====================

@app.post("/api/visitors/track")
async def track_visitor(request: Request):
    """تتبع زائر الموقع"""
    try:
        data = await request.json()
        
        if not visitor_service:
            return JSONResponse({"error": "خدمة التتبع غير متاحة"}, status_code=503)
        
        result = await visitor_service.track_visitor(data)
        return {"success": True, "result": result}
    except Exception as e:
        logger.error(f"خطأ في تتبع الزائر: {str(e)}")
        return JSONResponse({"error": str(e)}, status_code=500)


@app.get("/api/visitors/analytics")
async def get_visitor_analytics():
    """الحصول على تحليلات الزوار"""
    try:
        if not visitor_service:
            return JSONResponse({"error": "خدمة التتبع غير متاحة"}, status_code=503)
        
        analytics = await visitor_service.get_analytics()
        return {"success": True, "analytics": analytics}
    except Exception as e:
        logger.error(f"خطأ في الحصول على تحليلات الزوار: {str(e)}")
        return JSONResponse({"error": str(e)}, status_code=500)


# ==================== Analytics Routes ====================

@app.get("/api/analytics/dashboard")
async def get_dashboard_analytics():
    """الحصول على تحليلات لوحة التحكم"""
    try:
        if not analytics_service:
            return JSONResponse({"error": "خدمة التحليلات غير متاحة"}, status_code=503)
        
        data = await analytics_service.get_dashboard_data()
        return {"success": True, "data": data}
    except Exception as e:
        logger.error(f"خطأ في الحصول على تحليلات لوحة التحكم: {str(e)}")
        return JSONResponse({"error": str(e)}, status_code=500)


@app.get("/api/analytics/leads")
async def get_leads_analytics():
    """الحصول على تحليلات العملاء"""
    try:
        if not analytics_service:
            return JSONResponse({"error": "خدمة التحليلات غير متاحة"}, status_code=503)
        
        data = await analytics_service.get_leads_analytics()
        return {"success": True, "data": data}
    except Exception as e:
        logger.error(f"خطأ في الحصول على تحليلات العملاء: {str(e)}")
        return JSONResponse({"error": str(e)}, status_code=500)


# ==================== Webhooks Routes ====================

@app.post("/api/webhooks/create")
async def create_webhook(request: Request):
    """إنشاء webhook جديد"""
    try:
        data = await request.json()
        
        if not webhook_service:
            return JSONResponse({"error": "خدمة Webhooks غير متاحة"}, status_code=503)
        
        webhook = await webhook_service.create_webhook(data)
        return {"success": True, "webhook": webhook}
    except Exception as e:
        logger.error(f"خطأ في إنشاء webhook: {str(e)}")
        return JSONResponse({"error": str(e)}, status_code=500)


@app.get("/api/webhooks")
async def list_webhooks():
    """الحصول على قائمة Webhooks"""
    try:
        if not webhook_service:
            return JSONResponse({"error": "خدمة Webhooks غير متاحة"}, status_code=503)
        
        webhooks = await webhook_service.list_webhooks()
        return {"success": True, "webhooks": webhooks}
    except Exception as e:
        logger.error(f"خطأ في الحصول على قائمة Webhooks: {str(e)}")
        return JSONResponse({"error": str(e)}, status_code=500)


# ==================== Automation Routes ====================

@app.post("/api/automation/trigger")
async def trigger_automation(request: Request):
    """تشغيل تدفق أتمتة"""
    try:
        data = await request.json()
        
        if not automation_service:
            return JSONResponse({"error": "خدمة الأتمتة غير متاحة"}, status_code=503)
        
        result = await automation_service.trigger_workflow(data)
        return {"success": True, "result": result}
    except Exception as e:
        logger.error(f"خطأ في تشغيل الأتمتة: {str(e)}")
        return JSONResponse({"error": str(e)}, status_code=500)


# ==================== Error Handlers ====================

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """معالج الأخطاء العام"""
    logger.error(f"خطأ غير متوقع: {str(exc)}")
    return JSONResponse(
        status_code=500,
        content={"error": "حدث خطأ غير متوقع"}
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG
    )

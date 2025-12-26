"""
إعدادات التطبيق
"""

from pydantic_settings import BaseSettings
from typing import Optional
import os


class Settings(BaseSettings):
    """إعدادات التطبيق الرئيسية"""
    
    # معلومات التطبيق
    APP_NAME: str = "Nexus Hunter CRM"
    VERSION: str = "1.0.0"
    DEBUG: bool = os.getenv("DEBUG", "false").lower() == "true"
    ENVIRONMENT: str = os.getenv("ENVIRONMENT", "development")
    
    # قاعدة البيانات
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "postgresql://nexus:nexus_secure_2025@localhost:5432/nexus_crm"
    )
    
    # Redis
    REDIS_URL: str = os.getenv("REDIS_URL", "redis://localhost:6379")
    
    # الذكاء الاصطناعي
    OPENAI_API_KEY: Optional[str] = os.getenv("OPENAI_API_KEY")
    GOOGLE_API_KEY: Optional[str] = os.getenv("GOOGLE_API_KEY")
    OLLAMA_URL: str = os.getenv("OLLAMA_URL", "http://localhost:11434")
    OLLAMA_MODEL: str = os.getenv("OLLAMA_MODEL", "llama2:7b")
    
    # WhatsApp
    WHATSAPP_PHONE_NUMBER_ID: Optional[str] = os.getenv("WHATSAPP_PHONE_NUMBER_ID")
    WHATSAPP_ACCESS_TOKEN: Optional[str] = os.getenv("WHATSAPP_ACCESS_TOKEN")
    WHATSAPP_WEBHOOK_VERIFY_TOKEN: str = os.getenv(
        "WHATSAPP_WEBHOOK_VERIFY_TOKEN",
        "nexus_webhook_2025"
    )
    WHATSAPP_API_VERSION: str = "v18.0"
    
    # Facebook Ads
    FACEBOOK_ACCESS_TOKEN: Optional[str] = os.getenv("FACEBOOK_ACCESS_TOKEN")
    FACEBOOK_AD_ACCOUNT_ID: Optional[str] = os.getenv("FACEBOOK_AD_ACCOUNT_ID")
    FACEBOOK_PIXEL_ID: Optional[str] = os.getenv("FACEBOOK_PIXEL_ID")
    FACEBOOK_API_VERSION: str = "v18.0"
    
    # Email
    SMTP_HOST: str = os.getenv("SMTP_HOST", "smtp.sendgrid.net")
    SMTP_PORT: int = int(os.getenv("SMTP_PORT", "587"))
    SMTP_USER: str = os.getenv("SMTP_USER", "apikey")
    SMTP_PASS: Optional[str] = os.getenv("SMTP_PASS")
    FROM_EMAIL: str = os.getenv("FROM_EMAIL", "noreply@nexus-crm.com")
    
    # n8n Automation
    N8N_URL: str = os.getenv("N8N_URL", "http://localhost:5678")
    N8N_WEBHOOK_URL: str = os.getenv("N8N_WEBHOOK_URL", "http://localhost:5678/webhook")
    N8N_API_KEY: Optional[str] = os.getenv("N8N_API_KEY")
    
    # Supabase (اختياري)
    SUPABASE_URL: Optional[str] = os.getenv("SUPABASE_URL")
    SUPABASE_KEY: Optional[str] = os.getenv("SUPABASE_KEY")
    
    # الأمان
    SECRET_KEY: str = os.getenv(
        "SECRET_KEY",
        "nexus-hunter-crm-secret-key-2025-change-in-production"
    )
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # CORS
    CORS_ORIGINS: list = ["*"]
    
    # معدل التحديد
    RATE_LIMIT_REQUESTS: int = 100
    RATE_LIMIT_PERIOD: int = 60  # ثانية
    
    # المجلدات
    UPLOAD_DIR: str = "uploads"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


# إنشاء نسخة من الإعدادات
settings = Settings()

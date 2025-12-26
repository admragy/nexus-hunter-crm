"""
إدارة قاعدة البيانات
"""

from sqlalchemy import create_engine, event
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import declarative_base
from sqlalchemy.pool import NullPool
import logging

from .config import settings

logger = logging.getLogger(__name__)

# إنشاء Base للنماذج
Base = declarative_base()

# إنشاء محرك قاعدة البيانات
engine = create_async_engine(
    settings.DATABASE_URL.replace("postgresql://", "postgresql+asyncpg://"),
    echo=settings.DEBUG,
    poolclass=NullPool,
    connect_args={
        "timeout": 30,
        "command_timeout": 30,
    }
)

# إنشاء Session Factory
AsyncSessionLocal = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False,
    autocommit=False,
)


async def get_db():
    """الحصول على جلسة قاعدة البيانات"""
    async with AsyncSessionLocal() as session:
        yield session


async def init_db():
    """تهيئة قاعدة البيانات"""
    try:
        async with engine.begin() as conn:
            # إنشاء جميع الجداول
            await conn.run_sync(Base.metadata.create_all)
            logger.info("✅ تم تهيئة قاعدة البيانات بنجاح")
    except Exception as e:
        logger.error(f"❌ خطأ في تهيئة قاعدة البيانات: {str(e)}")
        raise


async def close_db():
    """إغلاق اتصال قاعدة البيانات"""
    await engine.dispose()
    logger.info("✅ تم إغلاق اتصال قاعدة البيانات")


# نماذج قاعدة البيانات
from sqlalchemy import Column, String, Integer, DateTime, Boolean, Text, JSON, Float, ARRAY
from datetime import datetime
from uuid import uuid4


class Lead(Base):
    """نموذج العميل"""
    __tablename__ = "leads"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    name = Column(String(255), nullable=False)
    email = Column(String(255), unique=True)
    phone = Column(String(50))
    company = Column(String(255))
    source = Column(String(50), default="manual")  # manual, website, whatsapp, facebook
    status = Column(String(50), default="new")  # new, contacted, qualified, proposal, won, lost
    score = Column(Integer, default=50)
    assigned_to = Column(String)
    notes = Column(Text)
    tags = Column(ARRAY(String), default=[])
    visitor_session = Column(String(255))
    utm_source = Column(String(100))
    utm_campaign = Column(String(100))
    utm_medium = Column(String(100))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class Campaign(Base):
    """نموذج الحملة"""
    __tablename__ = "campaigns"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    name = Column(String(255), nullable=False)
    type = Column(String(50))  # email, whatsapp, facebook, sms
    status = Column(String(50), default="draft")
    audience_size = Column(Integer, default=0)
    sent = Column(Integer, default=0)
    opened = Column(Integer, default=0)
    clicked = Column(Integer, default=0)
    converted = Column(Integer, default=0)
    budget = Column(Float)
    spent = Column(Float)
    roas = Column(Float)
    start_date = Column(DateTime)
    end_date = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)


class Visitor(Base):
    """نموذج الزائر"""
    __tablename__ = "visitors"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    session_id = Column(String(255), unique=True, nullable=False)
    lead_id = Column(String)
    ip_address = Column(String(50))
    country = Column(String(100))
    city = Column(String(100))
    device = Column(String(50))
    browser = Column(String(255))
    pages_visited = Column(ARRAY(String), default=[])
    referrer = Column(String(500))
    utm_source = Column(String(100))
    utm_medium = Column(String(100))
    utm_campaign = Column(String(100))
    last_activity = Column(DateTime, default=datetime.utcnow)
    created_at = Column(DateTime, default=datetime.utcnow)


class TeamMember(Base):
    """نموذج عضو الفريق"""
    __tablename__ = "team_members"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    user_id = Column(String)
    name = Column(String(255), nullable=False)
    email = Column(String(255), unique=True)
    role = Column(String(50), default="sales")  # admin, manager, sales, support
    permissions = Column(ARRAY(String), default=[])
    avatar = Column(String(500))
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class Webhook(Base):
    """نموذج Webhook"""
    __tablename__ = "webhooks"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    name = Column(String(255), nullable=False)
    url = Column(String(500), nullable=False)
    events = Column(ARRAY(String), default=[])
    is_active = Column(Boolean, default=True)
    secret = Column(String(255))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class ChatMessage(Base):
    """نموذج رسالة الشات"""
    __tablename__ = "chat_messages"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    lead_id = Column(String)
    user_message = Column(Text, nullable=False)
    ai_response = Column(Text)
    sentiment = Column(String(50))  # positive, negative, neutral
    intent = Column(String(100))
    created_at = Column(DateTime, default=datetime.utcnow)


class AutomationWorkflow(Base):
    """نموذج تدفق الأتمتة"""
    __tablename__ = "automation_workflows"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    name = Column(String(255), nullable=False)
    description = Column(Text)
    trigger = Column(String(100))  # lead_created, message_received, etc
    actions = Column(JSON)
    is_active = Column(Boolean, default=True)
    execution_count = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

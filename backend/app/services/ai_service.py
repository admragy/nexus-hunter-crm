"""
خدمة الذكاء الاصطناعي
"""

import logging
import httpx
from typing import Optional, List, Dict
from .config import settings

logger = logging.getLogger(__name__)


class AIService:
    """خدمة الذكاء الاصطناعي المركزية"""
    
    def __init__(self):
        self.ollama_url = settings.OLLAMA_URL
        self.model = settings.OLLAMA_MODEL
        self.openai_key = settings.OPENAI_API_KEY
        self.google_key = settings.GOOGLE_API_KEY
    
    async def chat(self, message: str, context: Optional[str] = None) -> str:
        """الشات الذكي"""
        try:
            # محاولة استخدام Ollama أولاً (محلي ومجاني)
            if self.ollama_url:
                response = await self._ollama_chat(message, context)
                if response:
                    return response
            
            # محاولة استخدام OpenAI
            if self.openai_key:
                response = await self._openai_chat(message, context)
                if response:
                    return response
            
            # محاولة استخدام Google Gemini
            if self.google_key:
                response = await self._google_chat(message, context)
                if response:
                    return response
            
            # رد افتراضي
            return "عذراً، خدمة الذكاء الاصطناعي غير متاحة حالياً"
        
        except Exception as e:
            logger.error(f"خطأ في الشات الذكي: {str(e)}")
            return "حدث خطأ في معالجة طلبك"
    
    async def _ollama_chat(self, message: str, context: Optional[str] = None) -> Optional[str]:
        """الشات باستخدام Ollama"""
        try:
            async with httpx.AsyncClient() as client:
                prompt = f"{context}\n\n{message}" if context else message
                
                response = await client.post(
                    f"{self.ollama_url}/api/generate",
                    json={
                        "model": self.model,
                        "prompt": prompt,
                        "stream": False,
                        "temperature": 0.7,
                    },
                    timeout=30.0
                )
                
                if response.status_code == 200:
                    data = response.json()
                    return data.get("response", "").strip()
        
        except Exception as e:
            logger.warning(f"خطأ في Ollama: {str(e)}")
        
        return None
    
    async def _openai_chat(self, message: str, context: Optional[str] = None) -> Optional[str]:
        """الشات باستخدام OpenAI"""
        try:
            from openai import AsyncOpenAI
            
            client = AsyncOpenAI(api_key=self.openai_key)
            
            messages = []
            if context:
                messages.append({"role": "system", "content": context})
            messages.append({"role": "user", "content": message})
            
            response = await client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=messages,
                temperature=0.7,
                max_tokens=500
            )
            
            return response.choices[0].message.content
        
        except Exception as e:
            logger.warning(f"خطأ في OpenAI: {str(e)}")
        
        return None
    
    async def _google_chat(self, message: str, context: Optional[str] = None) -> Optional[str]:
        """الشات باستخدام Google Gemini"""
        try:
            import google.generativeai as genai
            
            genai.configure(api_key=self.google_key)
            model = genai.GenerativeModel("gemini-pro")
            
            prompt = f"{context}\n\n{message}" if context else message
            response = model.generate_content(prompt)
            
            return response.text
        
        except Exception as e:
            logger.warning(f"خطأ في Google Gemini: {str(e)}")
        
        return None
    
    async def analyze_lead(self, lead_data: Dict) -> Dict:
        """تحليل العميل"""
        try:
            prompt = f"""
            قم بتحليل العميل التالي وأعطه درجة من 0-100 وتوصيات:
            
            الاسم: {lead_data.get('name', 'N/A')}
            البريد الإلكتروني: {lead_data.get('email', 'N/A')}
            الهاتف: {lead_data.get('phone', 'N/A')}
            الشركة: {lead_data.get('company', 'N/A')}
            المصدر: {lead_data.get('source', 'N/A')}
            الملاحظات: {lead_data.get('notes', 'N/A')}
            
            أرجو تقديم:
            1. درجة الجودة (0-100)
            2. المرحلة المقترحة
            3. الخطوات التالية الموصى بها
            """
            
            response = await self.chat(prompt)
            
            return {
                "analysis": response,
                "score": 75,  # يمكن استخراجها من الرد
                "recommended_stage": "qualified",
                "next_steps": ["متابعة الاتصال", "إرسال عرض"]
            }
        
        except Exception as e:
            logger.error(f"خطأ في تحليل العميل: {str(e)}")
            return {"error": str(e)}
    
    async def generate_response(self, context: str, tone: str = "professional") -> str:
        """توليد رد ذكي"""
        try:
            prompt = f"""
            اكتب رداً {tone} بالعربية على الرسالة التالية:
            
            {context}
            """
            
            return await self.chat(prompt)
        
        except Exception as e:
            logger.error(f"خطأ في توليد الرد: {str(e)}")
            return "عذراً، لم أتمكن من توليد رد"

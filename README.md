# 🚀 Nexus Hunter CRM - النسخة الموحدة المتقدمة

> **نظام CRM متقدم يجمع بين قوة Hunter Pro CRM و مميزات Nexus Pro CRM**

## 🎯 المميزات الرئيسية

### 📊 لوحة التحكم المتقدمة
- رسوم بيانية تفاعلية في الوقت الفعلي
- إحصائيات شاملة للعملاء والحملات
- تنبيهات ذكية وتقارير مخصصة

### 💬 نظام الشات الذكي
- ذكاء اصطناعي محلي (Ollama) - مجاني 100%
- دعم اللغة العربية والإنجليزية
- تعلم آلي من المحادثات السابقة
- تحليل تلقائي لاحتياجات العملاء

### 📱 تكامل WhatsApp Business
- إرسال واستقبال الرسائل
- Webhooks للتفاعل التلقائي
- تتبع حالة الرسائل
- قالب الرسائل المسبقة

### 📢 تكامل Facebook Ads
- إدارة الحملات الإعلانية
- تتبع الأداء والـ ROAS
- Pixel Tracking متقدم
- Lookalike Audiences

### 👥 نظام تتبع الزوار
- تحديد الزوار تلقائياً
- تتبع سلوك المستخدم
- تحويل الزوار إلى عملاء
- تحليل مصادر الترافيك

### 🤖 نظام الأتمتة (n8n)
- تدفقات عمل مخصصة
- تكامل مع جميع الخدمات
- أتمتة المبيعات والتسويق
- تنبيهات ذكية

### 👨‍💼 إدارة الفريق
- نظام الأدوار والصلاحيات
- توزيع العملاء الذكي
- تقارير الأداء الفردية
- نظام الحوافز

### 📊 التحليلات المتقدمة
- تحليل مصادر العملاء
- معدلات التحويل
- قيمة العميل مدى الحياة
- توقعات المبيعات

### 🔗 Webhooks متقدمة
- تكامل مع أي خدمة خارجية
- معالجة الأحداث في الوقت الفعلي
- نظام إعادة المحاولة الذكي

### 📱 تطبيق PWA
- تطبيق ويب تقدمي
- يعمل بدون إنترنت
- تثبيت على الهاتف

---

## 🏗️ البنية المعمارية

```
nexus-hunter-crm/
├── backend/                    # FastAPI Backend
│   ├── app/
│   │   ├── core/              # إعدادات وقاعدة البيانات
│   │   ├── services/          # خدمات الأعمال
│   │   └── api/               # نقاط النهاية
│   ├── requirements.txt
│   └── main.py
├── frontend/                   # Next.js Frontend
│   ├── src/
│   │   ├── app/               # صفحات التطبيق
│   │   ├── components/        # المكونات
│   │   ├── lib/               # الدوال المساعدة
│   │   └── middleware/        # Middleware
│   ├── package.json
│   └── next.config.js
├── docker-compose.yml         # تشغيل محلي كامل
└── docs/                      # التوثيق
```

---

## 🚀 البدء السريع

### الخيار 1: Docker (الأسهل)
```bash
# تحميل وتشغيل كل شيء
docker-compose up -d

# انتظر 2-3 دقائق لتنزيل نماذج AI
# افتح: http://localhost:3000
```

### الخيار 2: التثبيت اليدوي

#### Backend (FastAPI)
```bash
cd backend
pip install -r requirements.txt
python main.py
# سيعمل على http://localhost:8000
```

#### Frontend (Next.js)
```bash
cd frontend
npm install
npm run dev
# سيعمل على http://localhost:3000
```

---

## 🔑 متغيرات البيئة المطلوبة

### Backend (.env)
```env
# قاعدة البيانات
DATABASE_URL=postgresql://user:pass@localhost/nexus_crm

# الذكاء الاصطناعي
OPENAI_API_KEY=sk-xxxxx          # اختياري
GOOGLE_API_KEY=AIzaxxxxx         # اختياري
OLLAMA_URL=http://localhost:11434

# WhatsApp
WHATSAPP_PHONE_NUMBER_ID=xxxxx
WHATSAPP_ACCESS_TOKEN=xxxxx
WHATSAPP_WEBHOOK_VERIFY_TOKEN=nexus_webhook_2025

# Facebook Ads
FACEBOOK_ACCESS_TOKEN=xxxxx
FACEBOOK_AD_ACCOUNT_ID=xxxxx
FACEBOOK_PIXEL_ID=xxxxx

# Email
SMTP_HOST=smtp.sendgrid.net
SMTP_PORT=587
SMTP_USER=apikey
SMTP_PASS=xxxxx
FROM_EMAIL=noreply@nexus-crm.com

# n8n Automation
N8N_URL=http://localhost:5678
N8N_WEBHOOK_URL=http://localhost:5678/webhook
```

### Frontend (.env.local)
```env
NEXT_PUBLIC_SUPABASE_URL=https://your-project.supabase.co
NEXT_PUBLIC_SUPABASE_ANON_KEY=your-anon-key
NEXT_PUBLIC_API_URL=http://localhost:8000
```

---

## 📚 التوثيق

- [دليل التثبيت](./docs/INSTALLATION.md)
- [دليل الاستخدام](./docs/USAGE.md)
- [دليل الـ API](./docs/API.md)
- [دليل التطوير](./docs/DEVELOPMENT.md)

---

## 🛠️ المتطلبات

- **Node.js** 18+
- **Python** 3.9+
- **PostgreSQL** 14+
- **Docker** (اختياري)
- **Ollama** (للـ AI المحلي)

---

## 📊 الإحصائيات

| المميزة | الحالة |
|--------|--------|
| لوحة التحكم | ✅ |
| الشات الذكي | ✅ |
| WhatsApp | ✅ |
| Facebook Ads | ✅ |
| تتبع الزوار | ✅ |
| الأتمتة | ✅ |
| إدارة الفريق | ✅ |
| التحليلات | ✅ |
| Webhooks | ✅ |
| PWA | ✅ |

---

## 🤝 المساهمة

نرحب بالمساهمات! يرجى:
1. Fork المشروع
2. إنشاء فرع جديد (`git checkout -b feature/amazing-feature`)
3. Commit التغييرات (`git commit -m 'Add amazing feature'`)
4. Push إلى الفرع (`git push origin feature/amazing-feature`)
5. فتح Pull Request

---

## 📝 الترخيص

هذا المشروع مرخص تحت MIT License - انظر ملف [LICENSE](./LICENSE) للتفاصيل.

---

## 📞 الدعم

للمساعدة والدعم:
- 📧 البريد الإلكتروني: support@nexus-crm.com
- 💬 WhatsApp: +966XXXXXXXXX
- 🐛 Issues على GitHub

---

**تم إنشاؤه بـ ❤️ من قبل فريق Nexus Hunter CRM**

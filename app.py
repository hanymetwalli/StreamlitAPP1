# app.py
import streamlit as st
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression

# إعداد الصفحة — يجب استدعاءه أولاً كما في توثيق Streamlit
st.set_page_config(
    page_title="مساعد التدريب الذكي",
    page_icon="🎓",
    layout="centered",
    initial_sidebar_state="expanded",
    menu_items={
        "Get help": "mailto:you@yourcompany.example",
        "About": "مساعد تدريبي ذكي - Proof of Concept"
    }
)

# ---------- تهيئة حالة الجلسة ----------
if "history" not in st.session_state:
    st.session_state.history = []      # سجل بسيط للعمليات
if "quiz_score" not in st.session_state:
    st.session_state.quiz_score = None
if "trained" not in st.session_state:
    st.session_state.trained = False

# ---------- دوال مساعدة ----------
def recommend_course(topic: str) -> dict:
    """قاعدة بسيطة rule-based لتوصية دورة بناءً على كلمات مفتاحية"""
    topic = topic.strip().lower()
    base = {
        "أساس": {
            "title": "مقدمة في الذكاء الاصطناعي للمبتدئين",
            "duration": "3 أيام",
            "bullets": [
                "مفاهيم أساسية (تصنيف، انحدار، شبكات)",
                "تطبيقات عملية بسيطة باستخدام Python",
                "دراسة حالات وتطبيقات الأعمال"
            ]
        },
        "تسويق": {
            "title": "الذكاء الاصطناعي في التسويق",
            "duration": "ورشة يومان",
            "bullets": [
                "تحليل سلوك العملاء",
                "تخصيص المحتوى/التوصية",
                "أدوات وأمثلة تطبيقية"
            ]
        },
        "نص": {
            "title": "معالجة النصوص العربية وتطبيقاتها",
            "duration": "2-3 أيام",
            "bullets": [
                "تمثيل النصوص (TF-IDF, embeddings)",
                "نماذج تصنيف نصوص بالعربية",
                "مشاكل خاصة بالعربية: تشكيل، جذور، لهجات"
            ]
        }
    }
    # قواعد اختيار بسيطة
    if "تسويق" in topic:
        return base["تسويق"]
    if "نص" in topic or "لغة" in topic or "arabic" in topic:
        return base["نص"]
    return base["أساس"]

def simple_train_simulation(product_name: str):
    """محاكاة تدريب قصيرة (بدون نموذج حقيقي) مع حفظ نتيجة مبسطة"""
    st.info(f"بدء عملية تدريب افتراضية على: {product_name}")
    progress = st.progress(0)
    for i in range(1, 6):
        progress.progress(i * 20)
    st.success("اكتمل التدريب بنجاح 🎉")
    st.session_state.trained = True
    st.session_state.history.append(f"تدريب: {product_name}")

def render_quiz():
    st.header("اختبار سريع (تقييم)")
    q1 = st.radio("1) هل فهمت الفرق بين التصنيف والانحدار؟", ("نعم", "جزئياً", "لا"), index=0, horizontal=True)
    q2 = st.radio("2) هل يمكنك شرح متى تستخدم نموذج بسيط مثل LogisticRegression؟", ("نعم", "جزئياً", "لا"), index=1, horizontal=True)
    q3 = st.radio("3) هل تفضل التدريب التفاعلي أم المحاضرات النظرية؟", ("تفاعلي", "نظري", "مختلط"), index=0, horizontal=True)

    if st.button("احسب نتيجتي"):
        score = 0
        if q1 == "نعم": score += 1
        if q2 == "نعم": score += 1
        if q3 == "تفاعلي": score += 1
        st.session_state.quiz_score = score
        st.session_state.history.append(f"اختبار نُفذ - الدرجة: {score}/3")
        if score >= 2:
            st.balloons()
            st.success(f"جيد — نتيجتك {score}/3")
        else:
            st.warning(f"نتيجتك {score}/3 — يمكن تحسينها عن طريق التدريب العملي")

# ---------- شريط جانبي: تنقّل وإعدادات ----------
with st.sidebar:
    st.title("مساعد التدريب")
    page = st.radio("اختر الشاشة:", [
        "الرئيسية",
        "ابحث عن دورة",
        "تدريبات",
        "اختبار",
        "الموارد",
        "التقارير والسجل"
    ])
    st.markdown("---")
    st.write("حالة سريعة:")
    st.write(f"- تدريب سابق: {'نعم' if st.session_state.trained else 'لا'}")
    if st.session_state.quiz_score is not None:
        st.write(f"- آخر نتيجة اختبار: {st.session_state.quiz_score}/3")

# ---------- الصفحة: الرئيسية ----------
if page == "الرئيسية":
    st.title("مرحباً بك في المساعد التدريبي الذكي")
    st.markdown(
        """
        هذا تطبيق تجريبي (Proof of Concept) لعرض كيف يمكن لشركتنا استخدام Streamlit
        لبناء أدوات تدريبية تفاعلية باللغة العربية.
        * استخدم الشريط الجانبي لاختيار الشاشة.
        * التطبيق يحتوي على: توصية دورات، محاكاة تدريب، اختبار سريع، ومكتبة موارد.
        """
    )
    st.info("الغرض: عرض سرعة التطوير وتجربة المستخدم باللغة العربية.")

    with st.expander("لماذا هذا التطبيق مفيد لشركتنا؟"):
        st.write("""
        - إنشاء مسارات تدريبية مخصصة بسرعة.
        - تحويل أمثلة وتقارير إلى واجهة تفاعلية لعرضها للعملاء والمتدربين.
        - إبراز قيمة دمج واجهات Streamlit مع نماذج ذكاء اصطناعي (مثل ChatGPT) لاحقًا.
        """)

# ---------- الصفحة: ابحث عن دورة ----------
elif page == "ابحث عن دورة":
    st.header("ابحث عن دورة تدريبية مخصصة")
    topic = st.text_input("أدخل موضوع أو كلمة مفتاحية (مثال: تسويق، نص، أساسيات):")
    if st.button("اقتراح دورة"):
        if not topic.strip():
            st.error("الرجاء إدخال كلمة مفتاحية بسيطة.")
        else:
            rec = recommend_course(topic)
            st.subheader(rec["title"])
            st.write(f"المدة المقترحة: {rec['duration']}")
            st.write("محتوى مقترح:")
            for b in rec["bullets"]:
                st.markdown(f"- {b}")
            st.session_state.history.append(f"اقتراح دورة عن: {topic}")

# ---------- الصفحة: تدريبات ----------
elif page == "تدريبات":
    st.header("شاشة تدريب المنتج / الورشة")
    product = st.text_input("اسم المنتج أو الموْضُوع الذي تريد إعداد تدريب له:")
    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("ابدأ تدريب تجريبي"):
            if not product.strip():
                st.error("الرجاء إدخال اسم منتج أو موضوع.")
            else:
                simple_train_simulation(product)
    with col2:
        st.write("نقترح أن يتضمن التدريب:")
        st.markdown("- شرح عملي قصير\n- نشاط تفاعلي بسيط\n- اختبار تقييم سريع")

# ---------- الصفحة: اختبار ----------
elif page == "اختبار":
    render_quiz()

# ---------- الصفحة: الموارد ----------
elif page == "الموارد":
    st.header("مكتبة موارد تعليمية (نماذج)")
    st.markdown("""
    - ملفات PDF: دروس تمهيدية (مثال).
    - روابط داخلية: شروحات قصيرة وفيديوهات تعليمية.
    - أمثلة أدلة عملية: تحويل كود ML إلى تطبيق Streamlit.
    """)
    with st.expander("مثال: كود تدريبي بسيط (LogisticRegression)"):
        st.code(
            """
from sklearn.linear_model import LogisticRegression
X = [[1,2],[2,1],[2,3],[3,2]]
y = [0,0,1,1]
model = LogisticRegression()
model.fit(X,y)
print(model.predict([[2.5,2.5]]))
            """, language="python"
        )

# ---------- الصفحة: التقارير والسجل ----------
elif page == "التقارير والسجل":
    st.header("سجل العمليات (History)")
    if st.session_state.history:
        for i, it in enumerate(reversed(st.session_state.history), 1):
            st.write(f"{i}. {it}")
    else:
        st.write("لا توجد عمليات حتى الآن.")

# ---------- أسفل الصفحة: أزرار مفيدة ----------
st.markdown("---")
col_left, col_right = st.columns([1, 2])
with col_left:
    if st.button("إعادة تهيئة الجلسة (مسح السجل)"):
        st.session_state.history = []
        st.session_state.trained = False
        st.session_state.quiz_score = None
        st.experimental_rerun()
with col_right:
    st.write("هذه نسخة مبدئية (Proof of Concept). يمكنك توسيع الوظائف بالربط بقاعدة بيانات، نماذج حقيقية، أو وحدات تسجيل المتدربين.")

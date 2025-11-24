import streamlit as st
import sympy
from sympy import symbols, solve, Eq
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application

# --- تنظیمات صفحه ---
st.set_page_config(page_title="حل مسائل ریاضی", page_icon="🧮", layout="centered")

# --- توابع تمیزکاری و ساخت معادله ---
def clean_input(text):
    text = text.replace('^', '**')
    text = text.replace(' ', '')
    # تبدیل اعداد فارسی به انگلیسی (برای موبایل)
    persian_nums = '۰۱۲۳۴۵۶۷۸۹'
    english_nums = '0123456789'
    translation_table = str.maketrans(persian_nums, english_nums)
    return text.translate(translation_table)

def make_equation(input_str):
    transformations = (standard_transformations + (implicit_multiplication_application,))
    if "=" in input_str:
        left, right = input_str.split('=')
        lhs = parse_expr(left, transformations=transformations)
        rhs = parse_expr(right, transformations=transformations)
        return Eq(lhs, rhs)
    else:
        expr = parse_expr(input_str, transformations=transformations)
        return Eq(expr, 0)

# --- شروع ظاهر سایت ---
st.title("🧮 ماشین حساب جبری")
st.write("نوع مسئله را از پایین انتخاب کن:")

# منوی انتخاب حالت
mode = st.radio("انتخاب کنید:", ["حل معادله (یک مجهولی)", "دستگاه معادلات (دو مجهولی)"])
st.markdown("---")

x, y = symbols('x y')

# --- حالت اول: تک مجهولی ---
if mode == "حل معادله (یک مجهولی)":
    st.info("مثال: 2x + 5 = 15")
    user_input = st.text_input("معادله را بنویس:", key="eq1")
    
    if st.button("محاسبه کن"):
        if user_input:
            try:
                eq = make_equation(clean_input(user_input))
                ans = solve(eq, x)
                st.success(f"جواب: {ans}")
                # نمایش فرمول ریاضی زیبا
                if ans:
                    st.latex(f"x = {sympy.latex(ans)}")
            except:
                st.error("فرمت معادله اشتباه است. لطفاً انگلیسی تایپ کنید.")
        else:
            st.warning("کادر خالی است!")

# --- حالت دوم: دو مجهولی ---
elif mode == "دستگاه معادلات (دو مجهولی)":
    col1, col2 = st.columns(2)
    with col1:
        eq1_in = st.text_input("معادله اول (x+y=10)", key="sys1")
    with col2:
        eq2_in = st.text_input("معادله دوم (x-y=2)", key="sys2")
        
    if st.button("حل دستگاه"):
        if eq1_in and eq2_in:
            try:
                eq1 = make_equation(clean_input(eq1_in))
                eq2 = make_equation(clean_input(eq2_in))
                ans = solve((eq1, eq2), (x, y))
                
                st.success("پاسخ پیدا شد:")
                st.write(ans)
                # نمایش ریاضی
                if ans:
                    st.latex(f"x = {sympy.latex(ans.get(x))}")
                    st.latex(f"y = {sympy.latex(ans.get(y))}")
            except:
                st.error("خطا در حل دستگاه. مطمئن شو متغیرها x و y هستند.")
        else:
            st.warning("لطفاً هر دو معادله را بنویسید.")

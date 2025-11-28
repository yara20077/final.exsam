# main.py - هذا الكود يجب أن يوضع داخل مجلد /backend

def calculate_price_with_tax(price):
    """تحسب السعر النهائي بعد إضافة ضريبة 15%."""
    TAX_RATE = 0.15
    # قانون الحساب: السعر + (السعر * 0.15)
    final_price = price * (1 + TAX_RATE)
    # تقريب النتيجة لمنزلتين عشريتين
    return round(final_price, 2)

def run_backend_program():
    # 1. قائمة المنتجات: (السعر، الاسم)
    products = [
        [10.0, "منتج 1"],
        [20.0, "منتج 2"],
        [30.0, "منتج 3"],
        [40.0, "منتج 4"],
        [50.0, "منتج 5"]
    ]

    print("====================================")
    print("قائمة المنتجات المتاحة:")
    print("====================================")
    
    # عرض القائمة كما هو مطلوب: 1 - منتج 1، 2 - منتج 2، إلخ.
    for index, (price, name) in enumerate(products):
        # الترقيم يبدأ من 1، لذلك نضيف 1 لـ index
        product_number = index + 1
        print(f"{product_number} - {name}")

    print("====================================")

    # حلقة لاستقبال الإدخال حتى يتم إدخال رقم صحيح
    while True:
        try:
            # 2. يطلب من المستخدم إدخال رقم المنتج
            choice = input("من فضلك، اكتب رقم المنتج الذي تريده (1-5): ")
            
            product_number = int(choice)
            
            # التحقق من أن رقم المنتج المدخل (1-5)
            if 1 <= product_number <= len(products):
                
                # index في القائمة هو رقم المنتج - 1
                product_index = product_number - 1
                
                # استخراج السعر
                price = products[product_index][0]
                name = products[product_index][1]
                
                # 3. حساب وعرض السعر الشامل للضريبة
                final_price = calculate_price_with_tax(price)
                
                print(f"\n✅ تم اختيار: {name}")
                print(f"سعر المنتج شامل الضريبة: {final_price} ر.س")
                print("====================================\n")
                break # الخروج من الحلقة بعد نجاح العملية
            else:
                # 4. رسالة الخطأ للمنتج الخاطئ (خارج النطاق)
                print(f"\n❌ خطأ: رقم المنتج المدخل ({product_number}) غير موجود. يجب أن يكون بين 1 و 5. حاول مرة أخرى.")
        
        except ValueError:
            # رسالة الخطأ في حالة إدخال نص بدلاً من رقم
            print("\n❌ خطأ: الإدخال غير صالح. من فضلك أدخل رقماً صحيحاً فقط.")

if __name__ == "__main__":
    run_backend_program()
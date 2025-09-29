# create_admin.py
"""
إنشاء حساب الإدارة لفرع garnell_dubai
"""

import os
import django
from datetime import date

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from common.models import Role, Branch, Employee, UserAccount
from django.contrib.auth.hashers import make_password


print("🚀 بدء إنشاء حساب الإدارة...")

# 1. الدور Admin
try:
    role = Role.objects.get(name_en='Admin')
    print("✅ الدور موجود بالفعل")
except Role.DoesNotExist:
    role = Role.objects.create(
        name_en='Admin',
        name_ar='مشرف عام'
    )
    print("✅ تم إنشاء الدور 'Admin'")

# 2. الفرع garnell_dubai
try:
    branch_obj = Branch.objects.get(name='garnell_dubai')
    print("✅ الفرع موجود بالفعل")
except Branch.DoesNotExist:
    branch_obj = Branch.objects.create(
        name='garnell_dubai',
        address='Dubai, UAE',
        phone='0500000000',
        is_active=True
    )
    print("✅ تم إنشاء الفرع 'garnell_dubai'")

# 3. الموظف 00000
try:
    emp = Employee.objects.get(job_number='00000')
    print("✅ الموظف موجود بالفعل")
except Employee.DoesNotExist:
    emp = Employee.objects.create(
        job_number='00000',
        Full_name_in_arabic='المستخدم الإداري',
        Full_name_in_inglish='System Admin',
        hire_date=date(2023, 1, 1),
        department='IT',
        position='System Administrator',
        branch=branch_obj,  # ✅ تم التصحيح
        status='active',
        gender='M'
    )
    print("✅ تم إنشاء الموظف '00000'")

# 4. المستخدم admin
try:
    user = UserAccount.objects.get(username='admin')
    print("⚠️  المستخدم موجود بالفعل")
except UserAccount.DoesNotExist:
    UserAccount.objects.create(
        username='admin',
        password_hash=make_password('admin123'),
        is_active=True,
        role=role,
        employee=emp
    )
    print("✅ تم إنشاء المستخدم: admin | كلمة المرور: admin123")

print("\n🎉 تم الانتهاء! يمكنك الآن تسجيل الدخول.")
print("→ https://127.0.0.1:8000/common/login/")
print("اسم المستخدم: admin")
print("كلمة المرور: admin123")
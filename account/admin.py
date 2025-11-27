from django.contrib import admin

from account.models import FamilyMember, User, UserVerificationDoc

# Register your models here.
admin.site.register(User)
admin.site.register(UserVerificationDoc)
admin.site.register(FamilyMember)
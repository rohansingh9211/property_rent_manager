from datetime import timezone
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator, MinValueValidator, MaxValueValidator
from django.forms import ValidationError
from account.common_model import validate_file_size, validate_image_extension
from property.models import Property


aadhaar_validator = RegexValidator(
    regex=r"^\d{12}$",
    message="Aadhaar number must be exactly 12 digits.",
)

phone_validator = RegexValidator(
    regex=r"^[0-9]{10}$",
    message="Phone number must be 10 digits.",
)

MARITAL_CHOICES = (
    ("married", "Married"),
    ("unmarried", "Unmarried"),
    ("divorced", "Divorced"),
    ("widow", "Widow / Widower"),
)

GENDER_CHOICES = (
    ("male", "Male"),
    ("female", "Female"),
    ("other", "Other"),
)

RELATION_CHOICES = (
    ("father", "Father"),
    ("mother", "Mother"),
    ("brother", "Brother"),
    ("sister", "Sister"),
    ("wife", "Wife"),
    ("husband", "Husband"),
    ("son", "Son"),
    ("daughter", "Daughter"),
    ("other", "Other"),
)

class UserVerificationDoc(models.Model):

    User = models.ForeignKey("User", on_delete=models.CASCADE, null=True, related_name="uploaded_docs")

    doc_title = models.CharField(max_length=255, default="Document")
    
    asset = models.ImageField(
        upload_to="verification_docs/",
        validators=[validate_file_size, validate_image_extension]
    )

    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Doc {self.id} - {self.doc_title}"



class User(AbstractUser):
    ROLE_CHOICES = (
        ("owner", "Owner"),
        ("tenant", "Tenant"),
    )

    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default="tenant")

    phone_number = models.CharField(
        max_length=10,
        unique=True,
        validators=[phone_validator]
    )

    age = models.PositiveIntegerField(
        default=18,
        validators=[MinValueValidator(18), MaxValueValidator(100)]
    )
    address = models.TextField(null=True, blank=True)
    
    from_address = models.TextField(null=True, blank=True)

    profile = models.ImageField(
        upload_to="profiles/",
        validators=[validate_file_size, validate_image_extension],
        null=True,
        blank=True
    )
    
    addhar_card_number = models.CharField(
        max_length=12,
        unique=True,
        validators=[aadhaar_validator]
    )

    verification_docs = models.ManyToManyField(
        UserVerificationDoc,
        blank=True,
        related_name="verified_users"
    )
    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES,
        default="male"
    )

    family_head = models.BooleanField(default=True)
    marital_status = models.CharField(
        max_length=20,
        choices=MARITAL_CHOICES,
        default="married"
    )

    def __str__(self):
        return f"{self.username} ({self.role})"



class FamilyMember(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="family_members"
    )

    name = models.CharField(max_length=100)

    relationship = models.CharField(
        max_length=20,
        choices=RELATION_CHOICES,
        default="other"
    )

    age = models.PositiveIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(120)]
    )

    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES,
        default="male"
    )

    phone_number = models.CharField(
        max_length=10,
        validators=[phone_validator],
        blank=True,
        null=True
    )

    profile_photo = models.ImageField(
        upload_to="family_members/",
        validators=[validate_file_size, validate_image_extension],
        null=True,
        blank=True
    )

    id_document = models.ImageField(
        upload_to="family_member_docs/",
        validators=[validate_file_size, validate_image_extension],
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.relationship})"
    
    
class TenantStayHistory(models.Model):
    tenant = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="stay_history"
    )

    property = models.ForeignKey(
        Property,
        on_delete=models.SET_NULL,
        null=True,
        related_name="room_history"
    )

    join_date = models.DateField()
    leave_date = models.DateField(null=True, blank=True) 

    reason_for_leave = models.TextField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def clean(self):
        if self.leave_date and self.leave_date < self.join_date:
            raise ValidationError("Leave date cannot be earlier than join date.")

    # @property
    def total_days(self):
        """Return total stay days."""
        if self.leave_date:
            return (self.leave_date - self.join_date).days
        return (timezone.now().date() - self.join_date).days

    def __str__(self):
        return f"{self.tenant.username} stayed in {self.property} from {self.join_date}"
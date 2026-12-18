from django.db import models


class Contact(models.Model):
    PREFERRED_CONTACT_METHOD = (
        ("Phone", "Phone"),
        ("Email", "Email"),
        ("Text", "Text"),
    )

    contact_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=40)
    company_name = models.CharField(max_length=60)
    email = models.EmailField(max_length=60, unique=True)
    phone = models.CharField(max_length=15)
    preferred_contact_method = models.CharField(
        choices=PREFERRED_CONTACT_METHOD, max_length=6, default="Email"
    )

    def __str__(self):
        return f" Contact ID: {self.contact_id} Name: {self.name} Company Name: {self.company_name}"


class LeadInquiry(models.Model):
    SERVICE_INTEREST = (
        ("Business workflow automation", "Business workflow automation"),
        ("AI-powered customer support", "AI-powered customer support"),
        (
            "Document processing and data extraction",
            "Document processing and data extraction",
        ),
        ("AI-powered business assistants", "AI-powered business assistants"),
        (
            "AI integration with existing software systems",
            "AI integration with existing software systems",
        ),
    )

    inquiry_id = models.AutoField(primary_key=True)
    contact = models.ForeignKey(
        Contact, on_delete=models.RESTRICT)
    service_interest = models.CharField(
        choices=SERVICE_INTEREST, max_length=60)
    request_description = models.TextField(max_length=500)
    estimated_budget = models.CharField(max_length=16, blank=True)
    implementation_timeframe = models.CharField(max_length=30, blank=True)
    submission_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f" Inquiry ID: {self.inquiry_id} Service Interest: {self.service_interest} Submission Date: {self.submission_date}"


class LeadAnalysis(models.Model):
    INTEREST_LEVEL = (
        ("Low", "Low"),
        ("Medium", "Medium"),
        ("High", "High"),
        ("Unknown", "Unknown")
    )
    URGENCY = (
        ("Low", "Low"),
        ("Medium", "Medium"),
        ("High", "High"),
        ("Unknown", "Unknown"),
    )
    SERVICE_FIT = (
        ("Poor", "Poor"),
        ("Partial", "Partial"),
        ("Strong", "Strong"),
        ("Unknown", "Unknown"),
    )

    analysis_id = models.AutoField(primary_key=True)
    inquiry = models.ForeignKey(LeadInquiry, on_delete=models.RESTRICT)
    interest_level = models.CharField(choices=INTEREST_LEVEL, max_length=10)
    urgency = models.CharField(choices=URGENCY, max_length=10)
    service_fit = models.CharField(choices=SERVICE_FIT, max_length=10)
    follow_up_recommendation = models.TextField(max_length=1000)
    analysis_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Analysis ID: {self.analysis_id} Interest Level: {self.interest_level} Urgency: {self.urgency} Service Fit: {self.service_fit}"
    


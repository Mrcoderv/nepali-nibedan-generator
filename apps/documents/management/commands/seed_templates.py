import os
from django.core.management.base import BaseCommand
from apps.documents.models import Category, DocumentTemplate, TemplateField

class Command(BaseCommand):
    help = 'Seeds categories, templates, and template fields for the Nepali Nibedan Generator'

    def handle(self, *args, **options):
        self.stdout.write("Starting database seeding...")

        # 1. Create Categories
        categories_data = [
            {
                "name": "Official Form",
                "icon_name": "file-text",
                "description": "सरकारी तथा कार्यालय सम्बन्धी आधिकारिक निवेदन फारमहरू"
            },
            {
                "name": "Ward Office",
                "icon_name": "building-2",
                "description": "वडा कार्यालय, नगरपालिका तथा गाउँपालिका सिफारिस पत्रहरू"
            },
            {
                "name": "Professional",
                "icon_name": "briefcase",
                "description": "जागिर, व्यवसाय र व्यक्तिगत वृत्ति विकासका लागि चाहिने ढाँचाहरू"
            },
            {
                "name": "Legal & Financial",
                "icon_name": "landmark",
                "description": "बैंक, वित्तीय संस्था र कानुनी प्रक्रियाका लागि सिफारिस पत्रहरू"
            },
            {
                "name": "Utilities & Services",
                "icon_name": "globe",
                "description": "इन्टरनेट, खानेपानी, बिजुली र डिजिटल सेवा सम्बन्धी आवेदनहरू"
            }
        ]

        categories = {}
        for c_data in categories_data:
            cat, created = Category.objects.get_or_create(
                name=c_data["name"],
                defaults={
                    "icon_name": c_data["icon_name"],
                    "description": c_data["description"]
                }
            )
            categories[c_data["name"]] = cat
            if created:
                self.stdout.write(f"Category '{cat.name}' created.")

        # Determine path to raw templates folder
        current_dir = os.path.dirname(os.path.abspath(__file__))
        templates_raw_dir = os.path.abspath(os.path.join(current_dir, "..", "..", "templates_raw"))

        # 2. Define Templates and Fields
        templates_data = [
            # 1. Leave Application
            {
                "category": categories["Official Form"],
                "title": "Leave Application - बिदा निवेदन",
                "description": "कार्यालयमा बिदा स्वीकृतिका लागि आफ्नो विभाग प्रमुखलाई पेश गरिने औपचारिक निवेदन पत्र।",
                "body_template_file": "leave_application.html",
                "fields": [
                    {"name": "applicant_name", "label": "कर्मचारीको पूरा नाम (Full Name)", "field_type": "text", "placeholder": "राम बहादुर थापा", "order": 1},
                    {"name": "position", "label": "पद (Designation)", "field_type": "text", "placeholder": "सहायक प्रबन्धक", "order": 2},
                    {"name": "department", "label": "विभाग (Department)", "field_type": "select", "choices_text": "प्रशासन, वित्त, सूचना प्रविधि, मानव संसाधन", "order": 3},
                    {"name": "start_date", "label": "बिदा सुरु हुने मिति (Start Date)", "field_type": "date", "order": 4},
                    {"name": "days_requested", "label": "बिदाको कुल दिन (Days Requested)", "field_type": "text", "placeholder": "३ दिन", "order": 5},
                    {"name": "signature", "label": "हस्ताक्षर (Signature Image)", "field_type": "signature", "order": 6}
                ]
            },
            
            # 2. Resignation Letter
            {
                "category": categories["Professional"],
                "title": "Resignation Letter - राजीनामा पत्र",
                "description": "संस्था वा कार्यालयबाट सेवा निवृत्त हुनका लागि बुझाइने व्यावसायिक राजीनामा पत्र।",
                "body_template_file": "resignation_letter.html",
                "fields": [
                    {"name": "employee_name", "label": "कर्मचारीको पूरा नाम (Full Name)", "field_type": "text", "placeholder": "हरी प्रसाद शर्मा", "order": 1},
                    {"name": "designation", "label": "पद (Designation)", "field_type": "text", "placeholder": "वरिष्ठ विकासकर्ता", "order": 2},
                    {"name": "last_working_day", "label": "अन्तिम कार्यदिन (Last Working Day)", "field_type": "date", "order": 3},
                    {"name": "signature", "label": "हस्ताक्षर (Signature Image)", "field_type": "signature", "order": 4}
                ]
            },
            
            # 3. Personal .com.np Domain Application
            {
                "category": categories["Utilities & Services"],
                "title": "Personal .com.np Domain Application",
                "description": "Mercantile Communication मार्फत व्यक्तिगत .com.np डोमेन दर्ता गर्नका लागि आवश्यक आधिकारिक निवेदन पत्रको ढाँचा।",
                "body_template_file": "domain_registration.html",
                "fields": [
                    {"name": "date", "label": "आवेदन मिति (Date)", "field_type": "date", "order": 1},
                    {"name": "domainName", "label": "डोमेन नाम (Domain Name)", "field_type": "text", "placeholder": "rambahadur", "order": 2},
                    {"name": "primaryNameServer", "label": "Primary Name Server", "field_type": "text", "placeholder": "ns1.geeks.com", "order": 3},
                    {"name": "secondaryNameServer", "label": "Secondary Name Server", "field_type": "text", "placeholder": "ns2.geeks.com", "order": 4},
                    {"name": "applicantName", "label": "आवेदकको पूरा नाम (Applicant Name)", "field_type": "text", "placeholder": "राम बहादुर थापा", "order": 5},
                    {"name": "applicantAddress", "label": "ठेगाना (Applicant Address)", "field_type": "text", "placeholder": "काठमाडौँ, नेपाल", "order": 6},
                    {"name": "applicantPhone", "label": "सम्पर्क फोन नम्बर (Applicant Phone)", "field_type": "text", "placeholder": "९८४१२३४५६७", "order": 7},
                    {"name": "applicantEmail", "label": "इमेल ठेगाना (Applicant Email)", "field_type": "text", "placeholder": "ram@example.com.np", "order": 8},
                    {"name": "signature", "label": "हस्ताक्षर (Signature Image)", "field_type": "signature", "order": 9}
                ]
            },
            
            # 4. Birth Date Certification Recommendation
            {
                "category": categories["Ward Office"],
                "title": "Birth Date Certification - जन्ममिति प्रमाणित सिफारिस",
                "description": "वडा कार्यालयबाट जन्ममिति प्रमाणित सिफारिस पत्र लिनका लागि दिइने आधिकारिक निवेदन।",
                "body_template_file": "birth_date_certification.html",
                "fields": [
                    {"name": "applicant_name", "label": "निवेदकको पूरा नाम (Full Name)", "field_type": "text", "placeholder": "राम बहादुर थापा", "order": 1},
                    {"name": "date_of_birth", "label": "जन्म मिति (Date of Birth)", "field_type": "date", "order": 2},
                    {"name": "father_name", "label": "बुबाको नाम (Father's Name)", "field_type": "text", "placeholder": "हरी बहादुर थापा", "order": 3},
                    {"name": "mother_name", "label": "आमाको नाम (Mother's Name)", "field_type": "text", "placeholder": "सपना थापा", "order": 4},
                    {"name": "birth_place", "label": "जन्म स्थान (Birth Place)", "field_type": "text", "placeholder": "काठमाडौँ महानगरपालिका-१०", "order": 5},
                    {"name": "ward_number", "label": "वडा नं. (Ward Number)", "field_type": "text", "placeholder": "१०", "order": 6},
                    {"name": "current_date", "label": "निवेदन मिति (Current Date)", "field_type": "date", "order": 7},
                    {"name": "signature", "label": "हस्ताक्षर (Signature Image)", "field_type": "signature", "order": 8}
                ]
            },
            
            # 5. Marriage Certificate Recommendation
            {
                "category": categories["Ward Office"],
                "title": "Marriage Certificate Recommendation - विवाह सिफारिस",
                "description": "वडा कार्यालयबाट आधिकारिक विवाह दर्ता प्रमाणपत्र तथा सिफारिस प्राप्त गर्नका लागि दिइने संयुक्त निवेदन।",
                "body_template_file": "marriage_recommendation.html",
                "fields": [
                    {"name": "groom_name", "label": "दुलाहाको पूरा नाम (Groom Name)", "field_type": "text", "placeholder": "रमेश केसी", "order": 1},
                    {"name": "bride_name", "label": "दुलहीको पूरा नाम (Bride Name)", "field_type": "text", "placeholder": "पूजा शर्मा", "order": 2},
                    {"name": "marriage_date", "label": "शुभ-विवाह भएको मिति (Marriage Date)", "field_type": "date", "order": 3},
                    {"name": "ward_number", "label": "वडा नं. (Ward Number)", "field_type": "text", "placeholder": "३", "order": 4},
                    {"name": "current_date", "label": "निवेदन मिति (Current Date)", "field_type": "date", "order": 5},
                    {"name": "signature", "label": "दुवैको संयुक्त वा व्यक्तिगत हस्ताक्षर", "field_type": "signature", "order": 6}
                ]
            },
            
            # 6. Bank Account Recommendation
            {
                "category": categories["Legal & Financial"],
                "title": "Bank Account Recommendation - बैंक सिफारिस",
                "description": "कार्यालय वा संस्थाको तर्फबाट कर्मचारीको आधिकारिक व्यक्तिगत बैंक खाता खोल्न जारी गरिने सिफारिस पत्र।",
                "body_template_file": "bank_recommendation.html",
                "fields": [
                    {"name": "account_holder_name", "label": "खातावालाको पूरा नाम (Account Holder Name)", "field_type": "text", "placeholder": "श्याम प्रसाद अधिकारी", "order": 1},
                    {"name": "citizenship_no", "label": "नागरिकता नम्बर (Citizenship Number)", "field_type": "text", "placeholder": "१२०४-५६७८९", "order": 2},
                    {"name": "bank_name", "label": "बैंकको नाम (Bank Name)", "field_type": "text", "placeholder": "राष्ट्रिय बाणिज्य बैंक, शाखा कार्यालय बानेश्वर", "order": 3},
                    {"name": "organization_name", "label": "संस्थाको नाम (Organization Name)", "field_type": "text", "placeholder": "इन्फो टेक सोलुसन प्रा. लि.", "order": 4},
                    {"name": "position", "label": "संस्थामा पदीय हैसियत (Position)", "field_type": "text", "placeholder": "वरिष्ठ लेखा अधिकृत", "order": 5},
                    {"name": "date", "label": "मिति (Date)", "field_type": "date", "order": 6},
                    {"name": "signature", "label": "सिफारिसकर्ताको हस्ताक्षर (Signature Image)", "field_type": "signature", "order": 7}
                ]
            },
            
            # 7. Character Certificate Recommendation
            {
                "category": categories["Official Form"],
                "title": "Character Certificate Recommendation - चारित्रिक प्रमाणपत्र सिफारिस",
                "description": "आफ्नो विद्यालय वा क्याम्पसबाट आधिकारिक चारित्रिक प्रमाणपत्र लिनका लागि दिइने औपचारिक निवेदन ढाँचा।",
                "body_template_file": "character_recommendation.html",
                "fields": [
                    {"name": "student_name", "label": "विद्यार्थीको पूरा नाम (Student Name)", "field_type": "text", "placeholder": "रोशन भट्टराई", "order": 1},
                    {"name": "school_name", "label": "विद्यालय/कलेजको नाम (School/College Name)", "field_type": "text", "placeholder": "त्रिभुवन बहुमुखी क्याम्पस", "order": 2},
                    {"name": "passed_date", "label": "उत्तीर्ण गरेको मिति (Passed Year/Date)", "field_type": "text", "placeholder": "२०८० साल", "order": 3},
                    {"name": "roll_number", "label": "प्रतीक/रोल नं. (Roll/Symbol Number)", "field_type": "text", "placeholder": "१०२३४/२०७६", "order": 4},
                    {"name": "date", "label": "निवेदन मिति (Date)", "field_type": "date", "order": 5},
                    {"name": "signature", "label": "विद्यार्थीको हस्ताक्षर (Signature)", "field_type": "signature", "order": 6}
                ]
            },
            
            # 8. Professional CV / Resume
            {
                "category": categories["Professional"],
                "title": "Professional CV / Resume - संक्षिप्त व्यक्तिगत विवरण",
                "description": "रोजगारीको अवसर तथा शैक्षिक प्रयोजनका लागि नेपाली भाषामा तयार पारिने संक्षिप्त व्यक्तिगत विवरण।",
                "body_template_file": "professional_cv.html",
                "fields": [
                    {"name": "full_name", "label": "पूरा नाम (Full Name)", "field_type": "text", "placeholder": "हरी प्रसाद शर्मा", "order": 1},
                    {"name": "email", "label": "इमेल ठेगाना (Email)", "field_type": "text", "placeholder": "hari@example.com", "order": 2},
                    {"name": "phone", "label": "सम्पर्क नम्बर (Phone)", "field_type": "text", "placeholder": "९८५१००००००", "order": 3},
                    {"name": "education_details", "label": "शैक्षिक विवरण (Education details)", "field_type": "textarea", "placeholder": "१. एम.बि.ए. - त्रिभुवन विश्वविद्यालय (२०७८)<br>२. बि.बि.एस. - पाटन बहुमुखी क्याम्पस (२०७४)", "order": 4},
                    {"name": "work_experience_details", "label": "कार्य अनुभव (Work Experience details)", "field_type": "textarea", "placeholder": "१. लेखा अधिकृत - सनराइज ट्रेडर्स (२ वर्ष)<br>२. सहायक लेखापाल - एभरेष्ट कर्पोरेसन (३ वर्ष)", "order": 5},
                    {"name": "key_skills", "label": "दक्षता र सिपहरु (Key Skills)", "field_type": "textarea", "placeholder": "१. वित्तीय लेखा प्रणाली र कर व्यवस्थापन<br>२. कम्प्युटर सफ्टवेयर (Tally, MS Excel)<br>३. उत्कृष्ट सञ्चार क्षमता", "order": 6},
                    {"name": "date", "label": "मिति (Current Date)", "field_type": "date", "order": 7},
                    {"name": "signature", "label": "हस्ताक्षर (Signature Image)", "field_type": "signature", "order": 8}
                ]
            },

            # 9. House/Room Rent Agreement
            {
                "category": categories["Legal & Financial"],
                "title": "House/Room Rent Agreement - घर/कोठा बहाल सम्झौता",
                "description": "घरधनी र बहालमा बस्ने पक्ष बीच घर वा कोठा बहालमा लिँदा/दिँदा गरिने कानुनी सम्झौता पत्र।",
                "body_template_file": "rent_agreement.html",
                "fields": [
                    {"name": "agreementDate", "label": "सम्झौता भएको मिति (Agreement Date)", "field_type": "date", "order": 1},
                    {"name": "landlordName", "label": "घरधनीको नाम (Landlord Name)", "field_type": "text", "placeholder": "राम बहादुर थापा", "order": 2},
                    {"name": "landlordCitizenshipNo", "label": "घरधनीको नागरिकता नं. (Landlord Citizenship No.)", "field_type": "text", "placeholder": "१२०३-४५६७", "order": 3},
                    {"name": "landlordAddress", "label": "घरधनीको स्थायी ठेगाना (Landlord Address)", "field_type": "text", "placeholder": "काठमाडौँ, नेपाल", "order": 4},
                    {"name": "tenantName", "label": "बहालमा बस्नेको नाम (Tenant Name)", "field_type": "text", "placeholder": "हरी प्रसाद शर्मा", "order": 5},
                    {"name": "tenantCitizenshipNo", "label": "बहालमा बस्नेको नागरिकता नं. (Tenant Citizenship No.)", "field_type": "text", "placeholder": "५६७८-१२३४", "order": 6},
                    {"name": "tenantAddress", "label": "बहालमा बस्नेको स्थायी ठेगाना (Tenant Address)", "field_type": "text", "placeholder": "पोखरा, नेपाल", "order": 7},
                    {"name": "propertyDistrict", "label": "घर रहेको जिल्ला (Property District)", "field_type": "text", "placeholder": "काठमाडौँ", "order": 8},
                    {"name": "propertyMunicipality", "label": "नगरपालिका/गाउँपालिका (Property Municipality)", "field_type": "text", "placeholder": "काठमाडौँ महानगरपालिका", "order": 9},
                    {"name": "propertyWardNo", "label": "वडा नं. (Property Ward No.)", "field_type": "text", "placeholder": "१०", "order": 10},
                    {"name": "propertyDetails", "label": "बहालमा दिइने विवरण (Property Details)", "field_type": "text", "placeholder": "१ फ्ल्याट (२ कोठा र १ भान्छा)", "order": 11},
                    {"name": "rentAmount", "label": "मासिक बहाल रकम (Rent Amount)", "field_type": "text", "placeholder": "१५,०००", "order": 12},
                    {"name": "rentAmountInWords", "label": "मासिक बहाल रकम अक्षरेपी (Rent in Words)", "field_type": "text", "placeholder": "पन्ध्र हजार रुपैयाँ मात्र", "order": 13},
                    {"name": "purpose", "label": "बहालको प्रयोजन (Purpose)", "field_type": "text", "placeholder": "बसोबास", "order": 14},
                    {"name": "agreementDurationYears", "label": "सम्झौताको अवधि वर्षमा (Duration in Years)", "field_type": "text", "placeholder": "२", "order": 15},
                    {"name": "startDate", "label": "बहाल सुरु हुने मिति (Start Date)", "field_type": "date", "order": 16},
                    {"name": "endDate", "label": "बहाल सकिने मिति (End Date)", "field_type": "date", "order": 17},
                    {"name": "paymentDueDate", "label": "मासिक बहाल बुझाउने गते (Payment Due Date)", "field_type": "text", "placeholder": "५", "order": 18},
                    {"name": "depositAmount", "label": "धरौटी रकम (Deposit Amount)", "field_type": "text", "placeholder": "३०,०००", "order": 19},
                    {"name": "depositInWords", "label": "धरौटी रकम अक्षरेपी (Deposit in Words)", "field_type": "text", "placeholder": "तीस हजार रुपैयाँ मात्र", "order": 20},
                    {"name": "noticePeriodMonths", "label": "सम्झौता तोड्ने पूर्व जानकारी अवधि महिनामा (Notice Period in Months)", "field_type": "text", "placeholder": "३", "order": 21},
                    {"name": "signingDate", "label": "सहीछाप गरेको मिति (Signing Date)", "field_type": "date", "order": 22},
                    {"name": "witness1Name", "label": "साक्षी १ को नाम (Witness 1 Name)", "field_type": "text", "placeholder": "कृष्ण बहादुर जिसी", "order": 23},
                    {"name": "witness1Address", "label": "साक्षी १ को ठेगाना (Witness 1 Address)", "field_type": "text", "placeholder": "ललितपुर, नेपाल", "order": 24},
                    {"name": "witness2Name", "label": "साक्षी २ को नाम (Witness 2 Name)", "field_type": "text", "placeholder": "सविता थापा", "order": 25},
                    {"name": "witness2Address", "label": "साक्षी २ को ठेगाना (Witness 2 Address)", "field_type": "text", "placeholder": "भक्तपुर, नेपाल", "order": 26},
                    {"name": "signature", "label": "घरधनीको हस्ताक्षर (Signature Image)", "field_type": "signature", "order": 27}
                ]
            },

            # 10. Loan Agreement / Promissory Note
            {
                "category": categories["Legal & Financial"],
                "title": "Loan Agreement / Promissory Note - लेनदेन तमसुक",
                "description": "साहु र ऋणी बीच गरिने ऋण लेनदेन सम्झौता (तमसुक) ढाँचा।",
                "body_template_file": "loan_promissory.html",
                "fields": [
                    {"name": "agreementDate", "label": "तमसुक भएको मिति (Agreement Date)", "field_type": "date", "order": 1},
                    {"name": "lenderName", "label": "ऋण दिनेको नाम (Lender Name)", "field_type": "text", "placeholder": "हरी प्रसाद भट्टराई", "order": 2},
                    {"name": "lenderAddress", "label": "ऋण दिनेको ठेगाना (Lender Address)", "field_type": "text", "placeholder": "काठमाडौँ, नेपाल", "order": 3},
                    {"name": "lenderCitizenshipNo", "label": "ऋण दिनेको नागरिकता नं. (Lender Citizenship No.)", "field_type": "text", "placeholder": "३४५६-७८९०", "order": 4},
                    {"name": "borrowerName", "label": "ऋण लिनेको नाम (Borrower Name)", "field_type": "text", "placeholder": "कृष्ण बहादुर कार्की", "order": 5},
                    {"name": "borrowerAddress", "label": "ऋण लिनेको ठेगाना (Borrower Address)", "field_type": "text", "placeholder": "पोखरा, नेपाल", "order": 6},
                    {"name": "borrowerCitizenshipNo", "label": "ऋण लिनेको नागरिकता नं. (Borrower Citizenship No.)", "field_type": "text", "placeholder": "७८९०-१२३४", "order": 7},
                    {"name": "purpose", "label": "ऋण लिनुको प्रयोजन (Purpose)", "field_type": "text", "placeholder": "घर व्यवहार र व्यापार विस्तार", "order": 8},
                    {"name": "loanAmount", "label": "ऋण रकम रु. (Loan Amount)", "field_type": "text", "placeholder": "५,००,०००", "order": 9},
                    {"name": "loanAmountInWords", "label": "ऋण रकम अक्षरेपी (Loan Amount in Words)", "field_type": "text", "placeholder": "पाँच लाख रुपैयाँ मात्र", "order": 10},
                    {"name": "repaymentDuration", "label": "ऋण चुक्ता गर्ने अवधि (Repayment Duration)", "field_type": "text", "placeholder": "२ वर्ष", "order": 11},
                    {"name": "repaymentDueDate", "label": "ऋण चुक्ता गर्ने अन्तिम मिति (Repayment Due Date)", "field_type": "date", "order": 12},
                    {"name": "interestRate", "label": "वार्षिक ब्याजदर प्रतिशत (Interest Rate %)", "field_type": "text", "placeholder": "१२", "order": 13},
                    {"name": "collateralDetails", "label": "धितोको विवरण (Collateral Details)", "field_type": "text", "placeholder": "ललितपुर जिल्ला कित्ता नं. ४५६ को जग्गा र घर", "order": 14},
                    {"name": "witness1Name", "label": "साक्षी १ को नाम (Witness 1 Name)", "field_type": "text", "placeholder": "रामशरण सिङ्खडा", "order": 15},
                    {"name": "witness1Address", "label": "साक्षी १ को ठेगाना (Witness 1 Address)", "field_type": "text", "placeholder": "काठमाडौँ, नेपाल", "order": 16},
                    {"name": "witness2Name", "label": "साक्षी २ को नाम (Witness 2 Name)", "field_type": "text", "placeholder": "उर्मिला देवी श्रेष्ठ", "order": 17},
                    {"name": "witness2Address", "label": "साक्षी २ को ठेगाना (Witness 2 Address)", "field_type": "text", "placeholder": "ललितपुर, नेपाल", "order": 18},
                    {"name": "agreementYear", "label": "तमसुकको सम्बत् साल (Nepali Year)", "field_type": "text", "placeholder": "२०८३", "order": 19},
                    {"name": "agreementMonth", "label": "तमसुकको महिना (Nepali Month)", "field_type": "text", "placeholder": "जेठ", "order": 20},
                    {"name": "agreementDay", "label": "तमसुकको गते (Nepali Day)", "field_type": "text", "placeholder": "१५", "order": 21},
                    {"name": "agreementDayOfWeek", "label": "गतेको बार (Day of Week)", "field_type": "text", "placeholder": "बिहीबार", "order": 22},
                    {"name": "signature", "label": "साहुको हस्ताक्षर (Signature)", "field_type": "signature", "order": 23}
                ]
            },

            # 11. Recommendation for New Electricity Line Connection
            {
                "category": categories["Ward Office"],
                "title": "New Electricity Line Connection Recommendation - नयाँ विद्युत लाईन जडान सिफारिस",
                "description": "वडा कार्यालयबाट नयाँ विद्युत लाईन (मीटर) जडानका लागि सिफारिस पत्र लिन दिइने औपचारिक निवेदन।",
                "body_template_file": "electricity_recommendation.html",
                "fields": [
                    {"name": "date", "label": "निवेदन मिति (Date)", "field_type": "date", "order": 1},
                    {"name": "wardOfficeName", "label": "सिफारिस पाउने वडा नं. (Ward Office Name/No.)", "field_type": "text", "placeholder": "१०", "order": 2},
                    {"name": "municipalityName", "label": "सिफारिस पाउने न.पा./गा.वि.स. (Municipality Name)", "field_type": "text", "placeholder": "काठमाडौँ महानगरपालिका", "order": 3},
                    {"name": "applicantDistrict", "label": "निवेदकको स्थायी जिल्ला (Applicant District)", "field_type": "text", "placeholder": "काठमाडौँ", "order": 4},
                    {"name": "applicantMunicipality", "label": "निवेदकको स्थायी न.पा./गा.वि.स. (Applicant Municipality)", "field_type": "text", "placeholder": "काठमाडौँ महानगरपालिका", "order": 5},
                    {"name": "applicantWardNo", "label": "निवेदकको स्थायी वडा नं. (Applicant Ward No.)", "field_type": "text", "placeholder": "१०", "order": 6},
                    {"name": "applicantName", "label": "निवेदकको पूरा नाम (Applicant Name)", "field_type": "text", "placeholder": "राम बहादुर थापा", "order": 7},
                    {"name": "landRegistryOffice", "label": "जग्गा दर्ता प्रमाणित मालपोत कार्यालय (Land Registry Office)", "field_type": "text", "placeholder": "डिल्लीबजार", "order": 8},
                    {"name": "landMunicipality", "label": "जग्गा रहेको न.पा./गा.वि.स. (Land Municipality)", "field_type": "text", "placeholder": "काठमाडौँ महानगरपालिका", "order": 9},
                    {"name": "landWardNo", "label": "जग्गा रहेको वडा नं. (Land Ward No.)", "field_type": "text", "placeholder": "१०", "order": 10},
                    {"name": "plotNo", "label": "कित्ता नं. (Plot No. / Kitta No.)", "field_type": "text", "placeholder": "४५६", "order": 11},
                    {"name": "area", "label": "जग्गाको क्षेत्रफल (Area)", "field_type": "text", "placeholder": "०-४-०-० (चार आना)", "order": 12},
                    {"name": "neaBranchOffice", "label": "नेपाल विद्युत प्राधिकरण शाखा कार्यालय (NEA Branch Office)", "field_type": "text", "placeholder": "बानेश्वर", "order": 13},
                    {"name": "neaBranchDistrict", "label": "विद्युत प्राधिकरण रहेको जिल्ला (NEA Branch District)", "field_type": "text", "placeholder": "काठमाडौँ", "order": 14},
                    {"name": "submitterName", "label": "निवेदकको नामथर (Submitter Name)", "field_type": "text", "placeholder": "राम बहादुर थापा", "order": 15},
                    {"name": "submitterAddress", "label": "निवेदकको ठेगाना (Submitter Address)", "field_type": "text", "placeholder": "काठमाडौँ, बानेश्वर", "order": 16},
                    {"name": "submitterPhone", "label": "सम्पर्क फोन/मोवाईल (Submitter Phone)", "field_type": "text", "placeholder": "९८४१२३४५६७", "order": 17},
                    {"name": "signature", "label": "निवेदकको हस्ताक्षर (Signature)", "field_type": "signature", "order": 18}
                ]
            }
        ]

        # 3. Create Templates and Fields
        for t_data in templates_data:
            # Read template body from raw html file
            raw_file_name = t_data["body_template_file"]
            file_path = os.path.join(templates_raw_dir, raw_file_name)
            
            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    body_template = f.read().strip()
            except FileNotFoundError:
                self.stdout.write(self.style.ERROR(f"Raw template file {raw_file_name} not found at {file_path}!"))
                continue

            template, created = DocumentTemplate.objects.get_or_create(
                title=t_data["title"],
                defaults={
                    "category": t_data["category"],
                    "description": t_data["description"],
                    "body_template": body_template
                }
            )
            if not created:
                # Update existing template's content
                template.body_template = body_template
                template.description = t_data["description"]
                template.category = t_data["category"]
                template.save()
                self.stdout.write(f"Template '{template.title}' updated.")
            else:
                self.stdout.write(f"Template '{template.title}' created.")

            # Clear old fields to avoid duplicates or orphaned fields during re-seeding
            template.fields.all().delete()

            # Create Fields for this template
            for f_data in t_data["fields"]:
                field = TemplateField.objects.create(
                    template=template,
                    name=f_data["name"],
                    label=f_data["label"],
                    field_type=f_data["field_type"],
                    placeholder=f_data.get("placeholder", ""),
                    choices_text=f_data.get("choices_text", ""),
                    order=f_data["order"]
                )
                self.stdout.write(f"  -> Field '{field.label}' added.")

        self.stdout.write(self.style.SUCCESS("Database seeding completed successfully! All templates and fields are ready."))

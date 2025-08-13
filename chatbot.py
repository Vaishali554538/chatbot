import json
import nltk
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer

nltk.download('punkt', quiet=True)

class AdmissionChatBot:
    def __init__(self):
        self.ps = PorterStemmer()
        self.load_knowledge_base("knowledge_base.json")
        self.context = {}

    def load_knowledge_base(self, filepath):
        with open(filepath, encoding='utf-8') as f:
            self.knowledge = json.load(f)

    def preprocess(self, text):
        tokens = word_tokenize(text.lower())
        return [self.ps.stem(token) for token in tokens if token.isalnum()]

    def match_intent(self, query):
        tokens = self.preprocess(query)
        intent_keywords = {
            "deadlines": ["deadlin", "last", "date", "close", "due"],
            "eligibility": ["eligib", "qualif", "criteria", "require", "exam"],
            "fees": ["fee", "tuit", "cost", "price", "charg", "amount", "rs"],
            "contact": ["contact", "email", "phone", "reach", "helpdesk", "call"],
            "programs": ["program", "course", "mca", "special", "subject", "field"],
            "installments": ["install", "payment", "split", "part", "plan"],
            
            "admission_process": ["apply", "application", "procedure", "steps", "process", "how to apply", "form", "registration",
        "submission", "documents", "interview", "selection", "application fee", "application status",
        "admit card", "result", "merit list", "counselling", "verification"],
    

           "scholarships": [ "scholarship", "financial aid", "grant", "funding", "award", "eligibility for scholarship",
        "how to apply scholarship", "merit-based", "need-based", "application deadline",
        "amount", "renewal", "criteria", "benefits", "concession", "stipend"],
    

          "campus_facilities": ["hostel", "library", "labs", "sports", "canteen", "wifi", "transport", "infrastructure",
        "accommodation", "medical", "security", "facilities", "student support", "clubs",
        "gym", "cafeteria", "auditorium", "parking", "bank", "postal"],
    

        "placement": ["placement", "job", "internship", "career", "companies", "recruitment", "alumni",
        "salary", "placement cell", "interview", "training", "job fair", "career counseling",
        "employment rate", "industry tie-up"],
    

        "faculty": ["faculty", "professor", "teacher", "instructor", "mentor", "staff", "experience", "qualification",
        "research", "publications", "contact faculty", "head of department", "guest lectures"],
    
        "accreditation": ["accreditation", "approval", "recognition", "affiliation", "rank", "rating",
        "NAAC", "NBA", "UGC", "AICTE", "recognised", "certified"],
    

       "events": ["events", "seminar", "conference", "workshop", "webinar", "guest lecture",
        "sports day", "cultural fest", "annual day", "calendar", "upcoming", "activities"]
    


        }

        for intent, keywords in intent_keywords.items():
            if any(word in tokens for word in keywords):
                return intent
        return None

    def generate_response(self, intent):
        if intent in self.knowledge:
            return self.knowledge[intent]
        return ("I'm here to help with MCA admissions. You can ask about: "
                "deadlines, eligibility, fees, programs, contact info, or installments.")

    def handle_query(self, query):
        intent = self.match_intent(query)
        print(f"Detected intent:{intent}")
        response = self.generate_response(intent)
        self.log_conversation(query, response, intent)
        return response

    def log_conversation(self, query, response, intent):
        with open("conversation_log.txt", "a", encoding='utf-8') as f:
            f.write(f"User: {query}\nIntent: {intent}\nBot: {response}\n\n")

knowledge_base = {
        "deadlines": "MCA admissions close on September 30, 2025. Late applications are accepted until October 15 with a late fee.",
        "eligibility": "Eligibility: Bachelor's degree with at least 50% marks and a valid entrance exam score.",
        "fees": "The total tuition fee is ₹1,20,000 per year. Scholarships are offered to the top 10% scorers.",
        "contact": "Email: mcaadmission@spcputtur.ac.in | Phone: +91-9480010171",
        "programs": "We offer MCA programs with specializations in AI, Cybersecurity, and Data Science.",
        

       "admission_process": "Admission involves filling out the online application, uploading required documents, "
        "paying the application fee, and clearing the entrance exam. Selected candidates will be called for an interview.",
    
    

       "scholarships": "Scholarships are available for meritorious students scoring above 85% in their qualifying exams or entrance test. "
        "Need-based financial aid is also available upon application.",
    

      "campus_facilities": "Our campus features hostels with 24/7 security, a fully stocked library, computer labs, sports grounds, "
        "Wi-Fi across the campus, medical facilities, and a student activity center.",
    

      "placement": "The placement cell organizes training and campus interviews. Leading IT companies visit for recruitment. "
        "Average salary packages have increased consistently over the years.",
    

      "faculty":  "Our faculty members are highly qualified with PhDs and extensive industry experience. "
        "They regularly publish research papers and conduct workshops.",
    

      "accreditation":  "Our MCA program is accredited by NAAC and approved by AICTE and UGC. We maintain high educational standards.",
    

      "events": "The institute conducts various events including technical seminars, workshops, cultural festivals, "
        "sports meets, and guest lectures throughout the year.",
    
}

    
with open("knowledge_base.json", "w", encoding='utf-8') as f:
        json.dump(knowledge_base, f, ensure_ascii=False, indent=4)

bot = AdmissionChatBot()
print("\n Admission Bot: Hi! Ask me about MCA admissions. (type 'quit' to exit)\n")
    
while True:
        user_input = input("You: ")
        if user_input.strip().lower() in ['quit', 'exit']:
            print(" Bot: Thank you! Feel free to reach out if you have more questions.")
            break
        print (" Bot:",bot.handle_query(user_input))
        


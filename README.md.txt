 MCA Admission ChatBot 🤖🎓

A simple rule-based chatbot designed to assist users with queries related to MCA (Master of Computer Applications) admissions. This bot can handle questions about admission deadlines, eligibility, fees, programs, faculty, placements, scholarships, and more.



  Features

 Detects user intent using keyword-based matching with stemming.
 Answers queries related to:
   Admission deadlines
   Eligibility criteria
   Fee structure
   Application process
   Scholarships
   Campus facilities
   Faculty details
   Placements
   Events and seminars
   Contact details
   Accreditation
Logs each conversation to a text file.
 Customizable knowledge base stored in JSON format.



 🛠️ Setup Instructions

 1. Clone the repository or download the files
```bash
git clone https://github.com/your-username/mca-admission-chatbot.git
cd mca-admission-chatbot
2. Install required Python packages
Make sure Python 3.x is installed.

Install the required libraries:
pip install nltk
3. Download NLTK tokenizer data
The code includes:

python
Copy
Edit
nltk.download('punkt', quiet=True)
This ensures that the tokenizer is available at runtime.

🚀 How to Run
python chatbot.py
Once running, the bot will greet you:


📑 Sample Interaction
You: What is the last date to apply?
Detected intent: deadlines

Bot: MCA admissions close on September 30, 2025. Late applications are accepted until October 15 with a late fee.
📜 License
This project is for educational use. Feel free to modify and enhance it for your institution or personal learning.


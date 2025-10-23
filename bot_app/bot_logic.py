from django.db.models import Q
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from .models import FAQ
from django.templatetags.static import static

# -----------------------------
# 🔹 Global Variables
# -----------------------------
VECTORIZER = None
TFIDF_MATRIX = None
FAQ_ANSWERS = []
FAQ_QUESTIONS = []
CONFIDENCE_THRESHOLD = 0.35  # Minimum similarity score for TF-IDF


# -----------------------------
# 🔹 Initialize Knowledge Base
# -----------------------------
def initialize_knowledge_base() -> None:
    """
    Loads all FAQ data from the database and builds the TF-IDF matrix.
    This runs once via AppConfig.ready() for efficiency.
    """
    global VECTORIZER, TFIDF_MATRIX, FAQ_ANSWERS, FAQ_QUESTIONS

    faqs = FAQ.objects.all().order_by("id")

    if not faqs.exists():
        print("⚠️ Warning: FAQ database is empty. Chatbot will use fallback responses.")
        return

    corpus = []
    FAQ_ANSWERS = []
    FAQ_QUESTIONS = []

    for faq in faqs:
        text = f"{faq.question_text or ''} {faq.keywords or ''}".strip()
        corpus.append(text)
        FAQ_QUESTIONS.append(faq.question_text or "")
        FAQ_ANSWERS.append(faq.answer_text or "")

    VECTORIZER = TfidfVectorizer(max_df=0.8, stop_words="english", lowercase=True)
    TFIDF_MATRIX = VECTORIZER.fit_transform(corpus)

    print(f"✅ Knowledge Base Loaded: {len(corpus)} FAQs | {TFIDF_MATRIX.shape[1]} unique terms.")


# -----------------------------
# 🔹 Building Info Lookup
# -----------------------------
def get_building_info(user_message: str):
    """
    Detects if user is asking about a specific building
    and returns info with departments and image path.
    """
    message = user_message.lower().replace(" ", "")

    building_data = {
        "boys hostel": {
            "name": "Boys’ Hostel Block",
            "departments": ["Boys’ Hostel"],
            "image": static("images/boys_hostel.jpg")
        },
        "girls hostel": {
            "name": "Girls’ Hostel Block",
            "departments": ["Girls’ Hostel"],
            "image": static("images/hostel.jpg")
        },
        "hostel": {
            "name": "Hostel Block",
            "departments": ["General Hostel Area"],
            "image": static("images/hostel.jpg")
        },
        "building a": {
            "name": "Building A",
            "departments": [
                "Mechanical Engineering",
                "Civil Engineering",
                "Electrical and Electronics (EEE)",
                "Electronics and Communication (ECE)"
            ],
            "image": static("images/building_a.jpg")
        },
        "building b": {
            "name": "Building B",
            "departments": ["Computer Science", "Robotics"],
            "image": static("images/building_b.jpg")
        },
        "building c": {
            "name": "Building C",
            "departments": [
                "Main College Office",
                "Principal’s Office",
                "Administrative Section"
            ],
            "image": static("images/building_c.jpg")
        },
        "building d": {
            "name": "Building D",
            "departments": [
                "Civil Engineering",
                "Environmental Engineering",
                "Building Management"
            ],
            "image": static("images/buildingd.jpg")
        },
    }

    # Sort keys by length to prioritize more specific matches
    for key in sorted(building_data.keys(), key=lambda k: -len(k.replace(" ", ""))):
        if key.replace(" ", "") in message:
            return building_data[key]

    return None


# -----------------------------
# 🔹 Person Info Lookup
# -----------------------------
def get_person_info(user_message: str):
    """
    Matches user input to known faculty/administrative roles (Principal, HODs, etc.)
    using flexible keyword matching.
    """
    message = user_message.lower().strip()

    people_data = {
        # Principal & Vice Principal
        "principal": {
            "name": "Dr. Amar Nishad T.M",
            "role": "Principal, KMEA Engineering College",
            "image": static("images/principal_k.png")
        },
        "vice principal": {
            "name": "Dr. Rekha Lakshmanan",
            "role": "Vice Principal, KMEA Engineering College",
            "image": static("images/vice_principal.jpg")
        },
        "administrative officer": {
            "name": "Veena K Viswam",
            "role": "Administrative Officer",
            "image": static("images/ao.jpg")
        },

        # MCA / Computer Application
        "mca": {
            "name": "Dr. Benazir K K",
            "role": "HOD, Master of Computer Application",
            "image": static("images/hod_mca.jpg")
        },
        "computer application": {
            "name": "Dr. Benazir K K",
            "role": "HOD, Master of Computer Application",
            "image": static("images/hod_mca.jpg")
        },

        # CSE
        "cse": {
            "name": "Dr. Rafeek T",
            "role": "HOD, Computer Science and Engineering",
            "image": static("images/hod_cse.webp")
        },
        "computer science": {
            "name": "Dr. Rafeek T",
            "role": "HOD, Computer Science and Engineering",
            "image": static("images/hod_cse.webp")
        },

        # EEE
        "eee": {
            "name": "Dr. Reena Sebastian",
            "role": "HOD, Electrical and Electronics Engineering",
            "image": static("images/hod_eee.jpg")
        },
        "electrical electronics engineering": {
            "name": "Dr. Reena Sebastian",
            "role": "HOD, Electrical and Electronics Engineering",
            "image": static("images/hod_eee.jpg")
        },
        "electrical engineering": {
            "name": "Dr. Reena Sebastian",
            "role": "HOD, Electrical and Electronics Engineering",
            "image": static("images/hod_eee.jpg")
        },

        # Civil
        "civil": {
            "name": "Dr. Biji C Thomas",
            "role": "HOD, Civil Engineering",
            "image": static("images/hod_ce.jpg")
        },
        "civil engineering": {
            "name": "Dr. Biji C Thomas",
            "role": "HOD, Civil Engineering",
            "image": static("images/hod_ce.jpg")
        },

        # Robotics
        "robotics": {
            "name": "Dr. Sangeetha",
            "role": "HOD, Robotics and Automation",
            "image": static("images/hod_ra.jpg")
        },
        "robotics and automation": {
            "name": "Dr. Sangeetha",
            "role": "HOD, Robotics and Automation",
            "image": static("images/hod_ra.jpg")
        },
                # Safety and Fire Engineering
        "safety and fire engineering": {
            "name": "RIJUL M",
            "role": "HOD, Safety and Fire Engineering",
            "image": static("images/hod_sfe.jpg")
        },
        "sfe": {
            "name": "RIJUL M",
            "role": "HOD, Safety and Fire Engineering",
            "image": static("images/hod_sfe.jpg")
        },

        # AI and Data Science
        "ai and data science": {
            "name": "Abeera VP",
            "role": "HOD, AI and Data Science",
            "image": static("images/hod_ai.jpg")
        },

        # Mechanical Engineering
        "mechanical engineering": {
            "name": "Dr Leera Raju",
            "role": "HOD, Mechanical Engineering",
            "image": static("images/hod_me.jpg")
        },
        "mechanical": {
            "name": "Dr Leera Raju",
            "role": "HOD, Mechanical Engineering",
            "image": static("images/hod_me.jpg")
        },

        # Basic Science and Humanities
        "basic science and humanities": {
            "name": "Bita T Rajendran",
            "role": "HOD, Basic Science and Humanities",
            "image": static("images/hod_bsh.jpg")
        },
        "basic science": {
            "name": "Bita T Rajendran",
            "role": "HOD, Basic Science and Humanities",
            "image": static("images/hod_bsh.jpg")
        },
        "bsh": {
            "name": "Bita T Rajendran",
            "role": "HOD, Basic Science and Humanities",
            "image": static("images/hod_bsh.jpg")
        },

        # Physical Education
        "physical education": {
            "name": "Kannan R Ramesh",
            "role": "HOD, Physical Education",
            "image": static("images/hod_pe.jpg")
        },
        "pse": {
            "name": "Kannan R Ramesh",
            "role": "HOD, Physical Education",
            "image": static("images/hod_pe.jpg")
        }

    }

    # Prioritize longer keys first for more accurate match
    for key in sorted(people_data.keys(), key=lambda k: -len(k)):
        if key in message:
            return people_data[key]

    return None


# -----------------------------
# 🔹 Main Chatbot Logic
# -----------------------------
def get_bot_response(user_input: str) -> dict:
    """
    Returns chatbot response based on the query.
    Priority: Building Info → Person Info → TF-IDF FAQ match.
    """
    global VECTORIZER, TFIDF_MATRIX, FAQ_ANSWERS, CONFIDENCE_THRESHOLD

    if not user_input.strip():
        return {"response": "Please type a valid question.", "confidence": 0.0}

    # 1️⃣ Building Info
    building_info = get_building_info(user_input)
    if building_info:
        return {
            "response": f"{building_info['name']} contains the following departments: {', '.join(building_info['departments'])}.",
            "confidence": 0.9,
            "image": building_info["image"]
        }

    # 2️⃣ Person Info
    person_info = get_person_info(user_input)
    if person_info:
        return {
            "response": f"{person_info['name']} is the {person_info['role']}.",
            "confidence": 0.95,
            "image": person_info["image"]
        }

    # 3️⃣ TF-IDF Based Answer
    if VECTORIZER is None or TFIDF_MATRIX is None:
        return {"response": "Sorry, the knowledge base isn't available.", "confidence": 0.0}

    user_vector = VECTORIZER.transform([user_input])
    similarity_scores = cosine_similarity(user_vector, TFIDF_MATRIX)

    best_index = similarity_scores.argmax()
    best_score = similarity_scores[0, best_index]

    if best_score >= CONFIDENCE_THRESHOLD:
        response = {
            "response": FAQ_ANSWERS[best_index],
            "confidence": round(float(best_score), 4)
        }

        # Optionally add building image if matched question relates to building
        building_hint = get_building_info(FAQ_QUESTIONS[best_index])
        if building_hint:
            response["image"] = building_hint["image"]

        return response

    # No confident match
    return {
        "response": "I'm sorry, I couldn't find a confident answer. Could you please rephrase your question?",
        "confidence": round(float(best_score), 4)
    }

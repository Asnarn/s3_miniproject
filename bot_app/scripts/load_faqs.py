import csv
from bot_app.models import FAQ
from django.conf import settings
import os

def run():
    print("--- Starting FAQ Data Load ---")
    
    # 1️⃣ Clear existing data to prevent duplicates
    FAQ.objects.all().delete()
    
    # Path to the knowledge base CSV
    csv_path = os.path.join(settings.BASE_DIR, 'knowledge_base.csv')
    
    try:
        with open(csv_path, mode='r', encoding='utf-8') as file:
            # Use ':' as delimiter
            reader = csv.reader(file, delimiter=':')
            
            for row in reader:
                # Skip empty rows or comment lines
                if not row or row[0].strip().startswith('#'):
                    continue
                
                # Skip header row
                if row[0].strip().lower().startswith('question_text'):
                    continue
                
                # Ensure row has at least 3 fields (question, answer, keywords)
                if len(row) < 3:
                    print(f"Skipping incomplete row: {row}")
                    continue
                
                # Extract fields
                question = row[0].strip()
                answer = row[1].strip()
                keywords = row[2].strip()
                image = row[3].strip() if len(row) > 3 else ""  # Optional
                
                if not question or not answer:
                    print(f"Skipping row with blank required fields: {row}")
                    continue
                
                # Create FAQ entry
                FAQ.objects.create(
                    question_text=question,
                    answer_text=answer,
                    keywords=keywords,
                    image=image
                )
        
        print(f"✅ Successfully loaded {FAQ.objects.count()} FAQ entries.")

    except FileNotFoundError:
        print(f"Error: knowledge_base.csv not found at {csv_path}")
    except Exception as e:
        print(f"💥 An unexpected error occurred during import: {e}")

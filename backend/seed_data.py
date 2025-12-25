import firebase_admin
from firebase_admin import credentials
from firebase_admin import firestore
import random
import os

# Mock Data Generation
def generate_student_data(num_students=20):
    names = ["Aarav", "Vivaan", "Aditya", "Vihaan", "Arjun", "Sai", "Reyansh", "Ayaan", "Krishna", "Ishaan",
             "Diya", "Saanvi", "Ananya", "Aadhya", "Pari", "Anika", "Navya", "Angel", "Myra", "Sara"]
    grades = ["5th", "6th", "7th", "8th", "9th", "10th"]
    performance = ["Excellent", "Good", "Average", "Needs Improvement"]
    
    students = []
    for i in range(num_students):
        student = {
            "name": names[i % len(names)] + f" {chr(65 + i//len(names))}", # Ensure unique names if > 20
            "age": random.randint(10, 16),
            "grade": random.choice(grades),
            "attendance": random.randint(60, 100),
            "performance": random.choice(performance),
            "remarks": "Active participant in class." if random.random() > 0.5 else "Needs to focus more on homework."
        }
        students.append(student)
    return students

def seed_database():
    # Check for credentials
    cred_path = "serviceAccountKey.json"
    if not os.path.exists(cred_path):
        print(f"Error: {cred_path} not found. Please place your Firebase Admin SDK key in the backend directory.")
        print("Skipping actual Firestore write. Generated data preview:")
        data = generate_student_data(5)
        for d in data:
            print(d)
        return

    try:
        cred = credentials.Certificate(cred_path)
        firebase_admin.initialize_app(cred)
        db = firestore.client()
        
        students = generate_student_data()
        collection_ref = db.collection("students")
        
        print(f"Seeding {len(students)} students into Firestore...")
        for student in students:
            # Use name as ID or auto-generate
            collection_ref.add(student)
            
        print("Database seeded successfully!")
        
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    seed_database()

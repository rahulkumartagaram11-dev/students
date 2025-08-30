import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

# Sample dataset: Symptoms and diseases (You can expand this later)
data = {
    'fever': [1, 0, 1, 0, 1],
    'cough': [1, 0, 1, 1, 1],
    'fatigue': [1, 0, 1, 1, 0],
    'headache': [1, 1, 0, 0, 1],
    'disease': ['Flu', 'Healthy', 'Flu', 'Cold', 'Covid']
}

# Load dataset
df = pd.DataFrame(data)

# Features and labels
X = df.drop('disease', axis=1)
y = df['disease']

# Train model
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Welcome message
print("🧠 Welcome to HealthAI – Your Intelligent Healthcare Assistant")
print("Type 'predict' to diagnose disease based on symptoms.")
print("Type 'advice' for general health support.")
print("Type 'exit' to quit.")

# Assistant loop
while True:
    user_input = input("\n👤 You: ").strip().lower()

    if user_input == "predict":
        try:
            print("🤖 Please answer with 1 (yes) or 0 (no):")
            fever = int(input("Do you have fever? "))
            cough = int(input("Do you have cough? "))
            fatigue = int(input("Do you feel fatigued? "))
            headache = int(input("Do you have headache? "))
            symptoms = [[fever, cough, fatigue, headache]]
            prediction = model.predict(symptoms)
            print(f"🩺 Predicted Disease: {prediction[0]}")
        except:
            print("⚠️ Invalid input. Please enter 1 or 0 only.")

    elif user_input == "advice":
        print("🩺 General Advice: Stay hydrated, eat balanced meals, rest well, and avoid stress.")
        print("For serious symptoms, consult a healthcare professional.")

    elif user_input == "exit":
        print("👋 Take care! HealthAI is always here for you.")
        break

    else:
        print("🤖 Sorry, I didn't understand. Type 'predict', 'advice', or 'exit'.")

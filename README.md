# Sparse Planetary Project

This project consists of a FastAPI backend and a React Native (Expo) mobile application, integrated with Firebase.

## Prerequisites
- Node.js & npm/yarn
- Python 3.10+
- Expo CLI (`npm install -g expo-cli`)

---

## 1. Backend Setup

The backend is built with FastAPI and uses the Firebase Admin SDK.

### Virtual Environment
Ensure you have a virtual environment set up:
```powershell
python -m venv venv
.\venv\Scripts\activate
```

### Dependencies
Install the required Python packages (including the specific Langchain fix):
```powershell
pip install -r backend/requirements.txt
```
*Note: If you encounter issues, ensure you are using the dependencies specified in the repository which handles recent Langchain version compatibility.*

### Firebase Admin Setup
1. Go to [Firebase Console](https://console.firebase.google.com/) > Project Settings > Service accounts.
2. Generate a new private key.
3. Rename the downloaded JSON file to `serviceAccountKey.json`.
4. Place it in the `backend/` directory:
   `backend/serviceAccountKey.json`

### Environment Variables
Create a `.env` file in `backend/` (see `.env.example`) and add your API keys:
```
GOOGLE_API_KEY=your_gemini_key
# or
OPENAI_API_KEY=your_openai_key
```

### Running the Server
```powershell
# From root directory
.\venv\Scripts\activate
cd backend
uvicorn main:app --reload --port 8000
```
Server will be running at `http://127.0.0.1:8000`.

---

## 2. Mobile App Setup

The frontend is a React Native app using Expo.

### Installation
Navigate to the mobile app directory and install dependencies:
```powershell
cd mobile-app
npm install
npx expo install firebase
```

### Firebase Client Setup
1. Go to [Firebase Console](https://console.firebase.google.com/).
2. Register a **Web App** (Expo uses the JS SDK).
3. Copy the `firebaseConfig` object.
4. Create a file `mobile-app/firebaseConfig.js`:

```javascript
import { initializeApp } from "firebase/app";
import { getFirestore } from "firebase/firestore";

const firebaseConfig = {
  apiKey: "YOUR_API_KEY",
  authDomain: "YOUR_PROJECT.firebaseapp.com",
  projectId: "YOUR_PROJECT_ID",
  storageBucket: "YOUR_PROJECT.appspot.com",
  messagingSenderId: "...",
  appId: "..."
};

const app = initializeApp(firebaseConfig);
export const db = getFirestore(app);
```

### Running the App
```powershell
cd mobile-app
npx expo start
```
- Press `a` for Android Emulator.
- Press `w` for Web.
- Scan the QR code with Expo Go on your physical device.

---

## 3. Integration

- The **Mobile App** communicates directly with Firebase Firestore for real-time data using the client SDK.
- The **Backend** uses the Admin SDK for privileged operations and potentially handles RAG/AI tasks.
- Ensure both are connected to the same Firebase Project ID.

# Quick Start Guide - Patient Registration System

## ⚡ Get Started in 5 Minutes

Follow these steps to get the application running quickly.

## 🔧 Prerequisites

Make sure you have:
1. **Python 3.8+** installed - [Download here](https://www.python.org/downloads/)
2. **MongoDB** running - [Download Community Edition](https://www.mongodb.com/try/download/community)
3. **Git** (optional) - [Download here](https://git-scm.com/)

## 🚀 Quick Start (Windows)

### 1. Open Command Prompt

Press `Win + R`, type `cmd`, and press Enter.

### 2. Navigate to Project Directory

```bash
cd C:\Users\moham\OneDrive\Desktop\patient_registration
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

```bash
venv\Scripts\activate
```

You should see `(venv)` at the beginning of the command line.

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Verify MongoDB is Running

Open a new Command Prompt and run:

```bash
mongosh
```

If you see a connection message, MongoDB is running. Type `exit` to close.

### 7. Run the Application

Back in the first Command Prompt (with venv activated), run:

```bash
python app.py
```

You should see:
```
50 Patient Registration System
==================================================
Flask app is running on http://localhost:5000
==================================================
```

### 8. Open in Browser

Open your web browser and go to: **http://localhost:5000**

## 🎉 Success!

Congratulations! Your application is now running. You can:

- ✅ Register new patients
- ✅ View all patients
- ✅ Search for patients
- ✅ Edit patient information
- ✅ Delete patient records

## 🛑 To Stop the Application

In the Command Prompt where the app is running, press: `Ctrl + C`

## 📋 Common Issues & Solutions

### Issue: "MongoDB Connection Error"

**Solution:** Start MongoDB
1. Open Command Prompt
2. Run: `mongod`
3. Keep this window open while running the Flask app

### Issue: "Port 5000 is already in use"

**Solution:** Kill the process or change port
- Change port in `app.py` line 156 from `port=5000` to `port=5001`

### Issue: "ModuleNotFoundError: No module named 'flask'"

**Solution:** Install dependencies
```bash
pip install -r requirements.txt
```

### Issue: Virtual environment not activating

Try this command instead:
```bash
. venv\Scripts\activate
```

## 🔄 Next Time You Run

When you want to run the app again:

1. Open Command Prompt
2. Navigate to project: `cd C:\Users\moham\OneDrive\Desktop\patient_registration`
3. Activate venv: `venv\Scripts\activate`
4. Make sure MongoDB is running
5. Run: `python app.py`
6. Open browser: `http://localhost:5000`

## 📚 Full Documentation

For detailed documentation, see [README.md](README.md)

## ✨ Features Available

| Feature | How to Access |
|---------|--------------|
| Register Patient | Click "Add Patient" in navigation |
| View Patients | Click "View Patients" in navigation |
| Search Patient | Click "Search" in navigation |
| Edit Patient | Click pencil icon on patient row |
| Delete Patient | Click trash icon on patient row |
| Patient Details | Click eye icon on patient row |

## 💡 Tips

- If MongoDB isn't running, the app will show a connection error but still start
- Patients will be saved once MongoDB is running
- Use Chrome, Firefox, or Edge for best experience
- The app includes form validation - try leaving fields empty

## 🔐 Test Data

Try registering with this sample:
- Name: **John Doe**
- Age: **35**
- Gender: **Male**
- Phone: **03001234567**
- Disease: **Diabetes**
- Address: **123 Main Street, City**

## 📞 Need Help?

1. Check the **Troubleshooting** section in README.md
2. Verify MongoDB is running
3. Check if Python packages are installed
4. Look at browser console (F12) for errors

## 🚀 Ready?

Let's go! Follow the 8 steps above and you'll have the app running in minutes.

---

**Created:** 2026-03-18  
**For:** Beginner-friendly setup

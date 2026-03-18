# Patient Registration System

A complete patient registration web application built with Flask, MongoDB, and Bootstrap 5.

## 📋 Features

- ✅ **Patient Registration** - Register new patients with complete information
- ✅ **View Patients** - Display all patients in an organized table format
- ✅ **Search Patients** - Search patients by name (case-insensitive)
- ✅ **Edit Patient** - Update existing patient information
- ✅ **Delete Patient** - Remove patient records
- ✅ **Form Validation** - Server-side and client-side validation
- ✅ **Responsive Design** - Works on desktop, tablet, and mobile devices
- ✅ **Bootstrap UI** - Professional and modern user interface
- ✅ **MongoDB Integration** - Secure data persistence

## 🎯 Requirements

- Python 3.8 or higher
- MongoDB (running on localhost:27017)
- pip (Python package manager)

## 📦 Installation

### Step 1: Install Python (if not already installed)

Download and install Python from [python.org](https://www.python.org/downloads/)

### Step 2: Install MongoDB (if not already installed)

Download and install MongoDB Community from [mongodb.com](https://www.mongodb.com/try/download/community)

After installation, MongoDB should be running on `mongodb://localhost:27017/`

You can verify by opening Command Prompt and running:
```bash
mongosh
```

If you see the MongoDB shell, you're good to go.

### Step 3: Clone/Download the Project

Download the project files and navigate to the project directory:
```bash
cd c:\Users\moham\OneDrive\Desktop\patient_registration
```

### Step 4: Create Virtual Environment (Recommended)

Create a Python virtual environment:
```bash
python -m venv venv
```

Activate the virtual environment:

**On Windows:**
```bash
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
source venv/bin/activate
```

### Step 5: Install Dependencies

Install required Python packages:
```bash
pip install -r requirements.txt
```

## 🚀 Running the Application

### Step 1: Ensure MongoDB is Running

Make sure MongoDB is running before starting the Flask application:

**Windows:** 
- MongoDB should auto-start if installed as a service
- Or open Command Prompt and run: `mongod`

**macOS:**
```bash
brew services start mongodb-community
```

**Linux:**
```bash
sudo systemctl start mongod
```

### Step 2: Run the Flask App

With the virtual environment activated, run:
```bash
python app.py
```

You should see output like:
```
==================================================
Patient Registration System
==================================================
Flask app is running on http://localhost:5000
==================================================
```

### Step 3: Access the Application

Open your web browser and go to:
```
http://localhost:5000
```

## 📚 How to Use

### 1. **Register a Patient**
   - Click "Add Patient" in the navigation menu
   - Fill in the registration form with:
     - Full Name (minimum 3 characters)
     - Age (1-150 years)
     - Gender (Male/Female/Other)
     - Phone Number (10-15 digits)
     - Disease/Condition
     - Address
   - Click "Register Patient" button
   - Success message will appear confirming registration

### 2. **View All Patients**
   - Click "View Patients" in the navigation menu
   - See all registered patients in table format
   - Each row shows patient's full information
   - Statistics card shows total records and average age

### 3. **View Patient Details**
   - From the patient list, click the eye icon "View"
   - See complete patient information
   - View creation and update timestamps
   - Can edit or delete from this page

### 4. **Edit Patient Information**
   - Click the pencil icon "Edit" next to any patient
   - Or from patient detail page, click "Edit Patient"
   - Modify the information
   - Click "Update Patient" to save changes

### 5. **Delete Patient**
   - Click the trash icon "Delete" next to any patient
   - Or from patient detail page, click "Delete Patient"
   - Confirm deletion in the popup dialog
   - Patient record will be removed from database

### 6. **Search Patient**
   - Click "Search" in the navigation menu
   - Enter patient name (or part of it)
   - Click "Search" button
   - View matching results in table format

## 🛠️ Project Structure

```
patient_registration/
│
├── app.py                          # Main Flask application
│
├── templates/                      # HTML templates folder
│   ├── base.html                   # Base template with navigation
│   ├── index.html                  # Home page
│   ├── register.html               # Registration form
│   ├── view_patients.html          # Patient list view
│   ├── edit.html                   # Edit patient form
│   ├── search.html                 # Search results page
│   └── patient_detail.html         # Detailed patient view
│
├── static/                         # Static files folder
│   ├── style.css                   # Custom CSS styles
│   └── script.js                   # JavaScript functions
│
├── requirements.txt                # Python dependencies
└── README.md                       # This file
```

## 📋 Validation Rules

All validations are performed on both client-side and server-side:

| Field | Rules |
|-------|-------|
| **Name** | Required, minimum 3 characters |
| **Age** | Required, must be number between 1-150 |
| **Gender** | Required, must select option |
| **Phone** | Required, must be 10-15 digits |
| **Disease** | Required |
| **Address** | Required, minimum 5 characters |

## 🔧 Configuration

### Change Flask Port

Edit `app.py` and change the port in the last line:
```python
app.run(debug=True, host='localhost', port=5000)  # Change 5000 to your port
```

### Change Secret Key

For production, change the secret key in `app.py`:
```python
app.secret_key = 'your_secret_key_here'  # Change this
```

### Change MongoDB Connection

To use a different MongoDB instance, modify in `app.py`:
```python
client = MongoClient("mongodb://localhost:27017/")  # Change connection string
```

## 🎨 UI Components

- **Bootstrap 5.3** - Responsive framework
- **Font Awesome 6.4** - Icon library
- **Custom CSS** - Professional styling
- **Responsive Tables** - Mobile-friendly data display
- **Form Validation** - Real-time feedback
- **Toast Notifications** - User alerts and messages

## 🐛 Troubleshooting

### MongoDB Connection Error
**Error:** "✗ MongoDB Connection Error"
- **Solution:** Make sure MongoDB is running. Start MongoDB service or run `mongod` in terminal.

### Port 5000 Already in Use
**Error:** "Address already in use"
- **Solution:** Change the port in `app.py` or kill the process using port 5000.

### Module Not Found Error
**Error:** "ModuleNotFoundError: No module named 'flask'"
- **Solution:** Make sure virtual environment is activated and run `pip install -r requirements.txt`.

### Database Not Found
**Solution:** MongoDB automatically creates the database and collection on first write. Just register a patient.

## 📊 Database Schema

### Collection: patients

```json
{
  "_id": ObjectId("..."),
  "name": "John Doe",
  "age": 35,
  "gender": "Male",
  "phone": "03001234567",
  "disease": "Diabetes",
  "address": "123 Main Street, City, Country",
  "created_at": ISODate("2026-03-18T10:30:00Z"),
  "updated_at": ISODate("2026-03-18T10:30:00Z")
}
```

## 🔒 Security Considerations

For production deployment:
1. Change `debug=False` in app.py
2. Use environment variables for sensitive data
3. Implement user authentication
4. Add HTTPS/SSL certificate
5. Use stronger secret key
6. Validate all inputs on server-side
7. Implement rate limiting
8. Add database backups

## 📱 Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)
- Mobile browsers (iOS Safari, Chrome Mobile)

## 🤝 Features Explanation

### Responsive Design
The application uses Bootstrap CSS Grid system to ensure proper display on all screen sizes.

### Form Validation
Both client-side (JavaScript) and server-side (Flask) validation ensure data integrity:
- Client-side: Instant feedback to users
- Server-side: Prevents invalid data from being saved

### Real-time Feedback
- Success/Error messages appear automatically
- Auto-dismiss after 5 seconds
- Professional alert styling

### Search Functionality
Case-insensitive name search using MongoDB regex query:
```python
query = {"name": {"$regex": search_query, "$options": "i"}}
```

### Soft Timestamps
Every record includes `created_at` and `updated_at` timestamps for audit trail.

## 📝 Sample Data

To test the application, try registering with:

```
Name: Ahmed Hassan
Age: 32
Gender: Male
Phone: 03001234567
Disease: Hypertension
Address: 123 Main Street, Lahore, Pakistan
```

## 🚀 Next Steps for Enhancement

1. Add user authentication and authorization
2. Implement email notifications
3. Add PDF report generation
4. Create admin dashboard with analytics
5. Add appointment scheduling
6. Implement SMS notifications
7. Add patient medical history
8. Create backup/restore functionality

## 📞 Support

For issues or questions:
1. Check the Troubleshooting section
2. Verify MongoDB is running
3. Check browser console for JavaScript errors
4. Review Flask console output for server errors

## 📄 License

This project is open-source and free to use for educational purposes.

## ✨ Credits

Built with:
- **Flask** - Web Framework
- **MongoDB** - Database
- **Bootstrap 5** - CSS Framework
- **Font Awesome** - Icons

---

**Version:** 1.0.0  
**Created:** 2026-03-18  
**Status:** Production Ready

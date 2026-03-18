"""
Patient Registration Web Application
Backend: Flask
Database: MongoDB
Author: Healthcare Admin
"""

from flask import Flask, render_template, request, redirect, url_for, flash
from pymongo import MongoClient
from bson.objectid import ObjectId
from datetime import datetime
import re

# Initialize Flask app
app = Flask(__name__)
app.secret_key = 'your_secret_key_here'  # Change this to a random secret key

# MongoDB Connection
try:
    client = MongoClient("mongodb://localhost:27017/")
    db = client["hospital"]
    patients_collection = db["patients"]
    print("✓ Connected to MongoDB successfully")
except Exception as e:
    print(f"✗ MongoDB Connection Error: {e}")
    print("Make sure MongoDB is running on localhost:27017")


# ==================== VALIDATION FUNCTIONS ====================

def validate_email(email):
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def validate_phone(phone):
    """Validate phone number (10-15 digits)"""
    phone_clean = re.sub(r'\D', '', phone)  # Remove non-digits
    return 10 <= len(phone_clean) <= 15


def validate_age(age):
    """Validate age is a positive number"""
    try:
        age_int = int(age)
        return 1 <= age_int <= 150
    except ValueError:
        return False


def validate_registration_data(data):
    """Validate all registration form data"""
    errors = []
    
    # Check required fields
    if not data.get('name', '').strip():
        errors.append("Name is required")
    if not data.get('age', '').strip():
        errors.append("Age is required")
    elif not validate_age(data.get('age')):
        errors.append("Age must be a number between 1 and 150")
    
    if not data.get('gender', '').strip():
        errors.append("Gender is required")
    
    if not data.get('phone', '').strip():
        errors.append("Phone number is required")
    elif not validate_phone(data.get('phone')):
        errors.append("Phone number must be 10-15 digits")
    
    if not data.get('disease', '').strip():
        errors.append("Disease/Condition is required")
    
    if not data.get('address', '').strip():
        errors.append("Address is required")
    
    return errors


# ==================== DATABASE FUNCTIONS ====================

def create_patient(patient_data):
    """Insert a new patient into the database"""
    try:
        patient_data['created_at'] = datetime.now()
        patient_data['updated_at'] = datetime.now()
        result = patients_collection.insert_one(patient_data)
        return {"success": True, "id": str(result.inserted_id)}
    except Exception as e:
        return {"success": False, "error": str(e)}


def get_all_patients():
    """Retrieve all patients from the database"""
    try:
        patients = list(patients_collection.find().sort("created_at", -1))
        return patients
    except Exception as e:
        print(f"Error retrieving patients: {e}")
        return []


def get_patient_by_id(patient_id):
    """Retrieve a single patient by ID"""
    try:
        return patients_collection.find_one({"_id": ObjectId(patient_id)})
    except Exception as e:
        print(f"Error retrieving patient: {e}")
        return None


def search_patient_by_name(name):
    """Search patients by name (case-insensitive)"""
    try:
        query = {"name": {"$regex": name, "$options": "i"}}
        results = list(patients_collection.find(query).sort("created_at", -1))
        return results
    except Exception as e:
        print(f"Error searching patients: {e}")
        return []


def update_patient(patient_id, patient_data):
    """Update patient information"""
    try:
        patient_data['updated_at'] = datetime.now()
        result = patients_collection.update_one(
            {"_id": ObjectId(patient_id)},
            {"$set": patient_data}
        )
        return {"success": True, "modified_count": result.modified_count}
    except Exception as e:
        return {"success": False, "error": str(e)}


def delete_patient(patient_id):
    """Delete a patient record"""
    try:
        result = patients_collection.delete_one({"_id": ObjectId(patient_id)})
        return {"success": True, "deleted_count": result.deleted_count}
    except Exception as e:
        return {"success": False, "error": str(e)}


# ==================== ROUTES ====================

@app.route('/')
def home():
    """Home page"""
    try:
        total_patients = patients_collection.count_documents({})
    except:
        total_patients = 0
    return render_template('index.html', total_patients=total_patients)


@app.route('/register', methods=['GET', 'POST'])
def register():
    """Patient registration route"""
    if request.method == 'POST':
        # Get form data
        patient_data = {
            'name': request.form.get('name', '').strip(),
            'age': request.form.get('age', '').strip(),
            'gender': request.form.get('gender', '').strip(),
            'phone': request.form.get('phone', '').strip(),
            'disease': request.form.get('disease', '').strip(),
            'address': request.form.get('address', '').strip(),
        }
        
        # Validate data
        errors = validate_registration_data(patient_data)
        if errors:
            for error in errors:
                flash(error, 'error')
            return render_template('register.html', patient_data=patient_data)
        
        # Convert age to integer
        patient_data['age'] = int(patient_data['age'])
        
        # Create patient record
        result = create_patient(patient_data)
        if result['success']:
            flash(f"Patient '{patient_data['name']}' registered successfully!", 'success')
            return redirect(url_for('view_patients'))
        else:
            flash(f"Error registering patient: {result['error']}", 'error')
            return render_template('register.html', patient_data=patient_data)
    
    return render_template('register.html')


@app.route('/patients')
def view_patients():
    """View all patients"""
    try:
        patients = get_all_patients()
        return render_template('view_patients.html', patients=patients)
    except Exception as e:
        flash(f"Error loading patients: {e}", 'error')
        return render_template('view_patients.html', patients=[])


@app.route('/search', methods=['GET', 'POST'])
def search():
    """Search patients by name"""
    results = []
    search_query = ''
    
    if request.method == 'POST':
        search_query = request.form.get('search_query', '').strip()
        if search_query:
            results = search_patient_by_name(search_query)
            if not results:
                flash(f"No patients found matching '{search_query}'", 'info')
        else:
            flash("Please enter a name to search", 'error')
    
    return render_template('search.html', results=results, search_query=search_query)


@app.route('/edit/<patient_id>', methods=['GET', 'POST'])
def edit_patient(patient_id):
    """Edit patient details"""
    patient = get_patient_by_id(patient_id)
    
    if not patient:
        flash("Patient not found", 'error')
        return redirect(url_for('view_patients'))
    
    if request.method == 'POST':
        # Get form data
        updated_data = {
            'name': request.form.get('name', '').strip(),
            'age': request.form.get('age', '').strip(),
            'gender': request.form.get('gender', '').strip(),
            'phone': request.form.get('phone', '').strip(),
            'disease': request.form.get('disease', '').strip(),
            'address': request.form.get('address', '').strip(),
        }
        
        # Validate data
        errors = validate_registration_data(updated_data)
        if errors:
            for error in errors:
                flash(error, 'error')
            return render_template('edit.html', patient=patient)
        
        # Convert age to integer
        updated_data['age'] = int(updated_data['age'])
        
        # Update patient record
        result = update_patient(patient_id, updated_data)
        if result['success']:
            flash(f"Patient '{updated_data['name']}' updated successfully!", 'success')
            return redirect(url_for('view_patients'))
        else:
            flash(f"Error updating patient: {result['error']}", 'error')
    
    return render_template('edit.html', patient=patient)


@app.route('/delete/<patient_id>', methods=['POST'])
def delete(patient_id):
    """Delete patient record"""
    patient = get_patient_by_id(patient_id)
    
    if not patient:
        flash("Patient not found", 'error')
        return redirect(url_for('view_patients'))
    
    patient_name = patient.get('name', 'Unknown')
    result = delete_patient(patient_id)
    
    if result['success'] and result['deleted_count'] > 0:
        flash(f"Patient '{patient_name}' deleted successfully", 'success')
    else:
        flash("Error deleting patient", 'error')
    
    return redirect(url_for('view_patients'))


@app.route('/patient/<patient_id>')
def view_patient_detail(patient_id):
    """View detailed patient information"""
    patient = get_patient_by_id(patient_id)
    
    if not patient:
        flash("Patient not found", 'error')
        return redirect(url_for('view_patients'))
    
    return render_template('patient_detail.html', patient=patient)


@app.errorhandler(404)
def page_not_found(error):
    """Handle 404 errors"""
    flash("Page not found", 'error')
    return redirect(url_for('home')), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    flash("An internal error occurred", 'error')
    return redirect(url_for('home')), 500


# ==================== RUN APP ====================

if __name__ == '__main__':
    print("\n" + "="*50)
    print("Patient Registration System")
    print("="*50)
    print("Flask app is running on http://localhost:5000")
    print("="*50 + "\n")
    app.run(debug=True, host='localhost', port=5000)

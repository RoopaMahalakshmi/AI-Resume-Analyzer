import os
import logging
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase
from werkzeug.utils import secure_filename
import tempfile
import uuid

# Configure logging
logging.basicConfig(level=logging.DEBUG)

# Create base class for SQLAlchemy models
class Base(DeclarativeBase):
    pass

# Initialize database
db = SQLAlchemy(model_class=Base)

# Create Flask app
app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "default-secret-key-for-development")

# Configure the database
app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get("DATABASE_URL", "sqlite:///resume_analyzer.db")
app.config["SQLALCHEMY_ENGINE_OPTIONS"] = {
    "pool_recycle": 300,
    "pool_pre_ping": True,
}
app.config["UPLOAD_FOLDER"] = tempfile.gettempdir()
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024  # 16MB max upload
app.config["ALLOWED_EXTENSIONS"] = {"pdf"}

# Initialize the app with the extension
db.init_app(app)

# Import after app initialization to avoid circular imports
from models import Resume, User, Resource
from resume_analyzer import extract_text_from_pdf, extract_keywords
from resource_finder import find_resources
from career_path_recommender import recommend_career_paths

def allowed_file(filename):
    """Check if the file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config["ALLOWED_EXTENSIONS"]

@app.route('/')
def index():
    """Render the home page"""
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze_resume():
    """Handle resume upload and analysis"""
    # Check if a file was uploaded
    if 'resume' not in request.files:
        flash('No file part', 'danger')
        return redirect(url_for('index'))
    
    file = request.files['resume']
    
    # If user does not select file
    if file.filename == '':
        flash('No file selected', 'danger')
        return redirect(url_for('index'))
    
    if file and allowed_file(file.filename):
        try:
            # Generate a secure filename with UUID to prevent duplicates
            original_filename = secure_filename(file.filename)
            filename = f"{uuid.uuid4()}_{original_filename}"
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            
            # Save the file
            file.save(filepath)
            
            # Extract text from PDF
            resume_text = extract_text_from_pdf(filepath)
            
            # Extract keywords from text
            keywords = extract_keywords(resume_text)
            
            # Find resources for the keywords
            resources = find_resources(keywords)
            
            # Generate at least 3 career path recommendations
            career_recommendations = recommend_career_paths(keywords, top_n=3)
            
            # Create resume record in database
            resume = Resume(
                filename=original_filename,
                content=resume_text,
                keywords=', '.join(keywords),
                upload_date=datetime.now()
            )
            db.session.add(resume)
            db.session.flush()  # This ensures the resume gets an ID without committing
            
            # Add resources to database
            for category, category_resources in resources.items():
                for resource_item in category_resources:
                    resource = Resource(
                        resume_id=resume.id,
                        category=category,
                        title=resource_item['title'],
                        url=resource_item['url'],
                        description=resource_item.get('description', '')
                    )
                    db.session.add(resource)
            
            db.session.commit()
            
            # Store data in session for rendering results page
            session['resume_id'] = resume.id
            session['keywords'] = keywords
            session['resources'] = resources
            session['career_recommendations'] = career_recommendations
            session['filename'] = original_filename
            
            # Remove temporary file
            os.remove(filepath)
            
            return redirect(url_for('results'))
            
        except Exception as e:
            logging.error(f"Error processing file: {str(e)}")
            flash(f'Error processing file: {str(e)}', 'danger')
            return redirect(url_for('index'))
    
    flash('Invalid file type. Please upload a PDF.', 'danger')
    return redirect(url_for('index'))

@app.route('/results')
def results():
    """Display resume analysis results"""
    # Get data from session
    resume_id = session.get('resume_id')
    keywords = session.get('keywords')
    resources = session.get('resources')
    filename = session.get('filename')
    career_recommendations = session.get('career_recommendations', [])
    
    if not all([resume_id, keywords, resources, filename]):
        flash('No resume analysis data found. Please upload a resume.', 'warning')
        return redirect(url_for('index'))
    
    return render_template('results.html', 
                          keywords=keywords, 
                          resources=resources, 
                          filename=filename,
                          career_recommendations=career_recommendations)

@app.route('/history')
def history():
    """Display history of uploaded resumes"""
    resumes = Resume.query.order_by(Resume.upload_date.desc()).all()
    return render_template('history.html', resumes=resumes)

@app.route('/view_resume/<int:resume_id>')
def view_resume(resume_id):
    """View details of a specific resume"""
    resume = Resume.query.get_or_404(resume_id)
    keywords = resume.keywords.split(', ')
    resources = {}
    
    # Fetch resources from the database
    resource_records = Resource.query.filter_by(resume_id=resume_id).all()
    
    # Group resources by category
    for resource in resource_records:
        if resource.category not in resources:
            resources[resource.category] = []
        
        resources[resource.category].append({
            'title': resource.title,
            'url': resource.url,
            'description': resource.description
        })
    
    # Generate at least 3 career path recommendations
    career_recommendations = recommend_career_paths(keywords, top_n=3)
    
    # Store data in session for rendering results page
    session['resume_id'] = resume.id
    session['keywords'] = keywords
    session['resources'] = resources
    session['career_recommendations'] = career_recommendations
    session['filename'] = resume.filename
    
    return redirect(url_for('results'))

with app.app_context():
    # Make sure to import the models here or their tables won't be created
    import models  # noqa: F401
    db.create_all()
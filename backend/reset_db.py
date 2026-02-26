from sqlmodel import SQLModel, text
from database import engine

# --- REQUIRED IMPORTS: Registers all models with SQLModel.metadata ---
from auth.models import User
from attendance.models import AttendanceSession, AttendanceRecord, AttendanceAuditLog
from medical.models import MedicalRequest, MedicalProcessingJob
from students.models import Student
from subjects.models import Subject

# NEW: Announcement Models (Required to handle the dependencies causing your error)
from announcements import models as announce_models 

def reset_database():
    print("⚠️  Warning: This will delete ALL data and ALL tables (including announcements).")
    confirm = input("Are you sure you want to proceed? (y/n): ")
    
    if confirm.lower() == 'y':
        print("Forcing a complete database wipe using CASCADE...")
        with engine.begin() as connection:
            # Use raw SQL to drop the entire public schema and recreate it.
            # This bypasses "DependentObjectsStillExist" errors by dropping everything at once.
            connection.execute(text("DROP SCHEMA public CASCADE;"))
            connection.execute(text("CREATE SCHEMA public;"))
            connection.execute(text("GRANT ALL ON SCHEMA public TO public;"))
            
        print("Recreating clean tables for all features...")
        SQLModel.metadata.create_all(engine)
        print("✅ Database is now completely fresh.")
    else:
        print("Operation cancelled.")

if __name__ == "__main__":
    reset_database()
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from migrations.add_section_id_to_attendance import migrate_attendance_data

if __name__ == "__main__":
    print("Starting migration to add section_id to attendance records...")
    migrate_attendance_data()
    print("Migration completed successfully!")

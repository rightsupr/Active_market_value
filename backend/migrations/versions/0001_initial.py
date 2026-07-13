"""initial AMV schema
Revision ID: 0001_initial
Revises:
Create Date: 2026-07-13
"""
from alembic import op
from pathlib import Path
revision = "0001_initial"
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    schema_path = Path(__file__).resolve().parents[2] / "app" / "models" / "schema.sql"
    for statement in schema_path.read_text().split(";"):
        if statement.strip():
            op.execute(statement)

def downgrade():
    for table in ["calibration_runs","calibration_points","regime_signals","scope_daily_metrics","sector_memberships","sector_definitions","daily_basics","daily_bars","instruments"]:
        op.execute(f"DROP TABLE IF EXISTS {table} CASCADE")

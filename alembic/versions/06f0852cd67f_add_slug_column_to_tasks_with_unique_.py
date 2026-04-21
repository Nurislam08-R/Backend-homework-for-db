"""add slug column to tasks with unique constraint

Revision ID: 06f0852cd67f
Revises: c63cd260910a
Create Date: 2026-04-21 10:45:49.971804

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '06f0852cd67f'
down_revision: Union[str, Sequence[str], None] = 'c63cd260910a'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Step 1: Add slug column as nullable to not break on existing data
    op.add_column('tasks', sa.Column('slug', sa.String(), nullable=True))
    
    # Step 2: Fill slug with unique values based on title and id
    # Using LOWER(REPLACE(title, ' ', '-')) || '-' || id for guaranteed uniqueness
    op.execute("""
    UPDATE tasks SET slug = LOWER(REPLACE(title, ' ', '-')) || '-' || id
    """)
    
    # Step 3: Make slug NOT NULL after filling with data
    op.alter_column('tasks', 'slug', nullable=False, existing_type=sa.String())
    
    # Step 4: Add UNIQUE constraint on slug
    op.create_unique_constraint('uq_tasks_slug', 'tasks', ['slug'])


def downgrade() -> None:
    # Step 1: Drop UNIQUE constraint
    op.drop_constraint('uq_tasks_slug', 'tasks', type_='unique')
    
    # Step 2: Drop slug column
    op.drop_column('tasks', 'slug')

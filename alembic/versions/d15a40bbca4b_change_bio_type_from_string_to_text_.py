"""change bio type from string to text manually

Revision ID: d15a40bbca4b
Revises: 06f0852cd67f
Create Date: 2026-04-21 10:45:57.006023

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'd15a40bbca4b'
down_revision: Union[str, Sequence[str], None] = '06f0852cd67f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Add temporary column temp_bio as Text
    op.add_column('profiles', sa.Column('temp_bio', sa.Text(), nullable=True))
    
    # Copy data from bio to temp_bio
    op.execute("UPDATE profiles SET temp_bio = bio")
    
    # Drop old bio column
    op.drop_column('profiles', 'bio')
    
    # Rename temp_bio to bio
    op.alter_column('profiles', 'temp_bio', new_column_name='bio', existing_type=sa.Text())


def downgrade() -> None:
    # Add temporary column temp_bio as String
    op.add_column('profiles', sa.Column('temp_bio', sa.String(), nullable=True))
    
    # Copy data from bio to temp_bio (truncate if needed)
    op.execute("UPDATE profiles SET temp_bio = SUBSTR(bio, 1, 255)")
    
    # Drop bio column
    op.drop_column('profiles', 'bio')
    
    # Rename temp_bio to bio
    op.alter_column('profiles', 'temp_bio', new_column_name='bio', existing_type=sa.String())

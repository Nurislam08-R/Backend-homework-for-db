"""remove profiles table with foreign key handling

Revision ID: e5bdc6bddfd1
Revises: d15a40bbca4b
Create Date: 2026-04-21 10:46:04.177206

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'e5bdc6bddfd1'
down_revision: Union[str, Sequence[str], None] = 'd15a40bbca4b'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Drop index first
    op.drop_index(op.f('ix_profiles_id'), table_name='profiles')
    
    # Drop FK constraint
    op.drop_constraint('profiles_user_id_fkey', 'profiles', type_='foreignkey')
    
    # Drop table
    op.drop_table('profiles')


def downgrade() -> None:
    # Recreate profiles table
    op.create_table('profiles',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('bio', sa.Text(), nullable=True),
    sa.Column('user_id', sa.Integer(), nullable=True),
    sa.PrimaryKeyConstraint('id'),
    sa.UniqueConstraint('user_id')
    )
    
    # Recreate index
    op.create_index(op.f('ix_profiles_id'), 'profiles', ['id'], unique=False)
    
    # Recreate FK constraint
    op.create_foreign_key('profiles_user_id_fkey', 'profiles', 'users', ['user_id'], ['id'])

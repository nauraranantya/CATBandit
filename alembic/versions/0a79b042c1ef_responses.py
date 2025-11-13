"""responses

Revision ID: 0a79b042c1ef
Revises: f29d9b18c65b
Create Date: 2025-11-01 22:57:29.147539

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0a79b042c1ef'
down_revision: Union[str, Sequence[str], None] = 'f29d9b18c65b'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    # Drop foreign key first
    op.drop_constraint('responses_session_id_fkey', 'responses', type_='foreignkey')

    # Alter column type to String(36)
    op.alter_column('responses', 'session_id',
               existing_type=sa.Integer(),
               type_=sa.String(length=36),
               existing_nullable=True)

def downgrade():
    # Revert column to Integer
    op.alter_column('responses', 'session_id',
               existing_type=sa.String(length=36),
               type_=sa.Integer(),
               existing_nullable=True)

    # Recreate foreign key (if needed)
    op.create_foreign_key('responses_session_id_fkey', 'responses', 'test_sessions', ['session_id'], ['id'])

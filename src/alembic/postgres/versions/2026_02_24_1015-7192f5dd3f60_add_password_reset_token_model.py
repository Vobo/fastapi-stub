"""Auto-generated migration

Revision ID: 7192f5dd3f60
Revises: d89f29630568
Create Date: 2026-02-24 10:15:47.199908

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes


# revision identifiers, used by Alembic.
revision: str = '7192f5dd3f60'
down_revision: Union[str, None] = 'd89f29630568'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table('password_reset_token_model',
    sa.Column('created_at', sa.DateTime(), server_default=sa.text('now()'), nullable=False),
    sa.Column('updated_at', sa.DateTime(), server_default=sa.text('now()'), nullable=False),
    sa.Column('password_reset_token_id', sa.Uuid(), nullable=False),
    sa.Column('email', sqlmodel.sql.sqltypes.AutoString(), nullable=False),
    sa.Column('token', sqlmodel.sql.sqltypes.AutoString(), nullable=False),
    sa.Column('expires_at', sa.DateTime(), nullable=False),
    sa.Column('used_at', sa.DateTime(), nullable=True),
    sa.PrimaryKeyConstraint('password_reset_token_id', name=op.f('pk__password_reset_token_model'))
    )
    op.create_index(op.f('ix__password_reset_token_model__email'), 'password_reset_token_model', ['email'], unique=False)
    op.create_index(op.f('ix__password_reset_token_model__token'), 'password_reset_token_model', ['token'], unique=True)
    # ### end Alembic commands ###


def downgrade() -> None:
    op.drop_index(op.f('ix__password_reset_token_model__token'), table_name='password_reset_token_model')
    op.drop_index(op.f('ix__password_reset_token_model__email'), table_name='password_reset_token_model')
    op.drop_table('password_reset_token_model')
    # ### end Alembic commands ###

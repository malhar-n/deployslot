"""Initial environment schema

Revision ID: 32cd4449922c
Revises: 
Create Date: 2026-12-20 11:06:29.818033

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '32cd4449922c'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():

    op.create_table(
        "environments",

        sa.Column(
            "id",
            sa.Integer(),
            primary_key=True
        ),

        sa.Column(
            "name",
            sa.String(length=100),
            nullable=False,
            unique=True
        ),

        sa.Column(
            "status",
            sa.String(length=20),
            nullable=False
        ),

        sa.Column(
            "description",
            sa.Text(),
            nullable=True
        ),

        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False
        ),

        sa.CheckConstraint(
            "status IN ('Available', 'Maintenance', 'Unavailable')",
            name="valid_environment_status"
        )
    )


def downgrade():

    op.drop_table("environments")

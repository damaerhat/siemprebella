"""pago combinado

Revision ID: 3a76c6e7859e
Revises: a55d4a51da4b
Create Date: 2026-12-29 13:03:28.385613

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '3a76c6e7859e'
down_revision: Union[str, Sequence[str], None] = 'a55d4a51da4b'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.drop_constraint("ck_atencion_forma", "atenciones_jornada", type_="check")
    op.create_check_constraint(
        "ck_atencion_forma",
        "atenciones_jornada",
        "forma_pago IS NULL OR forma_pago IN ('efectivo', 'transferencia', 'combinado')",
    )


def downgrade():
    op.drop_constraint("ck_atencion_forma", "atenciones_jornada", type_="check")
    op.create_check_constraint(
        "ck_atencion_forma",
        "atenciones_jornada",
        "forma_pago IS NULL OR forma_pago IN ('efectivo', 'transferencia')",
    )

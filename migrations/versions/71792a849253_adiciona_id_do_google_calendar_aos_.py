
"""adiciona id do google calendar aos eventos

Revision ID: 71792a849253
Revises: a0deab2a1e61
Create Date: 2026-08-10 23:36:45.862017

"""

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.

revision = "71792a849253"

down_revision = "a0deab2a1e61"

branch_labels = None

depends_on = None


def upgrade():

    with op.batch_alter_table(
        "eventos",
        schema=None
    ) as batch_op:

        batch_op.add_column(
            sa.Column(
                "google_calendar_event_id",
                sa.String(length=255),
                nullable=True
            )
        )


def downgrade():

    with op.batch_alter_table(
        "eventos",
        schema=None
    ) as batch_op:

        batch_op.drop_column(
            "google_calendar_event_id"
        )


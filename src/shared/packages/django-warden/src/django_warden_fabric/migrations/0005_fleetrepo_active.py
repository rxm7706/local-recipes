# Generated for Story 35.2 (EGM S54) — a repo a complete listing no longer names goes inactive.

from __future__ import annotations

from django.db import migrations
from django.db import models


class Migration(migrations.Migration):
    dependencies = [
        ("warden_fabric", "0004_fleet_run_repo_counts"),
    ]

    operations = [
        migrations.AddField(
            model_name="fleetrepo",
            name="active",
            field=models.BooleanField(default=True),
        ),
    ]

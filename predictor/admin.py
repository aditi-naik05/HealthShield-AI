from django.contrib import admin  # noqa: F401

# HealthShield AI has no database models — predictions are stateless
# and only held briefly in the session — so there is nothing to
# register here. Kept for structural completeness / future use.

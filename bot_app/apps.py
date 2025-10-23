from django.apps import AppConfig

class BotAppConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'bot_app'

    # The ready method MUST be indented inside the class
    def ready(self):
        # We need to explicitly check if models are ready before importing the logic
        # that relies on database models (FAQ model)
        try:
            # We delay the import until this method runs to avoid "App Registry Not Ready" errors
            from .bot_logic import initialize_knowledge_base
            
            # Now call the initialization function
            initialize_knowledge_base()
        except Exception as e:
            # This handles warnings during internal Django operations like 'makemigrations'
            # or if the database is truly empty/unreachable.
            print(f"!!! CRITICAL WARNING: Knowledge Base failed to initialize. Error: {e}")
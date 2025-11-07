from django.apps import AppConfig

class IntegridadeEsgThemeConfig(AppConfig):
    name = 'integridade_esg_theme'
    verbose_name = 'Integridade ESG Theme'

    plugin_app = {
        'settings_config': {
            'lms.djangoapp': {
                'common': {'relative_path': 'settings.common'},
            },
        },
    }

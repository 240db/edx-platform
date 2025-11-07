from setuptools import setup

setup(
    name='integridade-esg-theme',
    version='0.1',
    packages=['integridade_esg_theme'],
    install_requires=[],
    entry_points={
        'lms.djangoapp': [
            'integridade_esg_theme = integridade_esg_theme.apps:IntegridadeEsgThemeConfig',
        ],
    },
)

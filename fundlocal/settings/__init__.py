from .base import *

if os.environ.get('DJANGO_SETTINGS_MODULE') == 'fundlocal.settings.dev':
    from .dev import *
else:
    from .prod import *
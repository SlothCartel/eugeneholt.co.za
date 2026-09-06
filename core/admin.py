# Django admin configuration for core models will be added in later phases.

from django.contrib import admin

# Global admin branding. Lives here because Django autodiscovers admin modules
# in registered apps (config/ is not an app, so config/admin.py is never loaded).
admin.site.site_header = "Eugene Holt administration"
admin.site.site_title = "Eugene Holt admin"
admin.site.index_title = "Site administration"

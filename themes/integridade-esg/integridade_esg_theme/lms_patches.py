from django.utils.translation import gettext as _
from lms.djangoapps.branding.api import _footer_navigation_links as original_footer_links
from openedx.core.djangoapps.site_configuration import helpers as configuration_helpers
from common.djangoapps.edxmako.shortcuts import marketing_link

def _footer_navigation_links(language="en"):
    """
    Returns the navigation links to display in the footer.
    """
    links = [
        ("about", (marketing_link("ABOUT"), _("About"))),
        ("contact", (marketing_link("CONTACT"), _("Contact"))),
    ]
    return [
        {
            "name": link_name,
            "title": link_title,
            "url": link_url,
        }
        for link_name, (link_url, link_title) in links
        if link_url and link_url != "#"
    ]

import lms.djangoapps.branding.api as branding_api
branding_api._footer_navigation_links = _footer_navigation_links

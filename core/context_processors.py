def theme(request):
    """Add a theme variable to the context.

    The theme (light or dark) can be stored in the session. If not set,
    default to 'light'. Templates can use ``{{ theme }}`` to apply the appropriate
    CSS class.
    """
    theme = request.session.get('theme', 'light')
    return {'theme': theme}

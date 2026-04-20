"""
requests.hooks
~~~~~~~~~~~~~~

This module provides the capabilities for the Requests hooks system.

Available hooks:

``response``:
    The response generated from a Request.

``pre_request``:
    The prepared request before it is sent. Allows inspection or
    last-minute modification of the PreparedRequest.
"""

HOOKS = ["response", "pre_request"]
DEFAULT_HOOKS = ("response",)


def default_hooks():
    return {event: [] for event in DEFAULT_HOOKS}


def validate_hook_event(event):
    """Validate that a hook event name is recognized.

    :param event: The event name to validate.
    :returns: True if the event is valid, False otherwise.
    :rtype: bool
    """
    return event in HOOKS


def dispatch_hook(key, hooks, hook_data, **kwargs):
    """Dispatches a hook dictionary on a given piece of data.

    :param key: The hook event name (e.g. ``'response'``).
    :param hooks: A dictionary mapping event names to lists of callables,
        or ``None``.
    :param hook_data: The data object to pass through the hook chain.
    :param kwargs: Additional keyword arguments forwarded to each hook.
    :returns: The (possibly modified) hook_data after all hooks have run.
    """
    hooks = hooks or {}
    event_hooks = hooks.get(key)
    if event_hooks:
        if hasattr(event_hooks, "__call__"):
            event_hooks = [event_hooks]
        for hook in event_hooks:
            _hook_data = hook(hook_data, **kwargs)
            if _hook_data is not None:
                hook_data = _hook_data
    return hook_data

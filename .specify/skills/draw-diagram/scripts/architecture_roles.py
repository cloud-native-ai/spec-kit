def architecture_role(style):
    if isinstance(style, dict):
        value = style.get('architectureRole')
    elif isinstance(style, str) and 'architectureRole' in style:
        value = None
        for item in reversed(style.split(';')):
            key, sep, val = item.partition('=')
            if sep and key.strip() == 'architectureRole':
                value = val
                break
    else:
        return None
    value = value.strip() if isinstance(value, str) else None
    return value if value in ('zone', 'container', 'node', 'annotation') else None

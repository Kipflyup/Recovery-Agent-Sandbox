def build_url(config, path):
    if 'base_url' not in config:
        raise ValueError("Missing required config key: 'base_url'")
    return config['base_url'].rstrip('/') + '/' + path.lstrip('/')

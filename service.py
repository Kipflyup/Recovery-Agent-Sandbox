def build_url(config, path):
    return config['base_url'].rstrip('/') + '/' + path.lstrip('/')

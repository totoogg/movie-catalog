import urllib.parse

def is_safe_url(host_url, target):
    url = urllib.parse.urlparse(target)
    path_starts_ok = url.path.startswith('/'
                                         if isinstance(url.path, str) else b"/")
    return path_starts_ok and (
        not url.scheme or url.scheme + "://" + url.netloc == host_url
    )
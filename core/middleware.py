from .cabinet_translations import translate_cabinet_html
from .i18n import active_lang


class CabinetTranslationMiddleware:
    """Translate rendered workspace chrome while leaving stored data unchanged."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        if (
            request.path.startswith('/cabinet/')
            and response.status_code == 200
            and response.get('Content-Type', '').startswith('text/html')
            and not getattr(response, 'streaming', False)
        ):
            charset = response.charset or 'utf-8'
            html = response.content.decode(charset)
            response.content = translate_cabinet_html(html, active_lang(request)).encode(charset)
            response['Content-Length'] = str(len(response.content))
        return response

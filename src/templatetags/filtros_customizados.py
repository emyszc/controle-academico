
import json
from django import template


register = template.Library()


@register.filter
def na_posicao(valores, posicao, default=''):
    if isinstance(valores, dict):
        return valores.get(posicao)

    if posicao >= len(valores):
        return default

    return valores[posicao]

@register.simple_tag
def na_posicao_v2(valores, *chaves):
    if not chaves:
        return None

    chave = '_'.join(map(str, chaves))

    return valores.get(chave)

@register.filter
def jsonify(value):
    return json.dumps(value)

@register.filter
def split(value, sep):
    if not value:
        return []

    if isinstance(sep, int):
        return value[:sep], value[sep:]

    return str(value).split(sep)

@register.simple_tag
def sem_valores_nulos(object):
    return list(filter(
        lambda item: item[1] is not None and item[1] != '',
        object.items()
    ))

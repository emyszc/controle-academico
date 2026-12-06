
import json
from django import template


register = template.Library()


@register.filter
def na_posicao(valores, posicao):
    if isinstance(valores, dict):
        return valores.get(posicao)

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

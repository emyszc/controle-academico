
from django.core.management import base
from django.contrib.auth import hashers

from src.models import Curso, Cota, Turma, TipoDocumento, User


CURSOS = [
    { 'nome': 'Técnico em Administração',             'codigo': 'ADM',  'matricula': '120IADM', },
    { 'nome': 'Técnico em Agropecuária',              'codigo': 'AGRO', 'matricula': '120IAGP', },
    { 'nome': 'Técnico em Informática para Internet', 'codigo': 'INFO', 'matricula': '120IIPI', },
    { 'nome': 'Técnico em Mineração',                 'codigo': 'MIN',  'matricula': '120IMIN', },
]

TIPOS_DOCUMENTOS = [
    { 'nome': 'RG',                                             'obrigatorio':  True, 'arquivo_obrigatorio': False, 'codigo': 'rg' },
    { 'nome': 'CPF',                                            'obrigatorio':  True, 'arquivo_obrigatorio': False, 'codigo': 'cpf' },
    { 'nome': 'Comprovante de Residência',                      'obrigatorio':  True, 'arquivo_obrigatorio':  True, 'codigo': 'residencia' },
    { 'nome': 'Certificado de Conclusão de Ensino Fundamental', 'obrigatorio':  True, 'arquivo_obrigatorio':  True, 'codigo': 'fundamental' },
    { 'nome': 'Histórico Escolar',                              'obrigatorio':  True, 'arquivo_obrigatorio':  True, 'codigo': 'historico' },
    { 'nome': 'Foto 3x4',                                       'obrigatorio': False, 'arquivo_obrigatorio':  True, 'codigo': 'foto' },
    { 'nome': 'Certidão de Nascimento',                         'obrigatorio': False, 'arquivo_obrigatorio': False, 'codigo': 'nascimento' },
    { 'nome': 'Quitação Eleitoral',                             'obrigatorio': False, 'arquivo_obrigatorio':  True, 'codigo': 'quitacao_eleitoral' },
    { 'nome': 'Quitação Militar',                               'obrigatorio': False, 'arquivo_obrigatorio':  True, 'codigo': 'quitacao_militar' },
    { 'nome': 'Laudo Médico',                                   'obrigatorio': False, 'arquivo_obrigatorio':  True, 'codigo': 'laudo_medico' },
    { 'nome': 'Título Eleitoral',                               'obrigatorio': False, 'arquivo_obrigatorio': False, 'codigo': 'titulo_eleitoral' },
    { 'nome': 'Comprovante de Renda',                           'obrigatorio': False, 'arquivo_obrigatorio':  True, 'codigo': 'renda' },
]

TURMAS = ['A', 'B', 'Única']

USUARIOS: list[dict[str, str]] = [
    { 'username': 'servidor.academico1', 'password': 'ifpi@2025', 'first_name': 'Servidor', 'last_name': 'Acadêmico' },
    { 'username': 'servidor.academico2', 'password': 'ifpi@2025', 'first_name': 'Servidor', 'last_name': 'Acadêmico' },
    { 'username': 'servidor.academico3', 'password': 'ifpi@2025', 'first_name': 'Servidor', 'last_name': 'Acadêmico' },
]

COTAS = [
    { 'nome': 'Ampla Concorrência', 'codigo': 'ac' },
    { 'nome': 'Baixa Renda', 'codigo': 'baixa_renda' },
    { 'nome': 'Pessoa com Deficiência', 'codigo': 'pcd' },
    { 'nome': 'Escola Pública', 'codigo': 'escola_publica' },
]


class Command(base.BaseCommand):
    def handle(self, *largs, **kwargs):
        print('\nCriando usuários...')
        for dados_usuario in USUARIOS:
            print(f'Criando usuário {dados_usuario["first_name"]} {dados_usuario["last_name"]} ({dados_usuario["username"]})...', end=' ')
            dados_usuario['password'] = hashers.make_password(dados_usuario['password'])
            username = dados_usuario.pop('username')
            User.objects.update_or_create(dados_usuario, username=username)
            print('CRIADO!')
        print('Usuários criados!')

        print('\nCriando cursos...')
        for curso in CURSOS:
            print(f'Criando curso {curso["nome"]}...', end=' ')
            codigo_curso = curso.pop('codigo')
            Curso.objects.update_or_create(curso, codigo=codigo_curso)
            print('CRIADO!')
        print('Cursos criados!')

        print('\nCriando turmas...')
        for turma in TURMAS:
            print(f'Criando turma {turma}...', end=' ')
            Turma.objects.get_or_create(nome=turma)
            print('CRIADA!')
        print('Turmas criadas!')

        print('\nCriando tipos de documentos...')
        for tipo_documento in TIPOS_DOCUMENTOS:
            print(f'Criando Tipo de Documento {tipo_documento["nome"]}...', end=' ')
            codigo = tipo_documento.pop('codigo')
            TipoDocumento.objects.update_or_create(tipo_documento, codigo=codigo)
            print('Criado!')
        print('Tipos de Documentos criados!')

        print('\nCriando cotas...')
        for cota in COTAS:
            print(f'Criando Cota {cota["nome"]}...', end=' ')
            codigo_cota = cota.pop('codigo')
            Cota.objects.update_or_create(cota, codigo=codigo_cota)
            print('Criada!')
        print('Codas criadas!')

## Table `django_migrations`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `app` | `varchar` |  |
| `name` | `varchar` |  |
| `applied` | `timestamptz` |  |

## Table `django_content_type`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int4` | Primary Identity |
| `app_label` | `varchar` |  |
| `model` | `varchar` |  |

## Table `auth_permission`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int4` | Primary Identity |
| `name` | `varchar` |  |
| `content_type_id` | `int4` |  |
| `codename` | `varchar` |  |

## Table `auth_group`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int4` | Primary Identity |
| `name` | `varchar` |  Unique |

## Table `auth_group_permissions`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `group_id` | `int4` |  |
| `permission_id` | `int4` |  |

## Table `src_curso`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `nome` | `varchar` |  |
| `codigo` | `varchar` |  |
| `ativo` | `bool` |  |
| `matricula` | `varchar` |  Nullable |

## Table `src_tipodocumento`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `nome` | `varchar` |  |
| `obrigatorio` | `bool` |  |
| `arquivo_obrigatorio` | `bool` |  |
| `codigo` | `varchar` |  |

## Table `src_turma`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `nome` | `varchar` |  |

## Table `src_user`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `password` | `varchar` |  |
| `last_login` | `timestamptz` |  Nullable |
| `is_superuser` | `bool` |  |
| `username` | `varchar` |  Unique |
| `first_name` | `varchar` |  |
| `last_name` | `varchar` |  |
| `email` | `varchar` |  |
| `is_staff` | `bool` |  |
| `is_active` | `bool` |  |
| `date_joined` | `timestamptz` |  |
| `cpf` | `varchar` |  |
| `matricula` | `varchar` |  |
| `data_nascimento` | `date` |  Nullable |
| `foto` | `varchar` |  Nullable |

## Table `src_user_groups`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `user_id` | `int8` |  |
| `group_id` | `int4` |  |

## Table `src_user_user_permissions`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `user_id` | `int8` |  |
| `permission_id` | `int4` |  |

## Table `src_cursoturma`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `ano` | `int4` |  |
| `curso_id` | `int8` |  |
| `turma_id` | `int8` |  |

## Table `src_aluno`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `nome` | `varchar` |  |
| `email` | `varchar` |  Unique |
| `matricula` | `varchar` |  Unique |
| `data_nascimento` | `date` |  |
| `ativo` | `bool` |  |
| `criado_em` | `timestamptz` |  |
| `curso_turma_id` | `int8` |  Nullable |
| `situacao` | `varchar` |  |
| `matriculado_presencialmente` | `bool` |  |
| `ano_ingresso` | `int4` |  |
| `cota_id` | `int8` |  Nullable |
| `sexo` | `varchar` |  |

## Table `src_documento`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `informacao` | `varchar` |  Nullable |
| `arquivo` | `varchar` |  Nullable |
| `criado_em` | `timestamptz` |  |
| `modificado_em` | `timestamptz` |  |
| `aluno_id` | `int8` |  |
| `criado_por_id` | `int8` |  Nullable |
| `modificado_por_id` | `int8` |  Nullable |
| `tipo_id` | `int8` |  |

## Table `django_admin_log`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int4` | Primary Identity |
| `action_time` | `timestamptz` |  |
| `object_id` | `text` |  Nullable |
| `object_repr` | `varchar` |  |
| `action_flag` | `int2` |  |
| `change_message` | `text` |  |
| `content_type_id` | `int4` |  Nullable |
| `user_id` | `int8` |  |

## Table `papertrail_entry`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `timestamp` | `timestamptz` |  |
| `type` | `varchar` |  |
| `message` | `text` |  |
| `data` | `jsonb` |  Nullable |
| `external_key` | `varchar` |  Nullable |

## Table `papertrail_entryrelatedobject`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `relation_name` | `varchar` |  |
| `related_id` | `int4` |  |
| `entry_id` | `int8` |  |
| `related_content_type_id` | `int4` |  |

## Table `django_session`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `session_key` | `varchar` | Primary |
| `session_data` | `text` |  |
| `expire_date` | `timestamptz` |  |

## Table `src_cota`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `nome` | `varchar` |  |
| `codigo` | `varchar` |  |

## Table `django_migrations`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `app` | `varchar` |  |
| `name` | `varchar` |  |
| `applied` | `timestamptz` |  |

## Table `django_content_type`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int4` | Primary Identity |
| `app_label` | `varchar` |  |
| `model` | `varchar` |  |

## Table `auth_permission`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int4` | Primary Identity |
| `name` | `varchar` |  |
| `content_type_id` | `int4` |  |
| `codename` | `varchar` |  |

## Table `auth_group`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int4` | Primary Identity |
| `name` | `varchar` |  Unique |

## Table `auth_group_permissions`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `group_id` | `int4` |  |
| `permission_id` | `int4` |  |

## Table `src_curso`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `nome` | `varchar` |  |
| `codigo` | `varchar` |  |
| `ativo` | `bool` |  |
| `matricula` | `varchar` |  Nullable |

## Table `src_tipodocumento`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `nome` | `varchar` |  |
| `obrigatorio` | `bool` |  |
| `arquivo_obrigatorio` | `bool` |  |
| `codigo` | `varchar` |  |

## Table `src_turma`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `nome` | `varchar` |  |

## Table `src_user`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `password` | `varchar` |  |
| `last_login` | `timestamptz` |  Nullable |
| `is_superuser` | `bool` |  |
| `username` | `varchar` |  Unique |
| `first_name` | `varchar` |  |
| `last_name` | `varchar` |  |
| `email` | `varchar` |  |
| `is_staff` | `bool` |  |
| `is_active` | `bool` |  |
| `date_joined` | `timestamptz` |  |
| `cpf` | `varchar` |  |
| `matricula` | `varchar` |  |
| `data_nascimento` | `date` |  Nullable |
| `foto` | `varchar` |  Nullable |

## Table `src_user_groups`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `user_id` | `int8` |  |
| `group_id` | `int4` |  |

## Table `src_user_user_permissions`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `user_id` | `int8` |  |
| `permission_id` | `int4` |  |

## Table `src_cursoturma`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `ano` | `int4` |  |
| `curso_id` | `int8` |  |
| `turma_id` | `int8` |  |

## Table `src_aluno`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `nome` | `varchar` |  |
| `email` | `varchar` |  Unique |
| `matricula` | `varchar` |  Unique |
| `data_nascimento` | `date` |  |
| `ativo` | `bool` |  |
| `criado_em` | `timestamptz` |  |
| `curso_turma_id` | `int8` |  Nullable |
| `situacao` | `varchar` |  |
| `matriculado_presencialmente` | `bool` |  |
| `ano_ingresso` | `int4` |  |
| `cota_id` | `int8` |  Nullable |
| `sexo` | `varchar` |  |

## Table `src_documento`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `informacao` | `varchar` |  Nullable |
| `arquivo` | `varchar` |  Nullable |
| `criado_em` | `timestamptz` |  |
| `modificado_em` | `timestamptz` |  |
| `aluno_id` | `int8` |  |
| `criado_por_id` | `int8` |  Nullable |
| `modificado_por_id` | `int8` |  Nullable |
| `tipo_id` | `int8` |  |

## Table `django_admin_log`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int4` | Primary Identity |
| `action_time` | `timestamptz` |  |
| `object_id` | `text` |  Nullable |
| `object_repr` | `varchar` |  |
| `action_flag` | `int2` |  |
| `change_message` | `text` |  |
| `content_type_id` | `int4` |  Nullable |
| `user_id` | `int8` |  |

## Table `papertrail_entry`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `timestamp` | `timestamptz` |  |
| `type` | `varchar` |  |
| `message` | `text` |  |
| `data` | `jsonb` |  Nullable |
| `external_key` | `varchar` |  Nullable |

## Table `papertrail_entryrelatedobject`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `relation_name` | `varchar` |  |
| `related_id` | `int4` |  |
| `entry_id` | `int8` |  |
| `related_content_type_id` | `int4` |  |

## Table `django_session`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `session_key` | `varchar` | Primary |
| `session_data` | `text` |  |
| `expire_date` | `timestamptz` |  |

## Table `src_cota`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `nome` | `varchar` |  |
| `codigo` | `varchar` |  |

## Table `django_migrations`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `app` | `varchar` |  |
| `name` | `varchar` |  |
| `applied` | `timestamptz` |  |

## Table `django_content_type`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int4` | Primary Identity |
| `app_label` | `varchar` |  |
| `model` | `varchar` |  |

## Table `auth_permission`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int4` | Primary Identity |
| `name` | `varchar` |  |
| `content_type_id` | `int4` |  |
| `codename` | `varchar` |  |

## Table `auth_group`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int4` | Primary Identity |
| `name` | `varchar` |  Unique |

## Table `auth_group_permissions`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `group_id` | `int4` |  |
| `permission_id` | `int4` |  |

## Table `src_curso`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `nome` | `varchar` |  |
| `codigo` | `varchar` |  |
| `ativo` | `bool` |  |
| `matricula` | `varchar` |  Nullable |

## Table `src_tipodocumento`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `nome` | `varchar` |  |
| `obrigatorio` | `bool` |  |
| `arquivo_obrigatorio` | `bool` |  |
| `codigo` | `varchar` |  |

## Table `src_turma`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `nome` | `varchar` |  |

## Table `src_user`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `password` | `varchar` |  |
| `last_login` | `timestamptz` |  Nullable |
| `is_superuser` | `bool` |  |
| `username` | `varchar` |  Unique |
| `first_name` | `varchar` |  |
| `last_name` | `varchar` |  |
| `email` | `varchar` |  |
| `is_staff` | `bool` |  |
| `is_active` | `bool` |  |
| `date_joined` | `timestamptz` |  |
| `cpf` | `varchar` |  |
| `matricula` | `varchar` |  |
| `data_nascimento` | `date` |  Nullable |
| `foto` | `varchar` |  Nullable |

## Table `src_user_groups`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `user_id` | `int8` |  |
| `group_id` | `int4` |  |

## Table `src_user_user_permissions`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `user_id` | `int8` |  |
| `permission_id` | `int4` |  |

## Table `src_cursoturma`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `ano` | `int4` |  |
| `curso_id` | `int8` |  |
| `turma_id` | `int8` |  |

## Table `src_aluno`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `nome` | `varchar` |  |
| `email` | `varchar` |  Unique |
| `matricula` | `varchar` |  Unique |
| `data_nascimento` | `date` |  |
| `ativo` | `bool` |  |
| `criado_em` | `timestamptz` |  |
| `curso_turma_id` | `int8` |  Nullable |
| `situacao` | `varchar` |  |
| `matriculado_presencialmente` | `bool` |  |
| `ano_ingresso` | `int4` |  |
| `cota_id` | `int8` |  Nullable |
| `sexo` | `varchar` |  |

## Table `src_documento`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `informacao` | `varchar` |  Nullable |
| `arquivo` | `varchar` |  Nullable |
| `criado_em` | `timestamptz` |  |
| `modificado_em` | `timestamptz` |  |
| `aluno_id` | `int8` |  |
| `criado_por_id` | `int8` |  Nullable |
| `modificado_por_id` | `int8` |  Nullable |
| `tipo_id` | `int8` |  |

## Table `django_admin_log`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int4` | Primary Identity |
| `action_time` | `timestamptz` |  |
| `object_id` | `text` |  Nullable |
| `object_repr` | `varchar` |  |
| `action_flag` | `int2` |  |
| `change_message` | `text` |  |
| `content_type_id` | `int4` |  Nullable |
| `user_id` | `int8` |  |

## Table `papertrail_entry`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `timestamp` | `timestamptz` |  |
| `type` | `varchar` |  |
| `message` | `text` |  |
| `data` | `jsonb` |  Nullable |
| `external_key` | `varchar` |  Nullable |

## Table `papertrail_entryrelatedobject`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `relation_name` | `varchar` |  |
| `related_id` | `int4` |  |
| `entry_id` | `int8` |  |
| `related_content_type_id` | `int4` |  |

## Table `django_session`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `session_key` | `varchar` | Primary |
| `session_data` | `text` |  |
| `expire_date` | `timestamptz` |  |

## Table `src_cota`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `nome` | `varchar` |  |
| `codigo` | `varchar` |  |

## Table `django_migrations`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `app` | `varchar` |  |
| `name` | `varchar` |  |
| `applied` | `timestamptz` |  |

## Table `django_content_type`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int4` | Primary Identity |
| `app_label` | `varchar` |  |
| `model` | `varchar` |  |

## Table `auth_permission`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int4` | Primary Identity |
| `name` | `varchar` |  |
| `content_type_id` | `int4` |  |
| `codename` | `varchar` |  |

## Table `auth_group`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int4` | Primary Identity |
| `name` | `varchar` |  Unique |

## Table `auth_group_permissions`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `group_id` | `int4` |  |
| `permission_id` | `int4` |  |

## Table `src_curso`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `nome` | `varchar` |  |
| `codigo` | `varchar` |  |
| `ativo` | `bool` |  |
| `matricula` | `varchar` |  Nullable |

## Table `src_tipodocumento`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `nome` | `varchar` |  |
| `obrigatorio` | `bool` |  |
| `arquivo_obrigatorio` | `bool` |  |
| `codigo` | `varchar` |  |

## Table `src_turma`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `nome` | `varchar` |  |

## Table `src_user`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `password` | `varchar` |  |
| `last_login` | `timestamptz` |  Nullable |
| `is_superuser` | `bool` |  |
| `username` | `varchar` |  Unique |
| `first_name` | `varchar` |  |
| `last_name` | `varchar` |  |
| `email` | `varchar` |  |
| `is_staff` | `bool` |  |
| `is_active` | `bool` |  |
| `date_joined` | `timestamptz` |  |
| `cpf` | `varchar` |  |
| `matricula` | `varchar` |  |
| `data_nascimento` | `date` |  Nullable |
| `foto` | `varchar` |  Nullable |

## Table `src_user_groups`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `user_id` | `int8` |  |
| `group_id` | `int4` |  |

## Table `src_user_user_permissions`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `user_id` | `int8` |  |
| `permission_id` | `int4` |  |

## Table `src_cursoturma`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `ano` | `int4` |  |
| `curso_id` | `int8` |  |
| `turma_id` | `int8` |  |

## Table `src_aluno`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `nome` | `varchar` |  |
| `email` | `varchar` |  Unique |
| `matricula` | `varchar` |  Unique |
| `data_nascimento` | `date` |  |
| `ativo` | `bool` |  |
| `criado_em` | `timestamptz` |  |
| `curso_turma_id` | `int8` |  Nullable |
| `situacao` | `varchar` |  |
| `matriculado_presencialmente` | `bool` |  |
| `ano_ingresso` | `int4` |  |
| `cota_id` | `int8` |  Nullable |
| `sexo` | `varchar` |  |

## Table `src_documento`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `informacao` | `varchar` |  Nullable |
| `arquivo` | `varchar` |  Nullable |
| `criado_em` | `timestamptz` |  |
| `modificado_em` | `timestamptz` |  |
| `aluno_id` | `int8` |  |
| `criado_por_id` | `int8` |  Nullable |
| `modificado_por_id` | `int8` |  Nullable |
| `tipo_id` | `int8` |  |

## Table `django_admin_log`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int4` | Primary Identity |
| `action_time` | `timestamptz` |  |
| `object_id` | `text` |  Nullable |
| `object_repr` | `varchar` |  |
| `action_flag` | `int2` |  |
| `change_message` | `text` |  |
| `content_type_id` | `int4` |  Nullable |
| `user_id` | `int8` |  |

## Table `papertrail_entry`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `timestamp` | `timestamptz` |  |
| `type` | `varchar` |  |
| `message` | `text` |  |
| `data` | `jsonb` |  Nullable |
| `external_key` | `varchar` |  Nullable |

## Table `papertrail_entryrelatedobject`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `relation_name` | `varchar` |  |
| `related_id` | `int4` |  |
| `entry_id` | `int8` |  |
| `related_content_type_id` | `int4` |  |

## Table `django_session`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `session_key` | `varchar` | Primary |
| `session_data` | `text` |  |
| `expire_date` | `timestamptz` |  |

## Table `src_cota`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `nome` | `varchar` |  |
| `codigo` | `varchar` |  |

## Table `django_migrations`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `app` | `varchar` |  |
| `name` | `varchar` |  |
| `applied` | `timestamptz` |  |

## Table `django_content_type`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int4` | Primary Identity |
| `app_label` | `varchar` |  |
| `model` | `varchar` |  |

## Table `auth_permission`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int4` | Primary Identity |
| `name` | `varchar` |  |
| `content_type_id` | `int4` |  |
| `codename` | `varchar` |  |

## Table `auth_group`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int4` | Primary Identity |
| `name` | `varchar` |  Unique |

## Table `auth_group_permissions`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `group_id` | `int4` |  |
| `permission_id` | `int4` |  |

## Table `src_curso`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `nome` | `varchar` |  |
| `codigo` | `varchar` |  |
| `ativo` | `bool` |  |
| `matricula` | `varchar` |  Nullable |

## Table `src_tipodocumento`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `nome` | `varchar` |  |
| `obrigatorio` | `bool` |  |
| `arquivo_obrigatorio` | `bool` |  |
| `codigo` | `varchar` |  |

## Table `src_turma`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `nome` | `varchar` |  |

## Table `src_user`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `password` | `varchar` |  |
| `last_login` | `timestamptz` |  Nullable |
| `is_superuser` | `bool` |  |
| `username` | `varchar` |  Unique |
| `first_name` | `varchar` |  |
| `last_name` | `varchar` |  |
| `email` | `varchar` |  |
| `is_staff` | `bool` |  |
| `is_active` | `bool` |  |
| `date_joined` | `timestamptz` |  |
| `cpf` | `varchar` |  |
| `matricula` | `varchar` |  |
| `data_nascimento` | `date` |  Nullable |
| `foto` | `varchar` |  Nullable |

## Table `src_user_groups`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `user_id` | `int8` |  |
| `group_id` | `int4` |  |

## Table `src_user_user_permissions`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `user_id` | `int8` |  |
| `permission_id` | `int4` |  |

## Table `src_cursoturma`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `ano` | `int4` |  |
| `curso_id` | `int8` |  |
| `turma_id` | `int8` |  |

## Table `src_aluno`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `nome` | `varchar` |  |
| `email` | `varchar` |  Unique |
| `matricula` | `varchar` |  Unique |
| `data_nascimento` | `date` |  |
| `ativo` | `bool` |  |
| `criado_em` | `timestamptz` |  |
| `curso_turma_id` | `int8` |  Nullable |
| `situacao` | `varchar` |  |
| `matriculado_presencialmente` | `bool` |  |
| `ano_ingresso` | `int4` |  |
| `cota_id` | `int8` |  Nullable |
| `sexo` | `varchar` |  |

## Table `src_documento`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `informacao` | `varchar` |  Nullable |
| `arquivo` | `varchar` |  Nullable |
| `criado_em` | `timestamptz` |  |
| `modificado_em` | `timestamptz` |  |
| `aluno_id` | `int8` |  |
| `criado_por_id` | `int8` |  Nullable |
| `modificado_por_id` | `int8` |  Nullable |
| `tipo_id` | `int8` |  |

## Table `django_admin_log`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int4` | Primary Identity |
| `action_time` | `timestamptz` |  |
| `object_id` | `text` |  Nullable |
| `object_repr` | `varchar` |  |
| `action_flag` | `int2` |  |
| `change_message` | `text` |  |
| `content_type_id` | `int4` |  Nullable |
| `user_id` | `int8` |  |

## Table `papertrail_entry`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `timestamp` | `timestamptz` |  |
| `type` | `varchar` |  |
| `message` | `text` |  |
| `data` | `jsonb` |  Nullable |
| `external_key` | `varchar` |  Nullable |

## Table `papertrail_entryrelatedobject`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `relation_name` | `varchar` |  |
| `related_id` | `int4` |  |
| `entry_id` | `int8` |  |
| `related_content_type_id` | `int4` |  |

## Table `django_session`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `session_key` | `varchar` | Primary |
| `session_data` | `text` |  |
| `expire_date` | `timestamptz` |  |

## Table `src_cota`

### Columns

| Name | Type | Constraints |
|------|------|-------------|
| `id` | `int8` | Primary Identity |
| `nome` | `varchar` |  |
| `codigo` | `varchar` |  |


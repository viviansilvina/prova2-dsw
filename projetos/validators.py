from django.core.exceptions import ValidationError

def validar_tamanho_arquivo(value):
    if value.size > 10 * 1024 * 1024:
        raise ValidationError(
            "O arquivo não pode ter mais de 10mb",
            params={"value": value},)
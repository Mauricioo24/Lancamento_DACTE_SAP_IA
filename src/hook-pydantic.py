# Hook personalizado para Pydantic
from PyInstaller.utils.hooks import collect_all

# Coleta todos os módulos relacionados ao Pydantic
datas, binaries, hiddenimports = collect_all('pydantic')

# Adiciona imports específicos que podem estar faltando
hiddenimports += [
    'pydantic.deprecated',
    'pydantic.deprecated.decorator',
    'pydantic.deprecated.class_validators',
    'pydantic.deprecated.fields',
    'pydantic.deprecated.parse',
    'pydantic.deprecated.types',
    'pydantic.deprecated.validators',
    'pydantic.deprecated.version',
    'pydantic.deprecated.warnings',
]

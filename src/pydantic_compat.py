# Arquivo de compatibilidade para Pydantic
# Simula os módulos obsoletos que o LangChain ainda tenta importar

import sys
from types import ModuleType


class MockModule(ModuleType):
    def __getattr__(self, name):
        # Retorna uma função vazia para qualquer atributo solicitado
        return lambda *args, **kwargs: None


# Cria módulos mock para os imports obsoletos
def create_mock_modules():
    mock_modules = [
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

    for module_name in mock_modules:
        if module_name not in sys.modules:
            mock_module = MockModule(module_name)
            sys.modules[module_name] = mock_module


# Executa a criação dos módulos mock
create_mock_modules()

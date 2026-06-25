from archtool.global_types import AppModule
from archtool.layers.default_layers import (
    ApplicationLayer,
    DomainLayer,
    InfrastructureLayer,
    PresentationLayer,
)

# Список слоёв: outermost → innermost
app_layers: list = [
    PresentationLayer,
    ApplicationLayer,
    DomainLayer,
    InfrastructureLayer,
]

# Все прикладные модули
APPS: list[AppModule] = [
    AppModule("app.users"),
    AppModule("app.todos"),
]

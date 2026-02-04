from abc import ABC, abstractmethod
from typing import List


class JamoaAzo(ABC):
    def __init__(self, ism: str) -> None:
        self.ism = ism

    @abstractmethod
    def vazifa(self) -> str:
        """Har bir rol uchun aniq vazifani qaytaradi."""
        raise NotImplementedError


class BackendDasturchi(JamoaAzo):
    def vazifa(self) -> str:
        return "API va ma'lumotlar bazasi bilan ishlaydi"


class FrontendDasturchi(JamoaAzo):
    def vazifa(self) -> str:
        return "UI va foydalanuvchi tajribasini yaratadi"


class Tester(JamoaAzo):
    def vazifa(self) -> str:
        return "Tizimni test qiladi"


def hisobot(azolar: List[JamoaAzo]) -> None:
    for a in azolar:
        print(f"Ism: {a.ism}, Vazifa: {a.vazifa()}")


# Test
jamoa = [
        BackendDasturchi("Marjona"),
        FrontendDasturchi("Maftuna"),
        Tester("G'anijon"),
    ]

hisobot(jamoa)
from typing import Any
from abc import ABC, abstractmethod


class DataProcessor(ABC):
    def __init__(self) -> None:
        self._ticket: list[str] = []
        self._pos: int = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        if not self._ticket:
            raise IndexError("No data available")

        result = (self._pos, self._ticket.pop(0))
        self._pos += 1
        return result


class NumericProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if not isinstance(data, bool) and isinstance(data, (int, float)):
            return True
        elif isinstance(data, list):
            for num in data:
                #  De Morganische Gesetz - Wenn Gegenteil getestet wird, dann
                #  wird aus >and< ein >or<
                if isinstance(num, bool) or not isinstance(num, (int, float)):
                    return False
            return True
        return False

    def ingest(self, data: Any) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric Data")
        if isinstance(data, list):
            for num in data:
                self._ticket.append(str(num))
        else:
            self._ticket.append(str(data))


class TextProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, str):
            return True
        elif isinstance(data, list):
            for string in data:
                if not isinstance(string, str):
                    return False
            return True
        return False

    def ingest(self, data: Any) -> None:
        if not self.validate(data):
            raise ValueError("Improper string Data")
        if isinstance(data, list):
            for elem in data:
                self._ticket.append(elem)
        else:
            self._ticket.append(data)


class LogProcessor(DataProcessor):
    pass


test = NumericProcessor()
print(test.validate([1,2,3,4]))
test.ingest([5,4,3,2,1])
print(test._ticket)
for i in range(3):
    print(test.output())

print()
string_test = TextProcessor()
print(string_test.validate(["string","test","s", True]))
string_test.ingest(["string","string2","string3","string5"])
for i in range(3):
    print(string_test.output())
string_test.ingest(["string","string2","string3","string5"])
for i in range(3):
    print(string_test.output())
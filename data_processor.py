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
                # [eine Aussage negiert wird,..]
                #  wird aus >and< ein >or<
                if isinstance(num, bool) or not isinstance(num, (int, float)):
                    return False
            return True
        return False

    def ingest(self, data: int | float | list[int | float]) -> None:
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

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Improper string Data")
        if isinstance(data, list):
            for elem in data:
                self._ticket.append(elem)
        else:
            self._ticket.append(data)


class LogProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, dict):
            if {"log_level", "log_message"} != data.keys():
                return False
            for value in data.values():
                if not isinstance(value, str) or not value:
                    return False
            return True

        elif isinstance(data, list):
            if not data:
                return False
            for entry in data:
                if not isinstance(entry, dict):
                    return False
                if {"log_level", "log_message"} != entry.keys():
                    return False
                for value in entry.values():
                    if not isinstance(value, str) or not value:
                        return False
            return True
        return False

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if not self.validate(data):
            raise ValueError("Invalid Dict Data")
        if isinstance(data, list):
            for item in data:
                log_entry = f"{item['log_level']}: {item['log_message']}"
                self._ticket.append(log_entry)
        else:
            log_entry = f"{data['log_level']}: {data['log_message']}"
            self._ticket.append(log_entry)


def main() -> None:
    print("=== Code Nexus - Data Processor ===")
    numeric = NumericProcessor()

    print("\nTesting Numeric Processor...")
    print(f" Trying to validate input '42': {numeric.validate(42)}")
    print(f" Trying to validate input 'Hello': {numeric.validate('Hello')}")
    print(" Test invalid ingestion of string 'foo' without prior validation:")
    try:
        numeric.ingest("foo")  # type: ignore[arg-type]
    except ValueError as e:
        print(f" Got exception: {e}")

    print(" Processing data: [1, 2, 3, 4, 5]")
    numeric.ingest([1, 2, 3, 4, 5])
    print(" Extracting 3 values...")
    for _ in range(3):
        rank, value = numeric.output()
        print(f" Numeric value {rank}: {value}")

    text = TextProcessor()

    print("\nTesting Text Processor...")
    print(f" Trying to validate input '42': {text.validate(42)}")

    txt = ["Hello", "Nexus", "World"]
    print(f" Processing data: {txt}")
    text.ingest(txt)
    print(" Extracting 1 values...")
    rank, value = text.output()
    print(f" Text value {rank}: {value}")

    log = LogProcessor()

    print("\nTesting Log Processor...")
    print(f" Trying to validate input 'Hello': {log.validate('Hello')}")

    print(
        " Processing data: [{'log_level': 'NOTICE', 'log_message':"
        " 'Connection to server'}, {'log_level': 'ERROR'"
        ", 'log_message': 'Unauthorized access!!'}]")
    log.ingest(
        [{'log_level': 'NOTICE', 'log_message': 'Connection to server'},
            {'log_level': 'ERROR', 'log_message': 'Unauthorized access!!'}])
    print(" Extracting 2 values...")
    for _ in range(2):
        rank, value = log.output()
        print(f" Log entry {rank}: {value}")


if __name__ == "__main__":
    main()

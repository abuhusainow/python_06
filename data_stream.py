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


class DataStream:
    def __init__(self) -> None:
        self._processors: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self._processors.append(proc)

    def process_stream(self, stream: list[Any]) -> None:
        for item in stream:
            item_handled = False
            for proc in self._processors:
                if proc.validate(item):
                    proc.ingest(item)
                    item_handled = True
                    break
            if not item_handled:
                print("DataStream error - Can't process element in",
                      f"strem: {item}")

    def print_processors_stats(self) -> None:
        if len(self._processors) == 0:
            print("No processor found, no data")
            return
        for proc in self._processors:
            remaining_tickets = len(proc._ticket)
            total_tickets = proc._pos + remaining_tickets
            name = proc.__class__.__name__.replace("Processor", " Processor")
            print(
                f"{name}: total {total_tickets} items processed,",
                f"remaining {remaining_tickets} on processor"
            )


def main() -> None:
    print("=== Code Nexus - Data Stream ===\n")
    print("Initialize Data Stream...")
    data_stream = DataStream()
    print("== DataStream statistics ==")
    data_stream.print_processors_stats()

    print("\nRegistering Numeric Processor\n")
    numeric_processor = NumericProcessor()
    data_stream.register_processor(numeric_processor)
    first_batch: list[Any] = [
        "Hello world", [3.14, -1, 2.71],
        [{
            "log_level": "WARNING",
            "log_message": "Telnet access! Use ssh instead"
            },
            {
            "log_level": 'INFO',
            "log_message": "User wil isconnected"
        }], 42, ["Hi", "five"]
    ]

    print(f"Send first batch of data on stream: {first_batch}")
    data_stream.process_stream(first_batch)
    print("== DataStream statistics ==")
    data_stream.print_processors_stats()
    print("\nRegistering other data processors")

    text_processor = TextProcessor()
    log_processor = LogProcessor()
    data_stream.register_processor(text_processor)
    data_stream.register_processor(log_processor)

    print("Send the same batch again")
    print("== DataStream statistics ==")
    data_stream.process_stream(first_batch)
    data_stream.print_processors_stats()

    print("\nConsume some elements from the data processors: "
          "Numeric 3, Text 2, Log 1")
    print("== DataStream statistics ==")
    for _ in range(3):
        numeric_processor.output()
    for _ in range(2):
        text_processor.output()
    log_processor.output()

    data_stream.print_processors_stats()


if __name__ == "__main__":
    main()

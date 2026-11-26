from abc import abstractmethod, ABC
from typing import Any


class DataProcessor(ABC):
    def __init__(self) -> None:
        self._data: list[str] = []
        self._count: int = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        self.validate(data)

    def output(self) -> tuple[int, str]:
        tmp = self._count
        self._count += 1
        out_data = self._data.pop(0)
        return (tmp, out_data,)


class NumericProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, (int, float)) and not isinstance(data, bool):
            return True
        elif isinstance(data, list):
            for item in data:
                if not (
                    isinstance(item, (int, float))
                    and not isinstance(item, bool)
                ):
                    return False
            return True
        else:
            return False

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")
        if isinstance(data, list):
            for item in data:
                self._data.append(str(item))
        else:
            self._data.append(str(data))


class TextProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, str):
            return True
        elif isinstance(data, list):
            for item in data:
                if not isinstance(item, str):
                    return False
            return True
        else:
            return False

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Invalid Data")
        if isinstance(data, list):
            for item in data:
                self._data.append(item)
        else:
            self._data.append(data)


class LogProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, dict):
            for key, value in data.items():
                if not (isinstance(key, str) and isinstance(value, str)):
                    return False
            return True
        elif isinstance(data, list):
            for item in data:
                if not (isinstance(item, dict)):
                    return False
                for key, value in item.items():
                    if not (isinstance(key, str) and isinstance(value, str)):
                        return False
            return True
        else:
            return False

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if not self.validate(data):
            raise ValueError("Invalid data")
        if isinstance(data, dict):
            self._data.append(": ".join(data.values()))
        else:
            for item in data:
                self._data.append(": ".join(item.values()))


class DataStream:
    def __init__(self) -> None:
        self.proc_list: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self.proc_list.append(proc)

    def process_stream(self, stream: list[Any]) -> None:
        for stream_item in stream:
            processed = False
            for proc_list_item in self.proc_list:
                if proc_list_item.validate(stream_item):
                    proc_list_item.ingest(stream_item)
                    processed = True
                    break
            if not processed:
                print("DataStream error - Can't process element "
                      f"in stream: {stream_item}")

    def print_processors_stats(self) -> None:
        if not self.proc_list:
            print("No processor found, no data")
        else:
            for proc in self.proc_list:
                name = proc.__class__.__name__.replace(
                    "Processor", " Processor"
                    )
                remaining = len(proc._data)
                total = proc._count + remaining
                print(f"{name}: total {total} items processed, "
                      f"remaining {remaining} on processor")


if __name__ == "__main__":
    print("=== Code Nexus - Data Stream ===\n\nInitialize Data Stream...")
    print("== DataStream statistics ==")
    proc = DataStream()
    proc.print_processors_stats()
    print("Registering Numeric Processor\n")

    # FIRST DATA
    stream = ['Hello world', [3.14, -1, 2.71],
              [{'log_level': 'WARNING', 'log_message': 'Telnet access!'
                ' Use ssh instead'},
               {'log_level': 'INFO', 'log_message': 'User wil is connected'}],
              42, ['Hi', 'five']]
    print(f"Send first batch of data on stream: {stream}")
    proc.register_processor(NumericProcessor())
    proc.process_stream(stream)
    print("== DataStream statistics ==")
    proc.print_processors_stats()
    print("Registering other data processors\n"
          "Send the same batch again")

    # REGISTER OTHER DATA PROCESSORS
    proc.register_processor(TextProcessor())
    proc.register_processor(LogProcessor())
    proc.process_stream(stream)
    proc.print_processors_stats()

    # CONSUMING ELEMENTS
    print("Consume some elements from the data processors: "
          "Numeric 3, Text 2, Log 1\n"
          "== DataStream statistics ==")
    for i in (0, 1, 2):
        proc.proc_list[0].output()
    for i in (0, 1):
        proc.proc_list[1].output()
    proc.proc_list[2].output()
    proc.print_processors_stats()

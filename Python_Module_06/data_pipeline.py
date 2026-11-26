from abc import abstractmethod, ABC
from typing import Any
from typing import Protocol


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


class ExportPlugin(Protocol):
    def process_output(self, data: list[tuple[int, str]]) -> None:
        pass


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

    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
        for proc in self.proc_list:
            lot: list[tuple[int, str]] = []
            i = 0
            while i < nb and proc._data:
                lot.append(proc.output())
                i += 1
            plugin.process_output(lot)


class CSVPlugin:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        values_list: list[str] = []
        print("CSV Output:")
        for item in data:
            values_list.append(item[1])
        print(",".join(values_list))


class JSONPlugin:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        values_list: list[str] = []
        for item in data:
            values_list.append(f'"item_{item[0]}": "{item[1]}"')
        print(f'JSON Output:\n{{{", ".join(values_list)}}}')


if __name__ == "__main__":
    print("=== Code Nexus - Data Pipeline ===\n"
          "\nInitialize Data Stream...\n"
          "\n== DataStream statistics ==")
    proc = DataStream()
    proc.print_processors_stats()
    stream = ['Hello world', [3.14, -1, 2.71],
              [{'log_level': 'WARNING',
                'log_message': 'Telnet access! Use ssh instead'},
               {'log_level': 'INFO', 'log_message': 'User wil is connected'}
               ], 42, ['Hi', 'five']
              ]
    proc.register_processor(NumericProcessor())
    proc.register_processor(TextProcessor())
    proc.register_processor(LogProcessor())

    print("\nRegistering Processors\n"
          f"\nSend first batch of data on stream: {stream}")
    proc.process_stream(stream)
    print("\n== DataStream statistics ==")
    proc.print_processors_stats()

    print("\nSend 3 processed data from each processor to a CSV plugin:")
    proc.output_pipeline(3, CSVPlugin())

    print("\n== DataStream statistics ==")
    proc.print_processors_stats()

    stream = [21, ['I love AI', 'LLMs are wonderful', 'Stay healthy'],
              [{'log_level': 'ERROR', 'log_message': '500 server crash'},
               {'log_level': 'NOTICE', 'log_message':
                'Certificate expires in 10 days'}],
              [32, 42, 64, 84, 128, 168], 'World hello']
    proc.process_stream(stream)
    print(f"Send another batch of data: {stream}")
    print("\n== DataStream statistics ==")
    proc.print_processors_stats()
    print("\nSend 5 processed data from each processor to a JSON plugin:")
    proc.output_pipeline(5, JSONPlugin())
    print("\n== DataStream statistics ==")
    proc.print_processors_stats()

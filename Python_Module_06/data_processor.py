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


if __name__ == "__main__":
    print("=== Code Nexus - Data Processor ===\n")

    # TEST NUMERIC PROCESSOR
    print("Testing Numeric Processor...")
    print("Trying to validate input '42': "
          f"{NumericProcessor().validate(42)}")
    print("Trying to validate input 'Hello': "
          f"{NumericProcessor().validate('Hello')}")
    print("Test invalid ingestion of string 'foo' "
          "without prior validation: ")
    try:
        NumericProcessor().ingest('foo')
    except ValueError as error:
        print(f"Got exception: {error}")

    print("Processing data: [1, 2, 3, 4, 5]")
    num_proc = NumericProcessor()
    num_proc.ingest([1, 2, 3, 4, 5])
    print("Extracting 3 values")
    for i in (0, 1, 2):
        print(f"Numeric value {i}: {num_proc.output()[1]}")

    # TEST TEXTPROCESSOR
    print("\nTesting Text Processor...")
    print("Trying to validate input '42': "
          f"{TextProcessor().validate(42)}")
    print("Processing data: ['Hello', 'Nexus', 'World']")
    text_proc = TextProcessor()
    text_proc.ingest(["Hello", "Nexus", "World"])
    print("Extracting 1 value:\n"
          f"Text value 0: {text_proc.output()[1]}")

    # TEST LOG PROCESSOR
    print("\nTesting Log Processor...")
    print("Trying to validate input 'Hello': "
          f"{LogProcessor().validate('Hello')}")
    print("Processing data: [{'log_level': 'NOTICE', 'log_message':"
          " 'Connection to server'}, {'log_level': 'ERROR', "
          "'log_message': 'Unauthorized access!!'}] ")
    log_proc = LogProcessor()
    log_proc.ingest([{'log_level': 'NOTICE',
                      'log_message': 'Connection to server'},
                     {'log_level': 'ERROR',
                      'log_message': 'Unauthorized access!!'}]
                    )
    print("Extracting 2 values...")
    log_tmp = log_proc.output()
    print(f"Log entry {log_tmp[0]}: {log_tmp[1]}")
    log_tmp = log_proc.output()
    print(f"Log entry {log_tmp[0]}: {log_tmp[1]}")

class InvalidRollNumberError(Exception):
    """Raised when roll number or name is invalid."""
    pass


class Student:
    def __init__(self, roll_no: str, name: str):
        clean_roll = roll_no.strip().upper()
        clean_name = name.strip()
        if not clean_roll or not clean_name:
            raise InvalidRollNumberError("Roll number and name can't be empty.")
        self._roll_no = clean_roll
        self._name = clean_name

    @property
    def roll_no(self) -> str:
        return self._roll_no

    @property
    def name(self) -> str:
        return self._name

    def info(self) -> str:
        return f"{self._roll_no} - {self._name}"


class AuditStudent(Student):
    """Inheritance + method overriding example."""
    def __init__(self, roll_no: str, name: str, remark: str = "Audit"):
        super().__init__(roll_no, name)
        self.remark = remark

    def info(self) -> str:
        return f"{self._roll_no} - {self._name} ({self.remark})"


class Course:
    def __init__(self, code: str, name: str):
        self.code = code.strip().upper()
        self.name = name.strip()

    def __str__(self) -> str:
        return f"{self.code} ({self.name})"
    
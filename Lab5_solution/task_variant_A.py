class AutoRegisterMeta(type):

    _registry: dict[str, type] = {}

    def __new__(mcs, name, bases, namespace):


        cls = super().__new__(mcs, name, bases, namespace)
        mcs._registry[name] = cls
        return cls

    @classmethod
    def get_registry(mcs) -> dict[str, type]:
        return mcs._registry.copy()

    @classmethod
    def get_class(mcs, name: str) -> type | None:
        return mcs._registry.get(name)


class TypeValidator:

    def __init__(self, expected_type):

        self.expected_type = expected_type

    def __set_name__(self, owner, name):

        self.name = name
        self.storage_name = f"_{name}"

    def __get__(self, obj, objtype=None):

        if obj is None:
            return self
        return getattr(obj, self.storage_name)

    def __set__(self, obj, value):

        if not isinstance(value, self.expected_type):
            raise TypeError(f"Недопустимый тип для {self.name}: {type(value).__name__}")
        setattr(obj, self.storage_name, value)


class Product(metaclass=AutoRegisterMeta):

    name = TypeValidator(str)
    price = TypeValidator((int, float))
    quantity = TypeValidator(int)

    def __init__(self, name: str, price: float, quantity: int):

        self.name = name
        self.price = price
        self.quantity = quantity

    @classmethod
    def from_dict(cls, data: dict) -> "Product":
        return cls(data["name"], data["price"], data["quantity"])

    @classmethod
    def from_string(cls, s: str) -> "Product":
        name, price, quantity = s.rsplit(":", 2)
        return cls(name.strip(), float(price), int(quantity))

    def __repr__(self) -> str:

        return f"{type(self).__name__}({self.name!r}, {self.price!r}, {self.quantity!r})"


class Service(metaclass=AutoRegisterMeta):

    name = TypeValidator(str)
    hourly_rate = TypeValidator((int, float))
    hours = TypeValidator((int, float))

    def __init__(self, name: str, hourly_rate: float, hours: float):

        self.name = name
        self.hourly_rate = hourly_rate
        self.hours = hours

    @classmethod
    def from_dict(cls, data: dict) -> "Service":

        return cls(data["name"], data["hourly_rate"], data["hours"])

    def total_cost(self) -> float:
        return self.hourly_rate * self.hours

    def __repr__(self) -> str:

        return f"{type(self).__name__}({self.name!r}, {self.hourly_rate!r}, {self.hours!r})"


if __name__ == "__main__":
    print("Lab05 — Вариант A: Метаклассы + Дескрипторы")
    print(AutoRegisterMeta.get_registry())
    print(Product.from_string("Книга:500:2"))
    print(Service.from_dict({"name": "Урок", "hourly_rate": 800, "hours": 1.5}).total_cost())

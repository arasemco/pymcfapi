from attrs import asdict, define


@define
class BaseModel:
    def to_dict(self) -> dict:
        return asdict(self)

    def __getitem__(self, key):
        return self.to_dict()[key]

    def keys(self):
        return self.to_dict().keys()

    def __iter__(self):
        return iter(self.keys())

    def __len__(self):
        return len(self.to_dict())

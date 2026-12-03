"""Model API'sinin testlerde kullanılan sahtesi.

Yanıtlar önceden yazılır; böylece ajan döngüsü ağ, anahtar ve maliyet olmadan,
her çalıştırmada aynı sonuçla sınanır.
"""

from types import SimpleNamespace


def text(value: str):
    return SimpleNamespace(type="text", text=value)


def tool_use(name: str, tool_use_id: str = "toolu_1", **tool_input):
    return SimpleNamespace(type="tool_use", id=tool_use_id, name=name, input=tool_input)


def response(*blocks, stop_reason=None, input_tokens=1000, output_tokens=50, cache_write=0, cache_read=0):
    if stop_reason is None:
        stop_reason = "tool_use" if any(block.type == "tool_use" for block in blocks) else "end_turn"
    usage = SimpleNamespace(
        input_tokens=input_tokens,
        output_tokens=output_tokens,
        cache_creation_input_tokens=cache_write,
        cache_read_input_tokens=cache_read,
    )
    return SimpleNamespace(content=list(blocks), stop_reason=stop_reason, usage=usage)


class FakeStream:
    """`client.messages.stream(...)` sonucunun sahtesi: metni küçük parçalar halinde verir."""

    def __init__(self, message, chunk: int):
        self._message = message
        self._chunk = chunk

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return None

    @property
    def text_stream(self):
        for block in self._message.content:
            if block.type == "text":
                for start in range(0, len(block.text), self._chunk):
                    yield block.text[start : start + self._chunk]

    def get_final_message(self):
        return self._message


class FakeClient:
    """`client.messages.create(...)` ve `.stream(...)` çağrılarını sırayla, yazılmış yanıtlarla karşılar."""

    def __init__(self, *script, stream_chunk: int = 5):
        self.script = list(script)  # yanıt ya da fırlatılacak hata
        self.stream_chunk = stream_chunk
        self.requests: list[dict] = []
        self.messages = self

    def create(self, **kwargs):
        # Ajan mesaj listesine ekleme yapmayı sürdürür; o anki hali saklanır.
        self.requests.append({**kwargs, "messages": list(kwargs["messages"])})
        if not self.script:
            raise AssertionError("Sahte istemcide yanıt kalmadı: ajan beklenenden fazla çağrı yaptı")
        item = self.script.pop(0)
        if isinstance(item, Exception):
            raise item
        return item

    def stream(self, **kwargs):
        return FakeStream(self.create(**kwargs), self.stream_chunk)

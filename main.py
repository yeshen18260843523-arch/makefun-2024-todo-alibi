import pathlib

class TodoAlibi:
    def __init__(self):
        self.verdict = (
            "That 2024 TODO is not forgotten; it is load-bearing documentation "
            "proving past me knew exactly what future me would ignore."
        )

    def file_it(self):
        if not 110 <= len(self.verdict) <= 160:
            raise ValueError("alibi must stay within 110-160 characters")
        if "2024 TODO" not in self.verdict or "\n" in self.verdict:
            raise ValueError("expected one line naming the 2024 TODO")
        if self.verdict.index("past me") > self.verdict.index("future me"):
            raise ValueError("past me must be introduced before future me")
        folder = pathlib.Path("/output")
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "entry.txt").write_text(self.verdict, encoding="utf-8")
        print(len(self.verdict))


if __name__ == "__main__":
    TodoAlibi().file_it()

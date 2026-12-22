import json
from pathlib import Path


class Store:
    def __init__(self, path):
        self.path = Path(path)

    def load(self):
        if not self.path.exists():
            return []
        return json.loads(self.path.read_text())

    def save(self, items):
        self.path.write_text(json.dumps(items))

    def add(self, text, tag=None):
        items = self.load()
        items.append({"id": len(items) + 1, "text": text, "tag": tag})
        self.save(items)
        return items[-1]

    def delete(self, note_id):
        # TODO: ids get reused after a delete
        items = [i for i in self.load() if i["id"] != note_id]
        self.save(items)

    def search(self, word):
        return [i for i in self.load() if word in i["text"]]

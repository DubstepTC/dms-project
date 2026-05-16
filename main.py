# Имитация программного кода ИС "Делопроизводство"
# Модуль: Главная логика системы управления документами

class Document:
    def __init__(self, doc_id, title, doc_type, status="Новый"):
        self.doc_id = doc_id
        self.title = title
        self.doc_type = doc_type
        self.status = status

    def register_document(self):
        print(f"[УСПЕШНО] Документ №{self.doc_id} '{self.title}' успешно зарегистрирован в системе.")

    def change_status(self, new_status):
        self.status = new_status
        print(f"[СТАТУС] Статус документа №{self.doc_id} изменен на: {self.status}")

# Пример работы программы
if __name__ == "__main__":
    print("--- Запуск ИС Делопроизводство ---")
    doc1 = Document(doc_id="ВХ-2026-001", title="Приказ о проведении практики", doc_type="Входящий")
    doc1.register_document()
    doc1.change_status("На исполнении")

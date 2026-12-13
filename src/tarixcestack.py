import time


class ActionNode:
    def __init__(self, action_id, action_name):
        self.action_id = action_id
        self.action_name = action_name
        self.recorded_at = time.strftime("%H:%M:%S")
        self.next = None


class UndoStack:
    def __init__(self):
        self.top = None
        self.total_actions = 0

    def push_action(self, action_id, action_name):
        node = ActionNode(action_id, action_name)
        node.next = self.top
        self.top = node
        self.total_actions += 1
        print(f"Əlavə edildi: '{action_name}' | ID: {action_id} | Saat: {node.recorded_at}")

    def undo_action(self):
        if self.top is None:
            print("Geri qaytarılacaq əməliyyat yoxdur, stack boşdur.")
            return None
        popped = self.top
        self.top = popped.next
        popped.next = None
        self.total_actions -= 1
        print(f"Ləğv olundu (Undo): '{popped.action_name}' (ID: {popped.action_id})")
        return popped

    def current_action(self):
        if self.top is None:
            print("Hazırda aktiv əməliyyat yoxdur.")
            return None
        curr = self.top
        print(f"Aktiv əməliyyat -> ID: {curr.action_id} | Ad: {curr.action_name} | Saat: {curr.recorded_at}")
        return curr

    def display_history(self):
        if self.top is None:
            print("Tarixçə siyahısı boşdur.")
            return
        ptr = self.top
        step = 1
        print("\n=== Brauzer Tarixçəsi (TOP -> BOTTOM) ===")
        while ptr is not None:
            tag = " [TOP]" if step == 1 else ""
            print(f"{step}. [ID: {ptr.action_id}] {ptr.action_name} ({ptr.recorded_at}){tag}")
            ptr = ptr.next
            step += 1
        print("------------------------------------------\n")

    def count_actions(self):
        print(f"Tarixçədəki əməliyyatların sayı: {self.total_actions}")
        return self.total_actions


def main():
    stack = UndoStack()

    while True:
        print("\n--- Brauzer Tarixçəsi Meneceri (Stack) ---")
        print("1. Səhifəyə daxil ol / Əməliyyat yerinə yetir")
        print("2. Geri qayıt / Əməliyyatı ləğv et (Undo)")
        print("3. Cari səhifəni/əməliyyatı göstər")
        print("4. Tam tarixçəni göstər")
        print("5. Əməliyyatların sayını göstər")
        print("6. Çıxış")

        choice = input("Seçiminizi daxil edin (1-6): ").strip()

        if choice == "1":
            try:
                a_id = int(input("Əməliyyat ID: ").strip())
                a_name = input("Əməliyyat və ya Səhifə Adı: ").strip()
                stack.push_action(a_id, a_name)
            except ValueError:
                print("Əməliyyat ID tam ədəd olmalıdır!")
        elif choice == "2":
            stack.undo_action()
        elif choice == "3":
            stack.current_action()
        elif choice == "4":
            stack.display_history()
        elif choice == "5":
            stack.count_actions()
        elif choice == "6":
            print("Proqramdan çıxılır...")
            break
        else:
            print("Yanlış seçim! Yenidən cəhd edin.")


if __name__ == "__main__":
    main()

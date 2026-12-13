class PassengerNode:
    def __init__(self, passenger_id, name, flight_number):
        self.passenger_id = passenger_id
        self.name = name
        self.flight_number = flight_number
        self.next = None


class AirportQueue:
    def __init__(self):
        self.front = None
        self.rear = None
        self.total_passengers = 0

    def enqueue(self, passenger_id, name, flight_number):
        node = PassengerNode(passenger_id, name, flight_number)
        if self.rear is None:
            self.front = node
            self.rear = node
        else:
            self.rear.next = node
            self.rear = node
        self.total_passengers += 1
        print(f"Növbəyə salındı: {name} | ID: {passenger_id} | Reys: {flight_number}")

    def dequeue(self):
        if self.front is None:
            print("Növbə boşdur, qeydiyyatdan keçiriləcək sərnişin yoxdur.")
            return None
        departing = self.front
        self.front = departing.next
        if self.front is None:
            self.rear = None
        departing.next = None
        self.total_passengers -= 1
        print(f"Qeydiyyat tamamlandı: {departing.name} (Reys: {departing.flight_number})")
        return departing

    def peek(self):
        if self.front is None:
            print("Növbədə sərnişin yoxdur.")
            return None
        nxt = self.front
        print(f"Növbəti sərnişin -> ID: {nxt.passenger_id} | Ad: {nxt.name} | Reys: {nxt.flight_number}")
        return nxt

    def display_queue(self):
        if self.front is None:
            print("Qeydiyyat növbəsi boşdur.")
            return
        cursor = self.front
        step = 1
        print("\n=== Hava Limanı Qeydiyyat Növbəsi (FRONT -> REAR) ===")
        while cursor is not None:
            print(f"{step}. [ID: {cursor.passenger_id}] {cursor.name} — Reys: {cursor.flight_number}")
            cursor = cursor.next
            step += 1
        print("SON (REAR)\n")

    def count_passengers(self):
        print(f"Növbədəki sərnişinlərin sayı: {self.total_passengers}")
        return self.total_passengers


def main():
    queue = AirportQueue()

    while True:
        print("\n--- Airport Check-in Queue System (Queue) ---")
        print("1. Sərnişin əlavə et (Enqueue)")
        print("2. Qeydiyyatdan keçir (Dequeue)")
        print("3. Növbəti sərnişinə bax (Peek)")
        print("4. Növbəni göstər")
        print("5. Sərnişinlərin sayını göstər")
        print("6. Çıxış")

        choice = input("Seçiminizi daxil edin (1-6): ").strip()

        if choice == "1":
            try:
                p_id = int(input("Sərnişin ID: ").strip())
                p_name = input("Sərnişinin Adı: ").strip()
                flight = input("Reys nömrəsi (Flight Number): ").strip()
                queue.enqueue(p_id, p_name, flight)
            except ValueError:
                print("Sərnişin ID tam ədəd olmalıdır!")
        elif choice == "2":
            queue.dequeue()
        elif choice == "3":
            queue.peek()
        elif choice == "4":
            queue.display_queue()
        elif choice == "5":
            queue.count_passengers()
        elif choice == "6":
            print("Proqramdan çıxılır...")
            break
        else:
            print("Yanlış seçim! Yenidən cəhd edin.")


if __name__ == "__main__":
    main()
class SongNode:
    def __init__(self, song_id, title, artist, duration):
        self.song_id = song_id
        self.title = title
        self.artist = artist
        self.duration = duration
        self.next = None


class Playlist:
    def __init__(self):
        self.head = None
        self.total_songs = 0

    def add_song(self, song_id, title, artist, duration):
        node = SongNode(song_id, title, artist, duration)
        if self.head is None:
            self.head = node
        else:
            ptr = self.head
            while ptr.next is not None:
                ptr = ptr.next
            ptr.next = node
        self.total_songs += 1
        print(f"Əlavə olundu: {title} — {artist} ({duration} san.)")

    def delete_song(self, song_id):
        if self.head is None:
            print("Playlist boşdur, silinəcək mahnı tapılmadı.")
            return

        if self.head.song_id == song_id:
            self.head = self.head.next
            self.total_songs -= 1
            print(f"ID {song_id} olan mahnı siyahıdan silindi.")
            return

        prev_node = self.head
        curr_node = self.head.next
        while curr_node is not None and curr_node.song_id != song_id:
            prev_node = curr_node
            curr_node = curr_node.next

        if curr_node is None:
            print(f"ID {song_id} üzrə mahnı tapılmadı.")
            return

        prev_node.next = curr_node.next
        self.total_songs -= 1
        print(f"ID {song_id} olan mahnı siyahıdan silindi.")

    def search_song(self, title):
        curr = self.head
        matched = False
        query = title.strip().lower()
        while curr is not None:
            if curr.title.lower() == query:
                print(
                    f"Tapıldı -> ID: {curr.song_id} | Mahnı: {curr.title} | "
                    f"İfaçı: {curr.artist} | Müddət: {curr.duration}s"
                )
                matched = True
            curr = curr.next
        if not matched:
            print(f"'{title}' adlı mahnı tapılmadı.")

    def display_playlist(self):
        if self.head is None:
            print("Playlist hal-hazırda boşdur.")
            return

        curr = self.head
        order = 1
        print("\n=== Playlist Siyahısı ===")
        while curr is not None:
            print(f"{order}. [ID: {curr.song_id}] {curr.title} - {curr.artist} ({curr.duration}s)")
            curr = curr.next
            order += 1
        print("SON (None)\n")

    def count_songs(self):
        print(f"Siyahıdakı mahnı sayı: {self.total_songs}")
        return self.total_songs

    def play_next_song(self):
        if self.head is None:
            print("Səsləndirmək üçün mahnı yoxdur.")
            return
        playing = self.head
        print(f"İndi səslənir: {playing.title} — {playing.artist}")
        self.head = playing.next
        self.total_songs -= 1


def main():
    playlist = Playlist()

    while True:
        print("\n--- Smart Music Playlist ---")
        print("1. Add Song")
        print("2. Delete Song")
        print("3. Search Song")
        print("4. Display Playlist")
        print("5. Play Next Song")
        print("6. Count Songs")
        print("7. Exit")

        choice = input("Seçiminizi daxil edin (1-7): ").strip()

        if choice == "1":
            try:
                song_id = int(input("Song ID: ").strip())
                title = input("Song Name: ").strip()
                artist = input("Artist: ").strip()
                duration = int(input("Duration (sec): ").strip())
                playlist.add_song(song_id, title, artist, duration)
            except ValueError:
                print("ID və müddət tam ədəd olmalıdır!")
        elif choice == "2":
            try:
                song_id = int(input("Silinəcək Song ID: ").strip())
                playlist.delete_song(song_id)
            except ValueError:
                print("Song ID tam ədəd olmalıdır!")
        elif choice == "3":
            title = input("Axtarılan mahnı adı: ").strip()
            playlist.search_song(title)
        elif choice == "4":
            playlist.display_playlist()
        elif choice == "5":
            playlist.play_next_song()
        elif choice == "6":
            playlist.count_songs()
        elif choice == "7":
            print("Çıxış edilir...")
            break
        else:
            print("Düzgün seçim edin (1-7).")


if __name__ == "__main__":
    main()
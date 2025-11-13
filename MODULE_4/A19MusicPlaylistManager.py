# 🚀 PROJECT 1: 🎵 Music Playlist Manager
"""
(Doubly + Circular Linked List — Real-world Navigation Project)
"""
# 🎯 Concept:
"""
Simulate a music player where each song is a node in a circular doubly linked list — allowing you to:
Add a new song
Delete a song
Move to the next or previous song
Loop through playlist infinitely

🧠 Concepts Covered:
Doubly Linked List (next + prev pointers)
Circular linking (last node connects to head)
Traversal logic (forward + backward)
Deletion logic using node references
"""


# ================================================================
# 🎵 MUSIC PLAYLIST MANAGER USING CIRCULAR DOUBLY LINKED LIST
# ================================================================

class Song:
    def __init__(self, title):
        self.title = title
        self.next = None
        self.prev = None


class MusicPlaylist:
    def __init__(self):
        self.head = None
        self.current = None

    # Add new song to playlist
    def add_song(self, title):
        new_song = Song(title)
        if self.head is None:
            self.head = new_song
            new_song.next = new_song
            new_song.prev = new_song
        else:
            tail = self.head.prev
            tail.next = new_song
            new_song.prev = tail
            new_song.next = self.head
            self.head.prev = new_song

        print(f"🎧 Added: {title}")

    # Play current song
    def play_current(self):
        if not self.current:
            self.current = self.head
        if self.current:
            print(f"🎶 Now playing: {self.current.title}")

    # Next song
    def next_song(self):
        if self.current:
            self.current = self.current.next
            self.play_current()

    # Previous song
    def prev_song(self):
        if self.current:
            self.current = self.current.prev
            self.play_current()

    # Delete a song by title
    def delete_song(self, title):
        if not self.head:
            print("Playlist empty.")
            return

        curr = self.head
        while True:
            if curr.title == title:
                if curr.next == curr:  # only one song
                    self.head = None
                else:
                    curr.prev.next = curr.next
                    curr.next.prev = curr.prev
                    if curr == self.head:
                        self.head = curr.next
                print(f"❌ Deleted: {title}")
                return
            curr = curr.next
            if curr == self.head:
                break
        print("Song not found!")

    # Display playlist
    def show_playlist(self):
        if not self.head:
            print("Playlist is empty!")
            return
        print("📜 Playlist:")
        temp = self.head
        while True:
            print("•", temp.title)
            temp = temp.next
            if temp == self.head:
                break


# ================================================================
# 🎬 DEMO
# ================================================================
# if __name__ == "__main__":
playlist = MusicPlaylist()
playlist.add_song("Shape of You")
playlist.add_song("Perfect")
playlist.add_song("Believer")
playlist.add_song("Attention")

playlist.show_playlist()

playlist.play_current()
playlist.next_song()
playlist.next_song()
playlist.prev_song()

playlist.delete_song("Perfect")
playlist.show_playlist()

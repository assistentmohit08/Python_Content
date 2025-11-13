"""⚙️ PROJECT 2: 🌐 Browser History Navigation System

(Doubly Linked List — Navigation & Undo/Redo Simulation)

🎯 Concept:
Simulate a browser that supports:
Visit new pages
Go backward
Go forward

🧠 Concepts Covered:
Doubly Linked List
Stack-like behavior using pointers
Forward/backward navigation logic"""


# ================================================================
# 🌐 BROWSER HISTORY NAVIGATION USING DOUBLY LINKED LIST
# ================================================================

class Page:
    def __init__(self, url):
        self.url = url
        self.next = None
        self.prev = None


class BrowserHistory:
    def __init__(self):
        self.current = None

    # Visit a new page
    def visit_page(self, url):
        new_page = Page(url)
        if self.current:
            self.current.next = new_page
            new_page.prev = self.current
        self.current = new_page
        print(f"🌍 Visited: {url}")

    # Go back
    def go_back(self):
        if self.current and self.current.prev:
            self.current = self.current.prev
            print(f"⬅️ Back to: {self.current.url}")
        else:
            print("🚫 No previous page!")

    # Go forward
    def go_forward(self):
        if self.current and self.current.next:
            self.current = self.current.next
            print(f"➡️ Forward to: {self.current.url}")
        else:
            print("🚫 No next page!")

    # Show current page
    def current_page(self):
        if self.current:
            print(f"🖥️ Current page: {self.current.url}")
        else:
            print("Browser empty!")


# ================================================================
# 🎬 DEMO
# ================================================================
if __name__ == "__main__":
    browser = BrowserHistory()

    browser.visit_page("google.com")
    browser.visit_page("youtube.com")
    browser.visit_page("github.com")

    browser.current_page()
    browser.go_back()
    browser.go_back()
    browser.go_forward()
    browser.visit_page("leetcode.com")
    browser.current_page()

# 
"""A virtual environment is like a private workspace for each Python project.
It has its own Python version and libraries, separate from others.

Virtual Environment एक अलग कमरा है —
हर project का अपना कमरा होता है जहाँ अपनी libraries रखी जाती हैं, ताकि दूसरे project से गड़बड़ न हो।"""



# 🧩 Real-Life Analogy
"""Imagine you are a chef 👨‍🍳 working on two recipes:

One needs chili powder v1.0

Another needs chili powder v2.0

If both use the same kitchen (same shelf), they’ll conflict.
So, you make two separate kitchens — each with its own ingredients.
That’s what virtual environments do."""




# 🔹 WHY WE USE VIRTUAL ENVIRONMENTS
"""| Problem           | Without venv                     | With venv                       |
| ----------------- | -------------------------------- | ------------------------------- |
| Library conflicts | ❌ Libraries overwrite each other | ✅ Each project has separate set |
| Project sharing   | ❌ Hard to track versions         | ✅ Easy to freeze and share      |
| Clean uninstall   | ❌ Messy                          | ✅ Just delete folder            |
| Deployment        | ❌ Unstable                       | ✅ Predictable environment       |
"""
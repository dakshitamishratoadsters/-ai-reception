from pathlib import Path

PYTHON_FOLDERS = [
    "app",
    "app/agents",
    "app/api",
    "app/conversation",
    "app/core",

    "app/db",
    "app/db/models",
    "app/db/repositories",

    "app/schemas",

    "app/services",
    "app/services/ai",
    "app/services/booking",
    "app/services/complaint",
    "app/services/room_service",
    "app/services/telephony",

    "app/prompts",
    "app/utils",
    "app/workflows",
]

for folder in PYTHON_FOLDERS:
    path = Path(folder)
    path.mkdir(parents=True, exist_ok=True)

    init_file = path / "__init__.py"

    if not init_file.exists():
        init_file.touch()
        print(f"✅ Created: {init_file}")

print("\nAll package files created successfully.")
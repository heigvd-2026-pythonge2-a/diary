"""
Crée une tâche sur l'API Todo (http://localhost:8000)
Usage :  python create_task.py "Réviser FastAPI" 3
"""
import sys
import httpx  # installé avec fastapi[standard]

API_URL = "http://localhost:8000"

title = sys.argv[1] if len(sys.argv) > 1 else "Tâche de test"
priority = int(sys.argv[2]) if len(sys.argv) > 2 else 1

response = httpx.post(f"{API_URL}/tasks", json={"title": title, "priority": priority})

if response.status_code == 201:
    task = response.json()
    print(f"Tâche n°{task['id']} créée : {task['title']} (priorité {task['priority']})")
else:
    print(f"Erreur {response.status_code} : {response.json()['detail']}")

print("\nListe des tâches :")
for t in httpx.get(f"{API_URL}/tasks").json():
    status = "x" if t["done"] else " "
    print(f"  [{status}] {t['id']}. {t['title']} (priorité {t['priority']})")

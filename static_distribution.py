# Static Uneven Distribution

tasks = list(range(1, 11))  # total 10 task
workers = 3                 # jumlah worker

# membuat list kosong untuk tiap worker
distribution = [[] for _ in range(workers)]

# proses distribusi task
for i, task in enumerate(tasks):
    distribution[i % workers].append(task)

# menampilkan hasil distribusi
for i, worker_tasks in enumerate(distribution):
    print(f"Worker {i+1}: {worker_tasks}")
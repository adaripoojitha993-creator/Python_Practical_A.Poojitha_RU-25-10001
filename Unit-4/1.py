# Multi-File Log Analyzer & Report Generator


from collections import Counter
from datetime import datetime

# STEP 1: Generate sample server log file
sample_logs = [
    "2026-12-17 09:00:01 INFO Server started successfully",
    "2026-12-17 09:01:12 INFO User login successful",
    "2026-12-17 09:02:15 WARNING High memory usage detected",
    "2026-12-17 09:03:20 ERROR Database connection failed",
    "2026-12-17 09:04:10 INFO Request processed successfully",
    "2026-12-17 09:05:30 INFO User logout successful",
    "2026-12-17 09:06:45 WARNING Disk space is low",
    "2026-12-17 09:07:50 ERROR File not found",
    "2026-12-17 09:08:25 INFO Server running normally",
    "2026-12-17 09:09:40 INFO Request processed successfully",
    "2026-12-17 09:10:15 WARNING CPU usage is high",
    "2026-12-17 09:11:30 ERROR Network connection failed",
    "2026-12-17 09:12:45 INFO User login successful",
    "2026-12-17 09:13:20 INFO Backup completed successfully",
    "2026-12-17 09:14:35 WARNING Memory usage is high",
    "2026-12-17 09:15:50 ERROR Database connection failed",
    "2026-12-17 09:16:10 INFO Server started successfully",
    "2026-12-17 09:17:25 INFO Request processed successfully",
    "2026-12-17 09:18:40 WARNING Disk space is low",
    "2026-12-17 09:19:55 ERROR Authentication failed"
]

# Write mode: creates or overwrites server.log
with open("server.log", "w") as file:
    for log in sample_logs:
        file.write(log + "\n")

# STEP 2: Read and analyze the log file
with open("server.log", "r") as file:
    content = file.read()

lines = content.splitlines()

total_lines = len(lines)
total_words = len(content.split())
total_characters = len(content)

# STEP 3: Count severity levels
severity_count = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}

for line in lines:
    for severity in severity_count:
        if severity in line:
            severity_count[severity] += 1

# STEP 4: Find top 5 frequent words
words = content.lower().split()

# Remove punctuation from words
clean_words = []

for word in words:
    word = word.strip(".,:!?")
    if word:
        clean_words.append(word)

word_frequency = Counter(clean_words)
top_words = word_frequency.most_common(5)

# STEP 5: Write formatted report
with open("report.txt", "w") as file:
    file.write("========== SERVER LOG ANALYSIS REPORT ==========\n")
    file.write(f"Total Lines      : {total_lines}\n")
    file.write(f"Total Words      : {total_words}\n")
    file.write(f"Total Characters : {total_characters}\n")

    file.write("\nSeverity Count:\n")
    for severity, count in severity_count.items():
        file.write(f"{severity}: {count}\n")

    file.write("\nTop 5 Frequent Words:\n")
    for word, count in top_words:
        file.write(f"{word}: {count}\n")

    file.write("\n===============================================\n")

# STEP 6: Append execution timestamp to audit.txt
with open("audit.txt", "a") as file:
    file.write(
        f"Report generated at: {datetime.now()}\n"
    )

print("Log analysis completed successfully!")
print("Check server.log, report.txt and audit.txt")

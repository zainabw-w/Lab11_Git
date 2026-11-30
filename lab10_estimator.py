# Digital File Storage & Transfer Estimator (ideal transfer time ignores network overhead)

student_name = input("Enter your name: ")
file_count = int(input("Enter number of files: "))
average_size_mb = float(input("Enter average file size in MB: "))
upload_speed_mbps = float(input("Enter upload speed in Mbps: "))

total_mb = file_count * average_size_mb
total_gb = total_mb / 1024

# Convert MB to megabits (8 bits per byte) so units match upload speed in Mbps
total_megabits = total_mb * 8
transfer_seconds = total_megabits / upload_speed_mbps
transfer_minutes = transfer_seconds / 60
transfer_hours = transfer_minutes /60

print("Student:", student_name)
print("Total storage (MB):", total_mb)
print("Approx. total storage (GB):", total_gb)
print("Ideal transfer time (seconds):", transfer_seconds)
print("Ideal transfer time (minutes):", transfer_minutes)
print("Ideal transfer time (hours);", transfer_hours)

# Optional challenge: total storage across multiple backup copies (no if/loops)
number_of_backup_copies = int(input("Enter number of backup copies: "))

backup_total_mb = total_mb * number_of_backup_copies
backup_total_gb = backup_total_mb / 1024
backup_total_megabits = backup_total_mb * 8
backup_transfer_seconds = backup_total_megabits / upload_speed_mbps
backup_transfer_minutes = backup_transfer_seconds / 60
backup_transfer_hours = transfer_minutes /60

print("Total backup storage (MB):", backup_total_mb)
print("Approx. total backup storage (GB):", backup_total_gb)
print("Ideal backup transfer time (seconds):", backup_transfer_seconds)
print("Ideal backup transfer time (minutes):", backup_transfer_minutes)
print("Ideal backup transfer time (hours);", backup_transfer_hours)
storage_gb_decimal = total_mb / 1000

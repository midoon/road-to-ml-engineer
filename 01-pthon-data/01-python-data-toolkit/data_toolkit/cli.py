from pathlib import Path
from .readers import validate_file, get_file_extension, read_csv  # ini import relatif dan hanya bisa digunakan dengan menjalankan file sebagai module
#  from data_toolkit.readers import validate_file, get_file_extension, read_csv || ini ini import biasa

file_path = "sample_data/student.csv"
validated_path = validate_file(file_path)
file_extension = get_file_extension(validated_path)
df = read_csv(validated_path)

print("Extension:", file_extension)
print("Data:")
print(df)
print("\nTipe data:", type(df))
print("\n3 baris pertama:")
print(df.head(3))
from pathlib import Path
# from .readers import read_json, validate_file, get_file_extension, read_csv  # ini import relatif dan hanya bisa digunakan dengan menjalankan file sebagai module
from data_toolkit.readers import validate_file, get_file_extension, read_csv, read_json  #|| ini ini import biasa
from data_toolkit.inspection import inspection_dataframe
from data_toolkit.sampling import sample_dataframe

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

print("================================")

file_path_json = "sample_data/student.json"
validated_path_json = validate_file(file_path_json) 
file_extension_json = get_file_extension(validated_path_json)
df_json = read_json(validated_path_json)

print("Extension:", file_extension_json)
print("Data:")
print(df_json)
print("\nTipe data:", type(df_json))
print("\n3 baris pertama:")
print(df_json.head(3))

print("================================")
print("Inspection DataFrame:")
inspection_result = inspection_dataframe(df)
print(inspection_result)

print("================================")

sampled_df = sample_dataframe(df, rows=3, seed=10)
print("Sampled Data:")
print(sampled_df)
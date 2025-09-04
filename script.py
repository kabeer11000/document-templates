# Requires mammoth installed
!pip install mammoth

# Import the required libraries
from google.colab import drive
import mammoth
import os

# 1. Mount Google Drive
print("Mounting Google Drive...")
drive.mount('/content/drive')
print("Google Drive mounted successfully.")

# 2. Define the paths
# IMPORTANT: Replace 'path/to/your/Legal Drafts Lexa' with the actual path to your folder.
# Based on your image, it would likely be:
# '/content/drive/MyDrive/Shared with me/Legal Drafts Lexa'
# Please double-check the path in your Google Drive.
root_docx_folder_path = '/content/drive/MyDrive/Shared with me/Legal Drafts Lexa'
root_output_folder_path = '/content/drive/MyDrive/Legal Drafts Lexa HTML Conversions'

# 3. Create the root output folder if it doesn't exist
if not os.path.exists(root_output_folder_path):
        os.makedirs(root_output_folder_path)
            print(f"\nCreated root output folder: {root_output_folder_path}")
        else:
                print(f"\nRoot output folder already exists: {root_output_folder_path}")

                print(f"\nStarting conversion process for all folders inside: {root_docx_folder_path}\n")
                total_files_processed = 0

                # 4. Walk through all folders and subfolders in the root directory
                for dirpath, dirnames, filenames in os.walk(root_docx_folder_path):
                        # Calculate the relative path from the root folder
                            relative_path = os.path.relpath(dirpath, root_docx_folder_path)

                                # Create the corresponding output subfolder
                                    output_subfolder_path = os.path.join(root_output_folder_path, relative_path)
                                        if not os.path.exists(output_subfolder_path):
                                                    os.makedirs(output_subfolder_path)

                                                        # Process files in the current directory
                                                            for filename in filenames:
                                                                        if filename.endswith(".docx"):
                                                                                        docx_full_path = os.path.join(dirpath, filename)
                                                                                                    html_filename = filename.replace('.docx', '.html')
                                                                                                                html_full_path = os.path.join(output_subfolder_path, html_filename)

                                                                                                                            print(f"Converting '{os.path.join(relative_path, filename)}'...")

                                                                                                                                        try:
                                                                                                                                                            with open(docx_full_path, "rb") as docx_file:
                                                                                                                                                                                    result = mammoth.convert_to_html(docx_file)
                                                                                                                                                                                                        html_content = result.value

                                                                                                                                                                                                                        with open(html_full_path, "w", encoding="utf-8") as html_file:
                                                                                                                                                                                                                                                html_file.write(html_content)

                                                                                                                                                                                                                                                                print(f"  --> Converted successfully and saved to '{os.path.relpath(html_full_path, root_output_folder_path)}'")

                                                                                                                                                                                                                                                                                if result.messages:
                                                                                                                                                                                                                                                                                                        print("  Warnings:")
                                                                                                                                                                                                                                                                                                                            for msg in result.messages:
                                                                                                                                                                                                                                                                                                                                                        print(f"    - {msg}")

                                                                                                                                                                                                                                                                                                                                                                        total_files_processed += 1

                                                                                                                                                                                                                                                                                                                                                                                    except Exception as e:
                                                                                                                                                                                                                                                                                                                                                                                                        print(f"  --> An error occurred during conversion: {e}")
                                                                                                                                                                                                                                                                                                                                                                                                                    print("-" * 50)

                                                                                                                                                                                                                                                                                                                                                                                                                    print(f"\nCompleted conversion of {total_files_processed} .docx files across all folders.")

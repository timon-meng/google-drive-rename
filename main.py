import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import os
from pathlib import Path


class FolderRenameApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Folder File Rename Tool")
        self.root.geometry("900x700")
        
        # Store selected folders
        self.folder1_path = None
        self.folder2_path = None
        
        # Store file dictionaries
        self.folder1_files = {}  # relative_path -> filename
        self.folder2_files = {}  # relative_path -> filename
        
        # Character mapping: characters in folder2 that should be replaced with characters from folder1
        # Default: "_" in folder2 should become "|" (as in folder1)
        # Format: {char_in_folder2: char_in_folder1}
        self.char_mapping = {"_": "|"}  # Can be extended for other mappings
        
        # Store rename mappings
        self.rename_mappings = []  # List of (folder2_rel_path, folder1_filename) tuples
        
        self.setup_ui()
    
    def setup_ui(self):
        # Main frame
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="Folder File Rename Tool", 
                               font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Folder 1 selection
        ttk.Label(main_frame, text="Folder 1 (Source):", font=("Arial", 10)).grid(
            row=1, column=0, sticky=tk.W, pady=10)
        
        self.folder1_label = ttk.Label(main_frame, text="No folder selected", 
                                       foreground="gray", wraplength=400)
        self.folder1_label.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=10)
        
        ttk.Button(main_frame, text="Select Folder 1", 
                  command=self.select_folder1).grid(row=1, column=2, padx=5)
        
        # Folder 2 selection
        ttk.Label(main_frame, text="Folder 2 (Target):", font=("Arial", 10)).grid(
            row=2, column=0, sticky=tk.W, pady=10)
        
        self.folder2_label = ttk.Label(main_frame, text="No folder selected", 
                                       foreground="gray", wraplength=400)
        self.folder2_label.grid(row=2, column=1, sticky=(tk.W, tk.E), padx=10)
        
        ttk.Button(main_frame, text="Select Folder 2", 
                  command=self.select_folder2).grid(row=2, column=2, padx=5)
        
        # Character mapping section
        mapping_frame = ttk.LabelFrame(main_frame, text="Character Mapping", padding="10")
        mapping_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=10)
        mapping_frame.columnconfigure(1, weight=1)
        
        ttk.Label(mapping_frame, text="Replace in Folder 2:", font=("Arial", 9)).grid(
            row=0, column=0, sticky=tk.W, padx=5)
        self.mapping_from_var = tk.StringVar(value="_")
        mapping_from_entry = ttk.Entry(mapping_frame, textvariable=self.mapping_from_var, width=10)
        mapping_from_entry.grid(row=0, column=1, sticky=tk.W, padx=5)
        
        ttk.Label(mapping_frame, text="→ With (from Folder 1):", font=("Arial", 9)).grid(
            row=0, column=2, sticky=tk.W, padx=5)
        self.mapping_to_var = tk.StringVar(value="|")
        mapping_to_entry = ttk.Entry(mapping_frame, textvariable=self.mapping_to_var, width=10)
        mapping_to_entry.grid(row=0, column=3, sticky=tk.W, padx=5)
        
        ttk.Label(mapping_frame, 
                 text="Example: '_' in Folder 2 will be replaced with '|' to match Folder 1",
                 font=("Arial", 8), foreground="gray").grid(
            row=1, column=0, columnspan=4, sticky=tk.W, pady=(5, 0))
        
        # Scan button
        self.scan_button = ttk.Button(main_frame, text="Scan Folders", 
                                      command=self.scan_folders, state="disabled")
        self.scan_button.grid(row=4, column=0, columnspan=3, pady=20)
        
        # Progress bar
        self.progress = ttk.Progressbar(main_frame, mode='indeterminate')
        self.progress.grid(row=5, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=10)
        
        # Results text area
        ttk.Label(main_frame, text="Comparison Results:", font=("Arial", 10)).grid(
            row=6, column=0, sticky=tk.W, pady=(10, 5))
        
        # Create frame for text area and scrollbar
        text_frame = ttk.Frame(main_frame)
        text_frame.grid(row=7, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        text_frame.columnconfigure(0, weight=1)
        text_frame.rowconfigure(0, weight=1)
        main_frame.rowconfigure(7, weight=1)
        
        self.results_text = tk.Text(text_frame, height=15, wrap=tk.WORD)
        scrollbar = ttk.Scrollbar(text_frame, orient="vertical", command=self.results_text.yview)
        self.results_text.configure(yscrollcommand=scrollbar.set)
        
        self.results_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Rename button
        self.rename_button = ttk.Button(main_frame, text="Rename Files in Folder 2", 
                                       command=self.rename_files, state="disabled")
        self.rename_button.grid(row=8, column=0, columnspan=3, pady=20)
    
    def select_folder1(self):
        folder = filedialog.askdirectory(title="Select Folder 1 (Source)")
        if folder:
            self.folder1_path = folder
            self.folder1_label.config(text=folder, foreground="black")
            self.update_scan_button_state()
    
    def select_folder2(self):
        folder = filedialog.askdirectory(title="Select Folder 2 (Target)")
        if folder:
            self.folder2_path = folder
            self.folder2_label.config(text=folder, foreground="black")
            self.update_scan_button_state()
    
    def update_scan_button_state(self):
        if self.folder1_path and self.folder2_path:
            self.scan_button.config(state="normal")
        else:
            self.scan_button.config(state="disabled")
    
    def scan_folders(self):
        if not self.folder1_path or not self.folder2_path:
            messagebox.showerror("Error", "Please select both folders first.")
            return
        
        # Update character mapping from UI
        mapping_from = self.mapping_from_var.get().strip()
        mapping_to = self.mapping_to_var.get().strip()
        
        if not mapping_from or not mapping_to:
            messagebox.showerror("Error", "Please specify character mapping (e.g., '_' → '|').")
            return
        
        if len(mapping_from) != 1 or len(mapping_to) != 1:
            messagebox.showerror("Error", "Character mapping must be single characters.")
            return
        
        self.char_mapping = {mapping_from: mapping_to}
        
        # Clear previous results
        self.folder1_files = {}
        self.folder2_files = {}
        self.rename_mappings = []
        self.results_text.delete(1.0, tk.END)
        
        # Start progress bar
        self.progress.start()
        self.scan_button.config(state="disabled")
        self.rename_button.config(state="disabled")
        self.root.update()
        
        try:
            # Scan both folders
            self.results_text.insert(tk.END, "Scanning Folder 1...\n")
            self.root.update()
            self.folder1_files = self.scan_folder_recursive(self.folder1_path)
            
            self.results_text.insert(tk.END, f"Found {len(self.folder1_files)} files in Folder 1\n")
            self.results_text.insert(tk.END, "Scanning Folder 2...\n")
            self.root.update()
            self.folder2_files = self.scan_folder_recursive(self.folder2_path)
            
            self.results_text.insert(tk.END, f"Found {len(self.folder2_files)} files in Folder 2\n\n")
            self.root.update()
            
            # Compare files
            self.compare_and_display_results()
            
            # Enable rename button if there are files to rename
            if self.rename_mappings:
                self.rename_button.config(state="normal")
        
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred while scanning:\n{str(e)}")
        finally:
            self.progress.stop()
            self.scan_button.config(state="normal")
    
    def scan_folder_recursive(self, folder_path):
        """
        Recursively scan folder and return dictionary of relative_path -> (filename, dir_path)
        relative_path: full relative path including filename (e.g., "subfolder/file.txt")
        dir_path: relative directory path (e.g., "subfolder")
        """
        files_dict = {}
        folder_path_obj = Path(folder_path)
        
        for root, dirs, filenames in os.walk(folder_path):
            root_path = Path(root)
            for filename in filenames:
                file_path = root_path / filename
                # Get relative path from the base folder
                relative_path = file_path.relative_to(folder_path_obj)
                # Get directory path (parent of the file)
                dir_path = relative_path.parent
                files_dict[str(relative_path)] = {
                    'filename': filename,
                    'dir_path': str(dir_path) if dir_path != Path('.') else ''
                }
        
        return files_dict
    
    def normalize_filename(self, filename, reverse=False):
        """
        Normalize filename by applying character mapping.
        If reverse=False: Apply mapping from folder2 to folder1 (e.g., "_" -> "|")
        If reverse=True: Apply reverse mapping (e.g., "|" -> "_")
        """
        result = filename
        if reverse:
            # Reverse mapping: folder1 char -> folder2 char
            for folder2_char, folder1_char in self.char_mapping.items():
                result = result.replace(folder1_char, folder2_char)
        else:
            # Forward mapping: folder2 char -> folder1 char
            for folder2_char, folder1_char in self.char_mapping.items():
                result = result.replace(folder2_char, folder1_char)
        return result
    
    def compare_and_display_results(self):
        """Compare files and display differences using smart matching"""
        self.results_text.insert(tk.END, "=" * 60 + "\n")
        self.results_text.insert(tk.END, "COMPARISON RESULTS\n")
        self.results_text.insert(tk.END, "=" * 60 + "\n\n")
        
        # Fast matching algorithm:
        # Match files by directory path, then by normalized filename
        matched_folder1_paths = set()
        matched_folder2_paths = set()
        self.rename_mappings = []
        
        # Build folder2 lookup: dir_path -> {filename: full_rel_path}
        folder2_by_dir = {}
        for rel_path, file_info in self.folder2_files.items():
            dir_path = file_info['dir_path']
            filename = file_info['filename']
            if dir_path not in folder2_by_dir:
                folder2_by_dir[dir_path] = {}
            folder2_by_dir[dir_path][filename] = rel_path
        
        # For each file in folder1, try to find matching file in folder2
        for folder1_rel_path, folder1_info in self.folder1_files.items():
            folder1_filename = folder1_info['filename']
            folder1_dir_path = folder1_info['dir_path']
            
            # Normalize folder1 filename: replace folder1 chars with folder2 chars
            # e.g., "Japan|ori.mp4" -> "Japan_ori.mp4"
            normalized_name = self.normalize_filename(folder1_filename, reverse=True)
            
            # Check if folder2 has files in the same directory
            if folder1_dir_path in folder2_by_dir:
                # Check if folder2 has a file with the normalized name
                if normalized_name in folder2_by_dir[folder1_dir_path]:
                    folder2_rel_path = folder2_by_dir[folder1_dir_path][normalized_name]
                    folder2_filename = self.folder2_files[folder2_rel_path]['filename']
                    
                    # They match! Add to rename list
                    if folder1_filename != folder2_filename:
                        self.rename_mappings.append((folder2_rel_path, folder1_filename))
                        matched_folder1_paths.add(folder1_rel_path)
                        matched_folder2_paths.add(folder2_rel_path)
        
        # Files only in folder 1 (not matched)
        folder1_paths = set(self.folder1_files.keys())
        folder2_paths = set(self.folder2_files.keys())
        only_in_folder1 = folder1_paths - matched_folder1_paths
        
        # Files only in folder 2 (not matched)
        only_in_folder2 = folder2_paths - matched_folder2_paths
        
        # Display results
        self.results_text.insert(tk.END, f"Character Mapping: '{list(self.char_mapping.keys())[0]}' → '{list(self.char_mapping.values())[0]}'\n\n")
        
        self.results_text.insert(tk.END, f"Files only in Folder 1: {len(only_in_folder1)}\n")
        if only_in_folder1:
            sample = list(only_in_folder1)[:10]
            self.results_text.insert(tk.END, "  " + "\n  ".join(sample))
            if len(only_in_folder1) > 10:
                self.results_text.insert(tk.END, f"\n  ... and {len(only_in_folder1) - 10} more\n")
        
        self.results_text.insert(tk.END, f"\nFiles only in Folder 2 (unmatched): {len(only_in_folder2)}\n")
        if only_in_folder2:
            sample = list(only_in_folder2)[:10]
            self.results_text.insert(tk.END, "  " + "\n  ".join(sample))
            if len(only_in_folder2) > 10:
                self.results_text.insert(tk.END, f"\n  ... and {len(only_in_folder2) - 10} more\n")
        
        self.results_text.insert(tk.END, f"\nFiles matched and ready to rename: {len(self.rename_mappings)}\n\n")
        
        if self.rename_mappings:
            self.results_text.insert(tk.END, "Files to be renamed (showing first 20):\n")
            for rel_path, new_name in self.rename_mappings[:20]:
                old_name = self.folder2_files[rel_path]['filename']
                self.results_text.insert(tk.END, f"  {rel_path}\n")
                self.results_text.insert(tk.END, f"    '{old_name}' → '{new_name}'\n")
            if len(self.rename_mappings) > 20:
                self.results_text.insert(tk.END, f"  ... and {len(self.rename_mappings) - 20} more\n")
        
        self.results_text.see(tk.END)
    
    def rename_files(self):
        """Rename files in folder 2 to match folder 1"""
        if not self.rename_mappings:
            messagebox.showinfo("Info", "No files need to be renamed.")
            return
        
        # Confirm with user
        response = messagebox.askyesno(
            "Confirm Rename",
            f"This will rename {len(self.rename_mappings)} files in Folder 2 to match Folder 1.\n\n"
            "Are you sure you want to proceed?",
            icon='warning'
        )
        
        if not response:
            return
        
        # Start progress bar
        self.progress.start()
        self.rename_button.config(state="disabled")
        self.root.update()
        
        renamed_count = 0
        errors = []
        
        try:
            folder2_path_obj = Path(self.folder2_path)
            total = len(self.rename_mappings)
            
            for idx, (rel_path, new_name) in enumerate(self.rename_mappings, 1):
                try:
                    old_file_path = folder2_path_obj / rel_path
                    
                    # Verify file still exists
                    if not old_file_path.exists():
                        errors.append(f"{rel_path}: File not found")
                        continue
                    
                    # Get the directory of the file
                    file_dir = old_file_path.parent
                    new_file_path = file_dir / new_name
                    
                    # Check if target file already exists
                    if new_file_path.exists() and new_file_path != old_file_path:
                        errors.append(f"{rel_path}: Target file '{new_name}' already exists")
                        continue
                    
                    # Rename the file
                    old_file_path.rename(new_file_path)
                    renamed_count += 1
                    
                    # Update the dictionary
                    self.folder2_files[rel_path]['filename'] = new_name
                    
                    # Update progress every 100 files
                    if idx % 100 == 0:
                        self.results_text.insert(tk.END, f"Progress: {idx}/{total} files processed...\n")
                        self.results_text.see(tk.END)
                        self.root.update()
                    
                except Exception as e:
                    errors.append(f"{rel_path}: {str(e)}")
            
            # Display results
            self.results_text.insert(tk.END, "\n" + "=" * 60 + "\n")
            self.results_text.insert(tk.END, "RENAME RESULTS\n")
            self.results_text.insert(tk.END, "=" * 60 + "\n")
            self.results_text.insert(tk.END, f"Total files processed: {len(self.rename_mappings)}\n")
            self.results_text.insert(tk.END, f"Successfully renamed: {renamed_count} files\n")
            
            if errors:
                self.results_text.insert(tk.END, f"Errors: {len(errors)}\n")
                for error in errors[:20]:
                    self.results_text.insert(tk.END, f"  {error}\n")
                if len(errors) > 20:
                    self.results_text.insert(tk.END, f"  ... and {len(errors) - 20} more errors\n")
            
            self.results_text.see(tk.END)
            
            messagebox.showinfo("Complete", 
                             f"Renaming complete!\n\n"
                             f"Total: {len(self.rename_mappings)} files\n"
                             f"Successfully renamed: {renamed_count} files\n"
                             f"Errors: {len(errors)}")
        
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred during renaming:\n{str(e)}")
        finally:
            self.progress.stop()
            self.rename_button.config(state="normal")


def main():
    root = tk.Tk()
    app = FolderRenameApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()


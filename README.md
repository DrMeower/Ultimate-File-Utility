# Ultimate-File-Utility
An experimental file management tool, with four built in tools for file management, archiving and backup.

This is a passion project and experimentation, optimization is not a priority at this stage.

**Key Functions:**
1. Basic Backup:
  Select a target and destination folder. The backup is given the timestamp of the exact execution. It does NOT zip the backed up directory.

2. Download Folder Sorter:
   This utility can be used for any folder, it just assumes the Downloads folder on Windows by default. The tool sorts automatically by 5 groups criteria. It sorts PDF files, .txt files, .zip archives, and .jpg and. png picture formats. Each file type goes to their respective folder with the file type as the folder name.
   - High possibility of folder creation to malfunction during sorting. Issue will be resolved in later releases.

3. Custom Pattern Sorting:
   This utility can sort files by user provided input, and/or patterns, with or without wildcards. It starts from a target folder, and moves the selected items to a destination folder.
   - Needs rework due to very low flexibility.
  
4. Duplicate File Scanner:
   This tool scans for duplicate files by name in two different folders at a time. By itself, it just reports back to the user any and all duplicate files found.
   - Will rework this tool to not search just based on name, but on actual file properties.
  

**Planned**
- Gradually rewrite non clearly written code.
- Release a Linux Port.  


⚠️ This is a very early build and passion project. Things are bound to not work and/or break. Every issue will be addressed with later releases.

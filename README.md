# ComfyUI - Save Image into New Folder

A custom node for [ComfyUI](https://github.com/comfyanonymous/ComfyUI) that creates a unique, timestamped folder for every single run and saves your images inside it.

## Features

- **Automatic Folder Creation**: Creates a new folder every time you click "Queue Prompt".
- **Timestamped Uniqueness**: Folders are named using a precise timestamp (`prefix_YYYYMMDD_HHMMSS_ffffff`) to ensure no runs are ever overwritten.
- **Image Saving**: Saves images as PNGs with adjustable compression.
- **Metadata Support**: Optionally saves your ComfyUI workflow/prompt inside the PNG files.
- **Caption Support**: If a caption string is provided, it saves a matching `.txt` file for each image.
- **Path Output**: Outputs the full path of the created folder as a string for use in other nodes.
- **Forced Execution**: Uses `IS_CHANGED` logic to ensure a new folder is created even if your inputs haven't changed.

## Installation

1. Navigate to your ComfyUI `custom_nodes` directory.
2. Clone this repository:
   ```bash
   git clone https://github.com/AbulH88/Comfi_-cg-folder-creator.git
   ```
3. Restart ComfyUI.

## Usage

1. Search for **"Save Image into New Folder"** in the node menu (Category: `CustomNodes/FileOps`).
2. **Inputs**:
   - `images`: Connect the images you want to save.
   - `folder_location`: The base directory (defaults to ComfyUI output).
   - `folder_prefix`: The start of your new folder's name (e.g., "Project_A").
   - `filename_prefix`: The prefix for the PNG files inside the folder.
   - `compression`: PNG compression level (0-9).
   - `save_metadata`: Enable or disable saving the workflow inside the images.
   - `caption` (Optional): Connect a string to save as a `.txt` file sidecar.
3. **Output**:
   - `folder_path`: A string containing the full path to the newly created folder.

## Author

- [AbulH88](https://github.com/AbulH88)

import os
import datetime
import folder_paths
import numpy as np
from PIL import Image
from PIL.PngImagePlugin import PngInfo
import json
import torch

class SaveImageEveryRun:
    def __init__(self):
        self.output_dir = folder_paths.get_output_directory()
        self.type = "output"

    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "images": ("IMAGE",),
                "folder_location": ("STRING", {"default": folder_paths.get_output_directory()}),
                "folder_prefix": ("STRING", {"default": "output"}),
                "filename_prefix": ("STRING", {"default": "ComfyUI"}),
                "compression": ("INT", {"default": 4, "min": 0, "max": 9, "step": 1}),
                "save_metadata": (["enabled", "disabled"], {"default": "enabled"}),
            },
            "optional": {
                "caption": ("STRING", {"forceInput": True}),
            },
            "hidden": {"prompt": "PROMPT", "extra_pnginfo": "EXTRA_PNGINFO"},
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("folder_path",)
    FUNCTION = "save_images"
    OUTPUT_NODE = True
    CATEGORY = "CustomNodes/FileOps"

    def save_images(self, images, folder_location, folder_prefix, filename_prefix="ComfyUI", 
                    compression=4, save_metadata="enabled", prompt=None, extra_pnginfo=None, caption=None):
        
        if not folder_location:
            folder_location = self.output_dir

        # Generate unique folder name with timestamp
        now = datetime.datetime.now()
        timestamp = now.strftime("%Y%m%d_%H%M%S_%f")
        folder_name = f"{folder_prefix}_{timestamp}"
        full_output_folder = os.path.normpath(os.path.join(folder_location, folder_name))

        # Create the folder
        if not os.path.exists(full_output_folder):
            os.makedirs(full_output_folder, exist_ok=True)

        results = list()
        for batch_number, image in enumerate(images):
            # Convert tensor to PIL image
            i = 255. * image.cpu().numpy()
            img = Image.fromarray(np.clip(i, 0, 255).astype(np.uint8))
            
            # Handle Metadata
            metadata = None
            if save_metadata == "enabled":
                metadata = PngInfo()
                if prompt is not None:
                    metadata.add_text("prompt", json.dumps(prompt))
                if extra_pnginfo is not None:
                    for x in extra_pnginfo:
                        metadata.add_text(x, json.dumps(extra_pnginfo[x]))

            # Construct filenames
            file_base = f"{filename_prefix}_{batch_number:05}"
            file_name = f"{file_base}.png"
            file_path = os.path.join(full_output_folder, file_name)
            
            # Save Image
            img.save(file_path, pnginfo=metadata, compress_level=compression)
            
            # Save Caption if provided
            if caption is not None and caption.strip() != "":
                caption_path = os.path.join(full_output_folder, f"{file_base}.txt")
                with open(caption_path, "w", encoding="utf-8") as f:
                    f.write(caption)
            
            # Prepare UI results
            # Note: For UI preview to work outside the standard output folder, 
            # we may need to handle relative paths if it's within Comfy's output dir
            results.append({
                "filename": file_name,
                "subfolder": folder_name,
                "type": self.type
            })

        print(f"Saved {len(images)} images to: {full_output_folder}")
        
        # We return the path as a string so it can be used by other nodes
        return {"ui": {"images": results}, "result": (full_output_folder,)}

    @classmethod
    def IS_CHANGED(s, **kwargs):
        # This ensures the node runs every time "Queue Prompt" is clicked
        return float("nan")

NODE_CLASS_MAPPINGS = {
    "SaveImageEveryRun": SaveImageEveryRun
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "SaveImageEveryRun": "Save Image into New Folder"
}

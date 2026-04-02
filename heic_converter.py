import os
import argparse
from PIL import Image, ImageOps
from pillow_heif import register_heif_opener
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import time

# Register HEIF opener for Pillow
register_heif_opener()

SUPPORTED_OUTPUT_FORMATS = ['jpeg', 'jpg', 'png']

def wait_for_file(path, timeout=5):
    """
    Wait for a file to be fully written before processing.
    Useful for watchdog to avoid race conditions.
    """
    start = time.time()
    while time.time() - start < timeout:
        try:
            with open(path, 'rb') as f:
                f.read(1)
            return True
        except (IOError, OSError):
            time.sleep(0.5)
    return False

def convert_heic_to_image(heic_path, output_folder, target_format):
    """
    Converts a single HEIC image to the specified target format (JPG, JPEG, or PNG).
    Preserves color profile, handles EXIF orientation, and maintains quality.
    """
    try:
        # Open the HEIC image
        img = Image.open(heic_path)
        
        # Fix EXIF orientation (important for iPhone images)
        img = ImageOps.exif_transpose(img)
        
        # Preserve ICC color profile
        icc_profile = img.info.get('icc_profile')
        
        # Construct the output filename
        base_name = os.path.basename(heic_path)
        name_without_ext = os.path.splitext(base_name)[0]
        output_filename = f"{name_without_ext}.{target_format.lower()}"
        output_path = os.path.join(output_folder, output_filename)

        # Check if the file already exists to avoid re-conversion
        if os.path.exists(output_path):
            print(f"Skipping '{heic_path}' as '{output_filename}' already exists in output folder.")
            return None

        # Convert and save with proper format mapping and quality settings
        pil_format = 'JPEG' if target_format.lower() in ['jpg', 'jpeg'] else target_format.upper()
        
        if pil_format == "JPEG":
            # JPEG: High quality (95), no chroma subsampling, preserve ICC profile
            img.save(output_path, format=pil_format, quality=95, subsampling=0, icc_profile=icc_profile)
        else:
            # PNG: Lossless, preserve ICC profile
            img.save(output_path, format=pil_format, icc_profile=icc_profile)
        
        print(f"✓ Converted '{heic_path}' → '{output_filename}'")
        return output_path
    except Exception as e:
        print(f"✗ Error converting '{heic_path}': {e}")
        return None

def process_folder(input_folder, output_folder, target_format):
    """
    Scans the input folder for HEIC files and converts them.
    """
    if not os.path.exists(input_folder):
        print(f"✗ Error: Input folder '{input_folder}' does not exist.")
        return

    os.makedirs(output_folder, exist_ok=True) # Ensure output folder exists

    print(f"📂 Scanning '{input_folder}' for HEIC files...")
    converted_files_count = 0
    for root, _, files in os.walk(input_folder):
        for file in files:
            if file.lower().endswith('.heic'):
                heic_path = os.path.join(root, file)
                if convert_heic_to_image(heic_path, output_folder, target_format):
                    converted_files_count += 1
    print(f"✅ Processed {converted_files_count} HEIC files successfully.")

class HeicEventHandler(FileSystemEventHandler):
    """
    Event handler for watchdog to convert new HEIC files.
    """
    def __init__(self, input_folder, output_folder, target_format):
        self.input_folder = input_folder
        self.output_folder = output_folder
        self.target_format = target_format
        print(f"🔍 Watching '{input_folder}' for new HEIC files...")

    def on_created(self, event):
        if not event.is_directory and event.src_path.lower().endswith('.heic'):
            print(f"📸 Detected new HEIC file: {event.src_path}")
            # Wait for file to be fully written before processing (avoid race condition)
            if wait_for_file(event.src_path):
                convert_heic_to_image(event.src_path, self.output_folder, self.target_format)
            else:
                print(f"✗ Timeout: Could not access '{event.src_path}' in time.")

def main():
    parser = argparse.ArgumentParser(
        description="🖼️  Professional HEIC to Image Converter - Preserve Quality & Color",
        formatter_class=argparse.RawTextHelpFormatter
    )
    parser.add_argument(
        'input_folder',
        type=str,
        help="Path to the folder containing HEIC images."
    )
    parser.add_argument(
        'output_folder',
        type=str,
        help="Path to the folder where converted images will be saved."
    )
    parser.add_argument(
        '-f', '--format',
        type=str,
        default='jpg',
        choices=SUPPORTED_OUTPUT_FORMATS,
        help=f"Output format (default: jpg). Choices: {', '.join(SUPPORTED_OUTPUT_FORMATS)}"
    )
    parser.add_argument(
        '-w', '--watch',
        action='store_true',
        help="Watch the input folder for new HEIC files and convert them automatically."
    )

    args = parser.parse_args()

    if args.watch:
        print(f"🚀 Starting HEIC Converter in WATCH mode (format: {args.format.upper()})")
        observer = Observer()
        event_handler = HeicEventHandler(args.input_folder, args.output_folder, args.format)
        observer.schedule(event_handler, args.input_folder, recursive=True)
        observer.start()
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\n⛔ Stopping watcher...")
            observer.stop()
        observer.join()
    else:
        print(f"🚀 Starting HEIC Converter (format: {args.format.upper()})")
        process_folder(args.input_folder, args.output_folder, args.format)

if __name__ == "__main__":
    main()

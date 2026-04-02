# 🖼️ HEIC to Image Converter

A professional-grade Python tool to convert HEIC/HEIF images to JPG, JPEG, and PNG formats with **zero quality loss**, color profile preservation, and automatic folder watching.

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](#license)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)](#cross-platform)

## ✨ Features

### Core Features
- ✅ **Batch Conversion**: Scan and convert all HEIC files in a folder automatically
- ✅ **Multiple Formats**: Convert to JPG (default), JPEG, or PNG
- ✅ **Quality Preservation**: High-quality output (JPEG quality=95, subsampling=0)
- ✅ **Color Profile Support**: Preserves ICC color profiles from original images
- ✅ **EXIF Orientation**: Automatically corrects image rotation from iPhone/metadata
- ✅ **Error Handling**: Gracefully skips corrupted files and continues processing
- ✅ **Duplicate Prevention**: Avoids re-converting already processed files
- ✅ **Console Logging**: Real-time status with detailed conversion reports

### Advanced Features
- 🚀 **Folder Watching**: Automatically converts new HEIC files as they're added (with `--watch` flag)
- 🔄 **Race Condition Protection**: Wait mechanism ensures files are fully written before conversion
- 🌍 **Cross-Platform**: Works on Windows, macOS, and Linux
- 📊 **Recursive Scanning**: Processes HEIC files in nested subdirectories

## 📋 Quality Guarantees

| Format | Quality | Color Profile | EXIF Rotation |
|--------|---------|---------------|---------------|
| **JPEG** | 95 (no visible loss) | ✓ Preserved | ✓ Corrected |
| **PNG** | Lossless | ✓ Preserved | ✓ Corrected |

## 🚀 Quick Start

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Installation

1. **Clone or download this repository**

2. **Install dependencies**
   ```bash
   pip install Pillow pillow-heif watchdog
   ```

### Basic Usage

**Convert all HEIC files to JPG (default):**
```bash
python heic_converter.py "C:\path\to\heic\images" "C:\path\to\output"
```

**Convert to PNG:**
```bash
python heic_converter.py "C:\path\to\heic\images" "C:\path\to\output" --format png
```

**Convert to JPEG:**
```bash
python heic_converter.py "C:\path\to\heic\images" "C:\path\to\output" --format jpeg
```

## 📖 Usage Guide

### Command Structure
```bash
python heic_converter.py <input_folder> <output_folder> [OPTIONS]
```

### Positional Arguments
| Argument | Description |
|----------|-------------|
| `input_folder` | Path to folder containing .heic files |
| `output_folder` | Path where converted images will be saved |

### Optional Arguments
| Flag | Description | Default |
|------|-------------|---------|
| `-f, --format` | Output format (jpg, jpeg, png) | jpg |
| `-w, --watch` | Watch folder for new files (auto-convert) | Off |
| `-h, --help` | Show help message | - |

### Examples

**Example 1: Basic conversion to JPG**
```bash
python heic_converter.py "X:\Farewall\31" "X:\Farewall\31\New folder"
```

**Example 2: Convert to PNG with watching enabled**
```bash
python heic_converter.py "C:\Images\HEIC" "C:\Images\Converted" --format png --watch
```

**Example 3: Short flags**
```bash
python heic_converter.py "D:\Photos" "D:\Photos\Output" -f jpeg -w
```

**Example 4: Recursive subdirectory scanning**
Automatically processes .heic files in all subdirectories within the input folder.

## 🔄 Watch Mode (Folder Monitoring)

Watch a folder and automatically convert new HEIC files as they're added:

```bash
python heic_converter.py "C:\Live\Photos" "C:\Live\Converted" --watch
```

**Benefits:**
- Real-time conversion as files are added
- Prevents race conditions with built-in file access wait mechanism
- Automatic skip of already-converted files
- Stop anytime with `Ctrl+C`

## 🛡️ Error Handling

The converter handles common issues gracefully:

| Issue | Behavior |
|-------|----------|
| Corrupted HEIC file | Skips file, logs error, continues |
| Missing input folder | Shows error message, exits |
| Output folder doesn't exist | Creates folder automatically |
| File already converted | Skips with notification |
| File not fully written (watch mode) | Waits up to 5 seconds, then skips |

## 💻 System Requirements

- **Python**: 3.7+
- **OS**: Windows, macOS, or Linux
- **Memory**: Depends on image size (typically <500MB for standard photos)
- **Disk Space**: Enough for original + converted images

### Performance

| Batch Size | Typical Time | Format |
|------------|--------------|--------|
| 10 images | ~2-5 seconds | JPG |
| 50 images | ~10-20 seconds | JPG |
| 100 images | ~20-40 seconds | PNG (larger files) |

*Times depend on image resolution and system specs*

## 📦 Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| Pillow | Latest | Image processing |
| pillow-heif | Latest | HEIC/HEIF format support |
| watchdog | Latest | Folder monitoring (watch mode) |

Install all with:
```bash
pip install Pillow pillow-heif watchdog
```

## 🔧 Troubleshooting

### "ModuleNotFoundError: No module named 'PIL'"
**Solution**: Install Pillow
```bash
pip install Pillow
```

### "No module named 'pillow_heif'"
**Solution**: Install pillow-heif
```bash
pip install pillow-heif
```

### HEIC files not being detected
- Check file extension is `.heic` (case-insensitive)
- Verify input folder path is correct
- Ensure you have read permissions on the folder

### Converted images look different
- Original image may not have ICC profile
- Enable verbose output for debugging

### Watch mode not detecting files
- Ensure watchdog is installed: `pip install watchdog`
- Check folder path has write permissions
- Try stopping and restarting the watcher

## 📝 Output

The script provides real-time console feedback:

```
🚀 Starting HEIC Converter (format: PNG)
📂 Scanning 'X:\Farewall\31' for HEIC files...
✓ Converted 'X:\Farewall\31\IMG_1448.HEIC' → 'IMG_1448.png'
✓ Converted 'X:\Farewall\31\IMG_1449.HEIC' → 'IMG_1449.png'
✓ Converted 'X:\Farewall\31\IMG_1450.HEIC' → 'IMG_1450.png'
✅ Processed 3 HEIC files successfully.
```

## 🎯 Key Features Explained

### Quality Preservation (JPEG)
- **Quality Setting**: 95/100 (virtually no visible loss)
- **Subsampling**: 0 (prevents color degradation)
- **ICC Profile**: Preserved from original

### EXIF Orientation
- **Automatic Rotation**: Fixes images rotated by iPhone camera
- **Transparent Handling**: No user configuration needed

### Race Condition Protection
- **Wait Mechanism**: Ensures file is fully written before processing
- **Timeout**: 5 seconds maximum wait per file
- **Watch Mode**: Safe for real-time folder monitoring

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs or issues
- Suggest new features
- Submit pull requests
- Improve documentation

## 💡 Tips & Best Practices

1. **Batch Processing**: Place all HEIC files in one folder for efficient batch conversion
2. **Backup**: Keep original HEIC files as backup before conversion
3. **Format Choice**:
   - Use **JPG** for web/sharing (smaller files, excellent quality at 95%)
   - Use **PNG** for archival/printing (lossless, no quality loss)
4. **Watch Mode**: Ideal for automated workflows or continuous imports
5. **Performance**: PNG conversion creates larger files than JPG

## 🐛 Known Limitations

- Batch processing is single-threaded (future multi-threading optimization possible)
- Very large images (>50MP) may require more memory
- Some untypical EXIF orientations might not be corrected

## 📞 Support

If you encounter issues:
1. Check the [Troubleshooting](#troubleshooting) section
2. Ensure all dependencies are installed: `pip install --upgrade Pillow pillow-heif watchdog`
3. Test with a single HEIC file first
4. Check file permissions and disk space

## 🎉 Changelog

### v1.0.0 (Initial Release)
- ✅ Batch HEIC to JPG/PNG conversion
- ✅ Multiple output format support
- ✅ Quality preservation (JPEG quality=95)
- ✅ Color profile & EXIF orientation support
- ✅ Folder watching with auto-conversion
- ✅ Cross-platform compatibility
- ✅ Comprehensive error handling

---

**Built with ❤️ for image enthusiasts**

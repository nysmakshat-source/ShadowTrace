# SHADOWTRACE-DEVELOPMENfT

Created time: December 30, 2026 12:49 PM
Created by: Akshat Pokharel

first initial library import- 

| Library | Why we need it |
| --- | --- |
| Pillow | Open and inspect image files |
| ExifRead | Extract EXIF metadata from supported images |
| Tkinter | Desktop interface (usually included with Windows Python) |
| SQLite3 | Database (included with Python) |

# DAY 1

This is our first backend module.

A backend module performs the actual processing without being responsible for the visual interface.

Some important details:

- `os.path.isfile()` checks whether the selected path points to an existing file.
- `os.path.basename()` extracts the filename.
- `os.path.getsize()` retrieves file size in bytes.
- `Image.open()` reads image properties using Pillow.
- `exifread.process_file()` extracts available EXIF tags.
- `result` is a dictionary that organizes our findings.
- `return result` sends the completed analysis back to whichever part of the application called the function.
    
    ![image.png](image.png)
    

# First test of the metadata analyzer

![image.png](image%201.png)

# UNDERSTANDING HOW THE METADATA ANALYZER WORKS

**Why** `from PIL import Image` **instead of** `import pillow`**?**

Because Pillow is the installed package name, but its Python import namespace is `PIL`

### **Why did we use** `None`**?**

We don't know the image format and dimensions until Pillow inspects the image.

`None` acts as a temporary placeholder.

**Why is `metadata` an empty dictionary?**

Because we haven't extracted the metadata yet.

`Image.open()` opens the image and returns an image object.

### **Why did we use** `with`**?**

This is called a context manager.

It helps ensure that the image resource is properly closed when we're finished using it, including when an exception occurs inside the block.

This is good resource-management practice.

Let's decode `"rb"`:

- `r` = Read.
- `b` = Binary.

Why binary?

Image files contain binary data, not ordinary text.

`details=False` tells ExifRead not to process detailed MakerNote information.

The returned tags are stored in `tags`.

 loop goes through each key-value pair.

- `tag` receives the metadata name.
- `value` receives its corresponding information.
- `str(value)` converts the value into a string.

We then store each pair in our result dictionary.

Why convert values to strings?

It gives us a consistent, readable representation for displaying and eventually exporting metadata.

**Metadata analyzer execution flow**

```
┌─────────┐
│  START  │
└────┬────┘
↓
┌────────────────────────────┐
│ 1. Receive image path      │
└────────────┬───────────────┘
↓
┌────────────────────────────┐
│ 2. Check file existence    │
└────────────┬───────────────┘
↓
┌────────────────────────────┐
│ 3. Initialize result dict  │
└────────────┬───────────────┘
↓
┌────────────────────────────┐
│ 4. Extract image properties│
│    using Pillow            │
└────────────┬───────────────┘
↓
┌────────────────────────────┐
│ 5. Extract EXIF information│
│    using ExifRead          │
└────────────┬───────────────┘
↓
┌────────────────────────────┐
│ 6. Store information in    │
│    the dictionary          │
└────────────┬───────────────┘
↓
┌────────────────────────────┐
│ 7. Return the results      │
└────────────┬───────────────┘
↓
┌─────────┐
│   END   │
└─────────┘
```

```

# Implementation of Metadata Analyzer

## Overview

The Metadata Analyzer is the first backend
component developed for Project Shadow Trace.

Its primary purpose is to inspect image files
and retrieve basic file properties and available
EXIF metadata.

## Implementation

The module uses Python along with the Pillow,
ExifRead and OS libraries.

Pillow is responsible for opening images and
extracting their basic properties, including
image format and dimensions.

ExifRead is used to retrieve available EXIF
metadata from supported image files.

The OS module provides filesystem functionality
such as checking file existence, retrieving
file sizes and extracting filenames.

## Testing

A separate testing module was developed to
verify the functionality of the Metadata Analyzer.

The testing module accepts an image path,
calls the analyze_image() function, and displays
the extracted information.

## Debugging

Several development issues were encountered:

1. ModuleNotFoundError due to Python module
   search path configuration.

2. ImportError because the requested function
   was not available in the imported module.

3. KeyError caused by mismatched dictionary
   key capitalization.

4. Incorrect module execution syntax.

These issues were investigated and addressed
through module-path correction, code inspection,
dictionary key alignment and correct execution
commands.

## Current Limitations

- Not all image files contain EXIF metadata.
- Metadata can be modified.
- Unsupported or damaged images may fail analysis.
- The current testing interface is terminal-based.

## Future Improvements

- SHA-256 file integrity verification.
- Improved exception handling.
- Metadata categorization.
- Graphical user interface integration.
```
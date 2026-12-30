Shadow Trace
ShadowTrace is a Python-based desktop application that helps users review their digital
footprint and inspect metadata stored in image files. It uses Tkinter to create the graphical
interface and SQLite to store investigation records. The Digital Footprint Analyzer records
manually supplied public profile links and findings, while the Metadata Analyzer displays
image properties, EXIF information, and SHA-256 hashes. The project is planned over eight
weeks, covering setup, interface development, both modules, database integration, testing,
and documentation.


Aim and Objectives-------------------------------------------------------------------------
Aim: To develop a beginner-friendly desktop tool for reviewing digital-footprint information
      and inspecting metadata in local image files.
-Provide a place to record user-supplied public profile URLs and their sources.
-Organize findings with notes, dates, and confidence labels.
=Read basic image properties and available EXIF metadata from local files.
-Calculate SHA-256 hashes to support file-integrity checks.
-Compare selected image files using hashes and metadata fields.
-Highlight privacy-sensitive metadata, especially embedded GPS information.
-Save records locally and support a clear, readable report of the findings

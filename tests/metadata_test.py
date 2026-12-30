from modules.medataanalyzer import analyze_image

file_path = input("Enter image path: ")

try:
    result = analyze_image(file_path)

    print("\n===== SHADOW TRACE V1 =====") #DICTIONARY TO PRINT THE RESULTS

    print("Filename:", result["filename"])
    print("Size:", result["file_size"], "bytes")
    print("Format:", result["format"])
    print("Dimensions:", result["dimensions"])

    print("\n===== EXIF METADATA =====")

    if result["metadata"]:   # METADATA STORE GARNU PARENA?
        for tag, value in result["metadata"].items():
            print(f"{tag}: {value}")
    else:
        print("No EXIF metadata found.")

except Exception as error:  #IF NO METADATA OR FILE FOUND YO ERROR DEKHAUNAIIIIIIIIIIIIIIIIII PARYO 
    print("Analysis failed:", error)

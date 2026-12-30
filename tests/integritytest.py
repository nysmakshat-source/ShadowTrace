from modules.integritychecker import calculate_sha256

file_path = input('Enter your filepath: ')

try:
    file_hash= calculate_sha256(file_path)

    print('\n==== SHADOWTRACE V.1 ====')
    print('SHA-256 INTEGRITY CHECK!')
    print('File: ', file_path)
    print('SHA-256: ', file_hash)
    print('Hash Length: ', len(file_hash))

except Exception as error:
    print('Integrity check failed', error)
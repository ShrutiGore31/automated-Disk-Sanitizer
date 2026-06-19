"""


A simple utility to find and delete duplicate files within a directory
(and its subdirectories) based on file content, using MD5 checksums.



Author: Shruti Gore
"""

import hashlib
import os


def CalculateChecksum(FileName):
    """
    Calculate and return the MD5 checksum (hash) of a file's contents.
    Two files with identical content will produce the same checksum,
    regardless of their file names.

    Parameters:
        FileName (str): Path to the file.

    Returns:
        str: Hexadecimal MD5 checksum of the file.
    """
    fobj = open(FileName, "rb")        # open file in binary read mode

    hobj = hashlib.md5()               # create MD5 hash object

    Buffer = fobj.read(1000)           # read file in chunks of 1000 bytes

    while (len(Buffer) > 0):
        hobj.update(Buffer)            # update hash with current chunk
        Buffer = fobj.read(1000)       # read next chunk

    fobj.close()                       # close file after reading

    return hobj.hexdigest()            # return final hash as hex string


def FindDuplicate(DirectoryName="Shruti"):
    """
    Walk through the given directory (and subdirectories) and group
    all files by their checksum. Files sharing the same checksum
    are duplicates of each other.

    Parameters:
        DirectoryName (str): Path to the directory to scan.

    Returns:
        dict: {checksum: [list of file paths with that checksum]}
    """
    Ret = False

    # --- Validate that the path exists ---
    Ret = os.path.exists(DirectoryName)

    if (Ret == False):
        print("There is no such directory")
        return

    # --- Validate that the path is a directory (not a file) ---
    Ret = os.path.isdir(DirectoryName)

    if (Ret == False):
        print("It is not a directory")
        return

    Duplicate = {}   # dictionary to store checksum -> list of file paths

    # --- Recursively walk through directory tree ---
    for FolderName, SubFolderName, Filename in os.walk(DirectoryName):
        for fname in Filename:
            fname = os.path.join(FolderName, fname)   # full file path
            Checksum = CalculateChecksum(fname)        # get file's checksum

            # group files with the same checksum together
            if Checksum in Duplicate:
                Duplicate[Checksum].append(fname)
            else:
                Duplicate[Checksum] = [fname]

    return Duplicate


def DeleteDuplicate(Path="Shruti"):
    """
    Find duplicate files in the given directory and delete all
    copies except the first one found for each group of duplicates.

    Parameters:
        Path (str): Path to the directory to clean up.
    """
    MyDict = FindDuplicate(Path)   # get all files grouped by checksum

    # --- Keep only groups that have more than one file (actual duplicates) ---
    Result = list(filter(lambda x: len(x) > 1, MyDict.values()))

    Count = 0   # counts occurrences within current duplicate group
    Cnt = 0     # total number of files deleted

    for value in Result:
        for subvalue in value:
            Count = Count + 1
            if (Count > 1):                     # skip the first file (keep it)
                print("Deleted file : ", subvalue)
                os.remove(subvalue)              # delete duplicate file
                Cnt = Cnt + 1
        Count = 0   # reset counter for next group

    print("Total deleted files : ", Cnt)


def main():
    """
    Entry point of the script. Runs the duplicate deletion process
    on the default directory ("Shruti").
    """
    DeleteDuplicate()


if __name__ == "__main__":
    main()
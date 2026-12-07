import sys
from pathlib import Path
import os

def translator(code):
     code = code.replace("printstr", "print")
     code = code.replace("function", "def")
     code = code.replace("instr", "input")
     code = code.replace("condition", "if")
     code = code.replace("scondition", "elif")
     code = code.replace("altevent", "else")
     code = code.replace("import", "addon")
     code = code.replace("altout", "as")
     code = code.replace("#src", "from")
     code = code.replace("fman", "open")
     code = code.replace("lc", "lower()")
     code = code.replace("uc", "upper()")
     code = code.replace("combine", "join")
     return code

def main():
    if len(sys.argv) < 2:
            print("Visor Translator 1.0")
            print("Use: .vp file")
            return 1

    file_path = Path(sys.argv[1])

    if file_path.suffix.lower() != ".vp":
            print("InvalidFileError")
            return 1

    if not file_path.is_file():
        print(f"FileNotFoundError: {file_path}")
        return 1
            
    try:
        source = file_path.read_text(encoding="utf-8")
    except OSError as error:
        print(f"ReadingError: {error}")
        return 1

    pysrc = translator(source)

    output_path = file_path.with_suffix(".py")
    output_path.write_text(pysrc, encoding="utf-8")

if __name__ == "__main__":
    main()
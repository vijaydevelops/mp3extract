import os
from pathlib import Path
import subprocess

FOLDER_PATH = "F:/Music/sdmooseK/"
FOLDER_PATH = "./"

TARGET_EXT = {
    ".wav", ".ogg", ".m4a", ".opus", ".mka"
}
EXPECTED_EXT = TARGET_EXT.copy()
EXT_COUNTS = {}

def track_ext_count(extn: str) -> None:
    EXT_COUNTS[extn] = EXT_COUNTS.get(extn, 0) + 1
    
def convert_to_mp3_using_ffmpeg(
    # def convert_for_hmd_keypad(
    input_path: str, output_path: str
) -> Path:
    src = Path(input_path).expanduser().resolve()
    dst = Path(output_path).expanduser().resolve()

    if not src.is_file():
        raise FileNotFoundError(f"Input file not found: {src}")

    dst.parent.mkdir(parents=True, exist_ok=True)

    cmd = [
        "ffmpeg",
        "-y",  # overwrite output if it already exists
        "-i", str(src),
        "-vn",
        "-map_metadata", "-1",
        "-c:a", "libmp3lame",
        "-b:a", "128k",
        "-ar", "44100",
        "-ac", "2",
        str(dst),
    ]

    result = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        check=False,
    )

    if result.returncode != 0:
        raise RuntimeError(f"ffmpeg failed ({result.returncode}):\n{result.stderr}")
    else:
        print(f"ffmpeg resultcode({result.returncode}):\n{result.stdout}")

    return dst

def replace_dot_in_basename(base_name: str, extn: str) -> None:
    print(f"Processing - {extn}", base_name)
    new_name_chk = f"{base_name.replace(".", "_")}{extn}"
    print(f"New file name: {new_name_chk}")

    new_path = os.path.join(FOLDER_PATH, new_name_chk)
    if not os.path.exists(new_path):
        os.rename(file_path, new_path)
        # convert_to_mp3_using_ffmpeg(file_path, new_path)
    else:
        print(f"File {new_path} already exists")

for filename in os.listdir(FOLDER_PATH):
    file_path = os.path.join(FOLDER_PATH, filename)
    # print("Existing file path :", file_path)

    # if not os.path.isfile(file_path):
        # continue

    # ext = "".join(Path(filename).suffixes)
    basename, ext = os.path.splitext(filename)

    if ext in (".mp3",):
        track_ext_count(ext)
        replace_dot_in_basename(basename, ext)
        continue

    # p = Path(file_path).expanduser()
    # print("repr:", repr(str(p)))
    # print("cwd:", os.getcwd())
    # print("exists:", p.exists(), "is_file:", p.is_file())
    # print(ext)

    if ext in TARGET_EXT:
        print(f"Processing - {ext}", file_path)
        EXPECTED_EXT.add(ext)
        track_ext_count(ext)

        # basename, ext = os.path.splitext(filename)
        new_name = f"{basename.replace(" ", "_")}.mp3"
        print(f"New file name: {new_name}")

        newpath = os.path.join(FOLDER_PATH, new_name)
        if not os.path.exists(new_name):
            # os.rename
            convert_to_mp3_using_ffmpeg(file_path, newpath)
        else:
            print(f"File {new_name} already exists")

print(f"EXPECTED_EXT : {EXPECTED_EXT}")
print(f"EXT_COUNTS : {EXT_COUNTS}")

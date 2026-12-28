import os

MATCH = {41: 40, 93: 91, 125: 123}  # ) -> (, ] -> [, } -> {
OPENERS = (40, 91, 123)
KEEP = b"()[]{}"
DELETE = bytes(b for b in range(256) if b not in KEEP and b != 10)


def answers_for(data):
    # Only the six bracket bytes and LF can change an answer; dropping every
    # other byte first (UTF-8 continuation bytes never equal an ASCII bracket)
    # keeps the scan proportional to the brackets, not the file size.
    stream = data.translate(None, DELETE)
    answers = []
    stack = []
    ok = True
    for byte in stream:
        if byte == 10:
            answers.append(b"true" if ok and not stack else b"false")
            stack = []
            ok = True
        elif ok:
            if byte in OPENERS:
                stack.append(byte)
            elif not stack or stack.pop() != MATCH[byte]:
                ok = False
    if not data.endswith(b"\n"):
        answers.append(b"true" if ok and not stack else b"false")
    return answers


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = sorted(os.listdir(input_dir))[0]
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(input_dir, name), "rb") as handle:
        data = handle.read()
    answers = answers_for(data)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(output_dir, out_name), "wb") as handle:
        handle.write(b"\n".join(answers) + b"\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
def secure_archive(filename: str, action: str = "r",
                   content: str = "") -> tuple[bool, str]:
    try:
        with open(filename, action) as file:
            if action == "r":
                read_content: str = file.read()
                return (True, read_content)
            elif action == "w":
                file.write(content)
                return (True, "Content successfully written to file")
            else:
                return (False, "Unexpected file action")
    except Exception as error:
        out_str = f"{error}"
        return (False, out_str)


if __name__ == "__main__":
    print("=== Cyber Archives Security ===")

    # READ NON EXISTING FILE
    print("\nUsing 'secure_archive' to read from a nonexistent file:")
    print(f"{secure_archive('/not/existing/file', 'r')}")

    # READ INACCESSIBLE FILE.
    # ex suggest /etc/master.passwd. It doesn't exist in Ubuntu.
    # I use /etc/shadow to have the same effect of innaccessible file
    print("\nUsing 'secure_archive' to read from a inaccessible file:")
    print(f"{secure_archive('/etc/shadow', 'r')}")

    # READ EXISTING FILE
    print("\nUsing 'secure_archive' to read from a regular file:")
    sec_out = secure_archive('ancient_fragment.txt', 'r')
    print(f"{sec_out}")

    # WRITE TO A NEW FILE
    print("\nUsing 'secure_archive' to write previous content to a new file:")
    print(f"{secure_archive('new_file.txt', 'w', sec_out[1])}")

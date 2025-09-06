def copy_file(command: str) -> None:
    ls_command = command.split(" ")
    if (
            len(ls_command) < 3
            or ls_command[0] != "cp"
            or ls_command[1] == ls_command[2]
    ):
        return
    command, old_file_name, new_file_name = ls_command
    try:
        with (
            open(old_file_name, "r") as old_file,
            open(new_file_name, "w") as new_file
        ):
            new_file.write(old_file.read())
    except FileNotFoundError as e:
        print(e)

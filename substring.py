def sub_string(mainstring,substring):
    if substring in mainstring:
        return True
    else:
        return False
    main_str="amarnath sai"
    sub_str1="sai"
    sub_str2="madhu"
    if sub_string(mainstring,substring):
        print(f"{sub_str1} is present in {main_str}")
    else:
        print(f"{sub_str1} is  not present in {main_str}")

    if sub_string(mainstring,substring):
        print(f"{sub_str2} is present in {main_str}")
    else:
        print(f"{sub_str2} is  not present in {main_str}")

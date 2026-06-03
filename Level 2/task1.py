def validate_email(email):
    if email.count('@') != 1:
        print(f"'{email}' is NOT valid — missing or multiple '@'")
        return

    username, domain = email.split('@')

    if len(username) == 0:
        print(f"'{email}' is NOT valid — empty username")
        return

    if '.' not in domain:
        print(f"'{email}' is NOT valid — invalid domain")
        return

    if domain.startswith('.') or domain.endswith('.'):
        print(f"'{email}' is NOT valid — domain starts/ends with dot")
        return

    extension = domain.split('.')[-1]
    if len(extension) < 2:
        print(f"'{email}' is NOT valid — short domain extension")
        return

    print(f"'{email}' is a valid email address.")

inp = input("Enter an email address to validate: ")
validate_email(inp)
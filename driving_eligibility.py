def is_eligible_to_drive(age):
    if age >= 18:
        return True
    else:
        return False

# Example usage:
if __name__ == '__main__':
    person_age = int(input('Enter age: '))
    if is_eligible_to_drive(person_age):
        print('Eligible to drive.')
    else:
        print('Not eligible to drive.')
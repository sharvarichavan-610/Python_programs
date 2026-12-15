signal=input("Enter the Signal")
match signal:
    case 'green':
        print("GO")
    case 'yellow':
        print("Go Slow")
    case 'red':
        print("Stop")
    case _:
        print("Invalid Signal")
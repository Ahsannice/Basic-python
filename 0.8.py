

inp = input("enter the number: ")
try:
    inp_int = int(inp)
    print(2/inp_int)
except ZeroDivisionError as e:
    print(f"anerror occured: {e}")
except ValueError as e:
   print(f"error :{e}")
except Exception as e:
    print(f"unknown Error: {e}")
else:
    print("code has run successfully.")
finally:
   print("opratoin completed")
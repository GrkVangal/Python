def sandwich_ingredients(*args):
 #Print a summary of sandwich ingredients being ordered.
    print("\nThese are the sandwich ingredients:")
    for arg in args:
      print(f"-{arg}")

sandwich_ingredients()
sandwich_ingredients('salad','cucumber','chicken')
sandwich_ingredients('salad','cucumber','chicken','pasrami','tuna')
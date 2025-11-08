This project uses pygame and esper.  See @esper.md for esper documentation.

# CODING CONVENTIONS

* Make sure to write documentation for each method/function. Make sure to update the documentation if the function signature changes.
* Simple, one-time obvious helper functions can be prefixed with _ and left without documentation.

* Write short, optimized code rather than lengthy verbose spaghetti.
* Generate functional and vectorized code whenever possible avoiding loops.
* Do not create nested loops in your code unless absolutely necessary!

* Use python 3.12+ typing hints whenever possible.
* Avoid duplicated code!

* Do not use magic numbers or strings. Define them as constants first.

# Documentation
Output docstrings in the following format:
```
def function_name(arg1: arg1_type, arg2: arg2_type) -> return_type:
    """
    Description of the function.
    
    :param arg1: Description of the first argument.
    :param arg2: Description of the second argument.
    :return: Description of the return value.
    """
    ...
```

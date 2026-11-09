def input_temperature(temp_str) -> int:
    try:
    except:  


    return (int(temp_str))

def test_temperature(temp_value: int) -> None: 
    print(f"Input data is '{temp_value}'")
    try:
        print(f"Temperature is now {temp_value} °C")
    
    except ValueError:
        print(f"{ValueError}")
    
   
if __name__ == "__main__":
    temp_value = "abc"
    print(f"Input data is '{temp_value}'")
    test_temperature(input_temperature(temp_value))

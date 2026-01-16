import time
def tea_decorator(base_func):
    def timer(*args, **kwargs):
        start_time = time.time()
        result = base_func(*args, **kwargs)
        end_time = time.time()
        print(f"Tea brewed in {end_time - start_time:.2f} seconds.")
        return result
    return timer

@tea_decorator
def brew_tea():
    print("brewing tea.....")
    time.sleep(1)
    print("tea is ready!")

if __name__ == "__main__":
    brew_tea()

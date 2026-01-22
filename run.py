import multiprocessing
import time


def startJarvis():
    print("Process 1 Starting...", flush=True)
    from main import start
    start()
    print("Process 1 Exiting...", flush=True)


def listenHotword():
    print("Process 2 Starting...", flush=True)
    from Backend.feature import hotword
    hotword()
    print("Process 2 Exiting...", flush=True)


if __name__ == "__main__":
    # On Windows, multiprocessing requires this protection
    multiprocessing.freeze_support()

    process1 = multiprocessing.Process(target=startJarvis)
    process2 = multiprocessing.Process(target=listenHotword)

    process1.start()
    process2.start()

    process1.join()

    # After process1 is done, we terminate process2
    if process2.is_alive():
        print("Terminating Process 2...", flush=True)
        process2.terminate()
        process2.join()

    print("System is terminated.")

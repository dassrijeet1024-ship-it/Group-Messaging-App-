import socket
import threading
import sys
import MySQLdb
import bcrypt

# Avengers Assemble!

HOST = '192.168.1.9'
PORT = 1250
HEADER = 64

def start_client(): # Main thread for the client to send messages to the server
    f = socket.socket() # Creating the socket object and specifying the TCP/IP Protocol
    f.connect((HOST, PORT)) # Connecting to the server using the specified IP Address and port number

    name = input("Enter your name: ") # Taking input from the user for their name
    
    thread2 = threading.Thread(target=receive_messages, args=(f, name)) # Creating a thread to receive messages from the server
    thread2.daemon = True # Setting the thread as a daemon thread so that it will exit when the main thread exits
    thread2.start() # Starting the thread to receive messages from the server

    while True:

        message = input(f"{name}: ") # Taking input from the user
        if message.lower() == 'exit': # If the user types 'exit', the client will close the connection and exit
            f.close() # Closing the connection to the server           
            break

        full_message = f"{name}: {message}" # Concatenating the name and message to send to the server

        f.sendall(full_message.encode()) # Sending the message to the server after encoding it to bytes

def receive_messages(f, name):
    
    while True:

        try:
            data = f.recv(1024) # Receiving data from the server, 1024 bytes at a time

            if not data: # If no data is received, it means the server has closed the connection
                print("Server has closed the connection.")
                break

            with threading.Lock(): # Using a lock to prevent multiple threads from printing at the same time
                print("\r" + data.decode()) # Printing the data received from the server after decoding it to string

                print(f"{name}: ", end='', flush=True) # Printing the user's name and a prompt for input without a newline
    
        except Exception as e:
            print(f"An error occurred: {e}") # Printing any exceptions that occur during receiving messages
            break

def Login(Name):
    conn = MySQLdb.connect(host = 'localhost', database = "App_Database", user = 'srijeet', password = "Srijeet@MySQL1024") # Establishing connection to MySQL Database
    cursor = conn.cursor() # To execute SQL Commands and fetch query results
    
    try:
        cursor.execute(retr, arg_name) # Enters arguments and executes the SQL Query

        row = cursor.fetchone() # Fetches the specified row from MySQL Database table

        if row:
            Hashpass = row[4] # This is the hashed password stored in the database
            Hashpass_bytes = Hashpass.encode('utf-8') # Converting the hashed password stored in the database, from string to bytes

            userBytes = password_input.encode('utf-8') # Converts user input password, to bytes
            result = bcrypt.checkpw(userBytes, Hashpass_bytes) # Verifies user inputted password against the stored password, returns Boolean value

            if result == True:
                print("Logged in succesfully!")
                print(row)  # Returns a tuple containing the row data
            elif result == False:
                print("Password is not matching!")
                sys.exit()
            else:
                print("Skibidi Toilet!")
            
        else:
            print("No matching row found.")

        conn.commit() # Saves changes to database
    
    except Exception as error:
        conn.rollback()
        print("Login failed! Sorry!")
        print(error)
    
    finally:
        # Closes the database connection
        cursor.close()
        conn.close()

def Register(Name, Number, email, password):
    conn = MySQLdb.connect(host = 'localhost', database = "App_Database", user = 'srijeet', password = "Srijeet@MySQL1024") # Establishing connection to MySQL Database
    cursor = conn.cursor() # To execute SQL Commands and fetch query results

    try:
        cursor.execute(register % args) # Entering the arguments and executing the SQL Query
        conn.commit() # Saving changes to database
        print("Data successfully entered into database! ")
    
    except Exception as error:
        conn.rollback() # Reverts back changes if program fails
        print("Data entry failed! Sorry!")
        print(error)
    
    finally:
        # Closes the database connection
        cursor.close()
        conn.close()

if __name__ == "__main__":

        # Option console
    print("1. Register")
    print("2. Already a User? Login")
    print("3. Exit")

    option1 = int(input("Enter option: "))

    if option1 == 1:

        # Taking User input
        Name = input("Enter Name: ")
        Number = input("Enter Phone Number: ")
        email = input("Enter email: ")
        password = input("Enter password: ")

        # Converting use input password, from string to bytes
        bytes = password.encode('utf-8')

        salt = bcrypt.gensalt() # Generating the salt
        hash = bcrypt.hashpw(bytes, salt) # Concatenating the salt to the password

        hash_string = hash.decode('utf-8') # Converting user input password, from bytes to string, in order to upload it to the database

        args = (Name, Number, email, hash_string) # Tuple containing the formal arguments
        register = "INSERT INTO User_DataTable(Name, Number, email, password) VALUES('%s', '%s', '%s', '%s')" # SQL Query to input user data into database

        Register(Name, Number, email, hash_string) # Calls the Register function

        conn = MySQLdb.connect(host = 'localhost', database = "App_Database", user = 'srijeet', password = "Srijeet@MySQL1024") # Establishing connection to MySQL Database    
        cursor = conn.cursor() # To execute SQL Commands and fetch query results

    if option1 == 2:

        # Taking user input
        Name = input("Enter Name: ")
        Name

        password_input = input("Enter your password: ")
        password_input 

        # To retrieve the row containing user data
        arg_name = (Name,)
        retr = "SELECT User_ID, Name, Number, Email, Password FROM User_DataTable WHERE Name = %s"

        Login(Name) # Calls Login function for login authentication

        conn = MySQLdb.connect(host = 'localhost', database = "App_Database", user = 'srijeet', password = "Srijeet@MySQL1024") # Establishing connection to MySQL Database    
        cursor = conn.cursor() # To execute SQL Commands and fetch query results

    if option1 == 3:
        sys.exit() # Exits program

    start_client() # Calling the start_client function to execute the code
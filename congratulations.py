# CONGRATULATIONS MESSAGE USING STRING OPERATIONS

# Input name
name = input("Enter your name: ")

# Input message
message = input("Enter a congratulations message: ")

# String Operations
uppercase_name = name.upper()
lowercase_message = message.lower()
message_length = len(message)
reversed_message = message[::-1]

# Output
print("\n----- CONGRATULATIONS MESSAGE -----")
print("Name in Uppercase:", uppercase_name)
print("Message in Lowercase:", lowercase_message)
print("Length of Message:", message_length)
print("Reversed Message:", reversed_message)

# Final Message
final_message = "Congratulations " + name + "! " + message
print("\nFinal Message:")
print(final_message)

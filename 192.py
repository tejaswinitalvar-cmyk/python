# YouTube Playlist Manager using python programming language 

playlist = []

while True:
    print("\n--- Playlist Manager ---")
    print("1. Add Song")
    print("2. View Playlist")
    print("3. Remove Song")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        song = input("Enter song name: ")
        playlist.append(song)
        print("Song added successfully!")

    elif choice == "2":
        print("\nYour Playlist:")

        if playlist:
            for i, song in enumerate(playlist, start=1):
                print(i, ".", song)
        else:
            print("Playlist is empty!")

    elif choice == "3":
        song = input("Enter song name to remove: ")

        if song in playlist:
            playlist.remove(song)
            print("Song removed successfully!")
        else:
            print("Song not found!")

    elif choice == "4":
        print("Thank you for using Playlist Manager!")
        break

    else:
        print("Invalid choice! Try again.")
      

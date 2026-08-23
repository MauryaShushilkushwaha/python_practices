import json
def load_data():
    try:
        with open('youtube.txt', 'r') as file:
            test = json.load(file)
            print(type(test))
            return test
            return json.load(file)
    except (FileNotFoundError,json.JSONDecodeError):
        return []

def save_data_helper(videos):
    with open('youtube.txt', 'w') as file:
        json.dump(videos,file)

def list_all_video(videos):
    print("\n")
    print("*" * 70)
    for index,video in enumerate(videos, start =1):
        print(f"{index}. {video['name']}, Duration: {video['time']}")
    print("\n")
    print("*" * 70)
def Add_your_video(videos):
    name = input("Enter video name:")
    time = input("Enter video time:")
    videos.append({'name': name, 'time': time})
    save_data_helper(videos)
    
def update_your_video(videos):
    list_all_video(videos)
    index = int(input("Enter the video number to update"))
    if 1 <= index <= len(videos):
        name = input("Enter the new video name")
        time = input("Enter the new video time")
        videos[index-1] = {'name':name, 'time':time}
        save_data_helper(videos)
    else:
        print("Invalid index selected")

def Delete_your_video(videos):
    list_all_video(videos)
    index=int(input("Enter the vidoe number to be deleted"))

    if 1<= index <= len(videos):
        del videos[index-1]
    else:
        print("Invalid video index selected")

def main():
    videos = load_data()
    while  True:
        print("\n Youtube manager| choose video")
        print("2. List all video ")
        print("3. Add a youtube video")
        print("4. update youtube video detail")
        print("5. delete youtube  video")
        print("6. exit the app")
        choice = input("Enter your choice: ")
        print(videos)

        match choice:
            case "1":
                list_all_video(videos)
            case "2":
                Add_your_video(videos)
            case "3":
                update_your_video(videos)
            case "4":
                Delete_your_video(videos)
            case "5":
                break
            
            case _:
                print("Invalid choice: ")

if __name__ == "__main__":
    main()

        

        
        
        

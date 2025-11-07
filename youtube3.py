import sqlite3

con=sqlite3.connect("youtube.db")

cursor=con.cursor()
cursor.execute('''
    CREATE TABLE IF NOT EXISTS VIDEOS(
    id INTEGER PRIMARY KEY ,
    name TEXT NOT NULL,
    time TEXT NOT NULL
    )

''')
def list_video():
    cursor.execute("SELECT * FROM VIDEOS")
    for row in cursor.fetchall():
        print(row)
def Add_video(name, time):
    cursor.execute("INSERT INTO VIDEOS(name, time) VALUES (?, ?)", (name, time))
    con.commit()
def Update_video(new_name,new_time,video_id):
    cursor.execute("UPDATE VIDEOS SET name =?,time=? WHERE id=?",(new_name,new_time,video_id))
    con.commit()
def Delete_video(video_id):
    cursor.execute("DELETE FROM VIDEOS WHERE id=?",(video_id))
    con.commit()
    

def main():
    while True:
        print("\n youtube manager app with DB")
        print("1.List video\n2.Add video\n3.Update Video\n4.Delete Video\n5.Exit")
        choice=input("Enter Your choice")
        
        if choice=='1':
            list_video()
        elif choice=='2':
            name=input("Enter the video name : ")
            time=input("Enter the video time :")
            Add_video(name,time)
        elif choice=='3':
            video_id=input("Enter the video id to update: ")
            name=input("Enter the video name :")
            time=input("Enter the video time :")
            Update_video(video_id,name,time)
        elif choice=='4':
            video_id=input("Enter the video id to delete :  ")
            
            Delete_video(video_id,)

        elif choice=='5':
            break;
        else:
            print("Invalide choice")
    con.close()        



if __name__=="__main__":
    main()
# storage estimator: works out how much space a set of files needs

photos = int(input("Number of photos: "))
photo_size_mb = float(input("Average photo size (MB): "))
videos = int(input("Number of videos: "))
video_size_mb = float(input("Average video size (MB): "))
documents = int(input("Number of documents: "))
document_size_kb = float(input("Average document size (KB): "))

# documents are in KB so convert them to MB first
total_mb = photos * photo_size_mb + videos * video_size_mb + documents * document_size_kb / 1024

print("Total storage needed:", total_mb, "MB")

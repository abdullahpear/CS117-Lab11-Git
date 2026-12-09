# storage estimator: works out how much space a set of files needs

photos = int(input("Number of photos: "))
photo_size_mb = float(input("Average photo size (MB): "))
videos = int(input("Number of videos: "))
video_size_mb = float(input("Average video size (MB): "))
documents = int(input("Number of documents: "))
document_size_kb = float(input("Average document size (KB): "))

# documents are in KB so convert them to MB first
photos_mb = photos * photo_size_mb
videos_mb = videos * video_size_mb
documents_mb = documents * document_size_kb / 1024
total_mb = photos_mb + videos_mb + documents_mb

print(f"Photos:    {photos_mb:.2f} MB")
print(f"Videos:    {videos_mb:.2f} MB")
print(f"Documents: {documents_mb:.2f} MB")
print(f"Total storage needed: {total_mb:.2f} MB")
print(f"Total storage needed: {total_mb / 1024:.2f} GB")

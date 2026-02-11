import cloudinary
import cloudinary.uploader

# 🔒 Replace with your actual credentials
cloudinary.config(
    cloud_name="dyrnagkow",
    api_key="414796782799776",
    api_secret="W-u40EOdoBej7KiGib1UFE095Jc",
    secure=True,
)

# Path to any local image
IMAGE_PATH = "/home/grenate/home/ktluxe_admin/scripts/inspo1.jpg"  # use any image on your machine

result = cloudinary.uploader.upload(
    IMAGE_PATH,
    folder="ktluxe/test",
    public_id="manual_test_upload",
)

print("Upload successful")
print("Secure URL:", result["secure_url"])

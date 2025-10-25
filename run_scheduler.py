import schedule
import time
from src.post_image import create_media_container, publish_container

def job_post():
    image_url = 'https://example.com/images/today.jpg' # Change this to your actual image URL
    caption = 'Automated post'
    
    try:
        print("Attempting to post...")
        cid = create_media_container(image_url, caption)
        
        print(f"Media container created: {cid}. Waiting 5s for processing...")
        # wait for processing
        time.sleep(5) 
        
        publish_container(cid)
        print('Posted successfully')
    except Exception as e:
        print('Post failed:', e)

# Schedule the job
schedule.every().day.at("09:00").do(job_post)

print("Scheduler started. Waiting for 9:00 AM to run job...")

if __name__ == "__main__":
    # Run once immediately for testing (optional, you can comment this out)
    # job_post() 
    
    while True:
        schedule.run_pending()
        time.sleep(30)

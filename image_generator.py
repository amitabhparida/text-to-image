import requests
from PIL import Image,ImageEnhance, ImageFilter
from io import BytesIO
from config import HF_API_KEY 

def generate_image_from_text(prompt):
    API_URL="https://router.huggingface.co/hf-inference/models/stabilityai/stable-diffusion-3-medium-diffusers"
    headers={"Authorization":f"Bearer {HF_API_KEY}"}
    payload={"inputs":prompt}

    response=requests.post(API_URL, headers=headers,json=payload)
    if response.status_code==200:
        image=Image.open(BytesIO(response.content))
        return image
    else:
        raise Exception("request failed")
    
def post_process_image(image):
    enhancer=ImageEnhance.Brightness(image)
    bright_image=enhancer.enhance(1.2)

    enhancer=ImageEnhance.Contrast(bright_image)
    contrast_image=enhancer.enhance(1.3)

    soft_focus_image=contrast_image.filter(ImageFilter.GaussianBlur(radius=2))

    return soft_focus_image

def main():
    print("Welcome to post process magic workshop! Enter the text to generate your image")
    print("Type q to quit")

    while True:
        user_input=input("enter a description for the image")

        if user_input.lower()=="exit":
            break
        try:
            print("generating image...............................")
            image=generate_image_from_text(user_input)
            print("Applying post processing effects")
            processed_image=post_process_image(image)
            processed_image.show()

            save_option=input("Do you want to save the image yes/no").strip().lower()
            if save_option=="yes":
                file_name=input("Enter the name of the image")
                processed_image.save(f"{file_name}.png")
                print(f"image saved {file_name.png}")
            print("_"*80)
        except Exception as e:
            print("an error occurred",e)

if __name__=="__main__":
    main()

    
        
    

    
            













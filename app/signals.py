from django.db.models.signals import post_save,post_delete
from django.dispatch import receiver
from app.models import *
from django.core.mail import send_mail
from django.conf import settings
import os
@receiver(post_save,sender=User)
def user_send_mail(sender,instance,created,**kwargs):
    if created:
        send_mail('🌦️ Welcome to  SkyCast Weather!',
                       f"""✅ Registration Successful!

                            👋 Hello {instance.username},

                            🎉 Welcome aboard! Your SkyCast  Weather account has been successfully created and is now active.  
                            We’re thrilled to have you with us and can’t wait for you to explore our real-time weather tracking tools. 🚀

                            ✨ With your new account, you can:
                            1️⃣ Search and save weather data for your preferred cities 🏙️  
                            2️⃣ Get accurate temperature, humidity, and wind speed updates 🌡️💨  
                            3️⃣ View your personalized weather history anytime 📜  
                            4️⃣ Plan your activities or farming schedule with precision 🌱

                            📩 If you ever need assistance, just reply to this email — our support team is here for you. 🤝

                            Thank you for joining SkyCast  Weather!  
                            Stay informed, plan smart, and let the sun (or rain) work in your favor. 🌤️

                            Warm regards,  
                            💼 The SkyCast Weather Team
                            """
                        ,
                      settings.EMAIL_HOST_USER,
                      [instance.email],
                      fail_silently=False)
        

@receiver(post_delete,sender=Profile)
def delete_image(sender,instance,**kwargs):
    if instance.profile_pic:
        filepath=instance.profile_pic.path
        if os.path.isfile(filepath):
            os.remove(filepath)

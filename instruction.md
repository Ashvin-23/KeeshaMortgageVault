#### **Create project folder and virtual environment.**



\-> Pehle har koi project kare tab uss folder me jake terminal me ye likhe,



* python -m venv venv -> virtual environment create karne ke liye



&#x09;Set-ExecutionPolicy 

* &#x09;-Scope CurrentUser 		-> virtual environment ka use karne ke liye execution

&#x09;-ExecutionPolicy RemoteSigned



* Django install ke liye ye likhe -> python -m pip install django djangorestframework
* Django version check -> python -m django --version



\-> ye sab download ho gya yani virtual environment connected successfully.



\-> uske bad project structure create karna padta he.



* main file -> django-admin startproject config
* Run Django server -> python manage.py runserver



&#x09;-> if run perfectly then connected successfully



#### **Django Application Structure start karenge.**



\-> project connect karne ke bad uske andar alag alag apps create karni padti he so uske liye,



* mkdir apps
* New-Item apps\\\_\_init\_\_.py -ItemType File



\-> then apne jitney bhi apps banana he vo add karenge terminal through,



* python manage.py startapp public apps/public
* python manage.py startapp accounts apps/accounts
* python manage.py startapp mortgages apps/mortgages
* python manage.py startapp consultations apps/consultations
* python manage.py startapp documents apps/documents
* python manage.py startapp enquiries apps/enquiries
* python manage.py startapp dashboard apps/dashboard



\-> Har app ke andar Django automatically models.py, views.py, admin.py, apps.py aur migrations folder create karega.



\-> yaha tak hamne sikha project create, app create.



#### **Django Settings Configuration.**



\-> abhi hame sari apps co connect karna padega to uske liye,



* go to the file 	-> config/settings.py
* search for 		-> INSTALLED APPS
* Tumhe kuch aisa code milega:



INSTALLED\_APPS = \[

&#x20;   'django.contrib.admin',

&#x20;   'django.contrib.auth',

&#x20;   'django.contrib.contenttypes',

&#x20;   'django.contrib.sessions',

&#x20;   'django.contrib.messages',

&#x20;   'django.contrib.staticfiles',

]



* Iske andar hamare seven apps add karo:



INSTALLED\_APPS = \[

&#x20;   'django.contrib.admin',

&#x20;   'django.contrib.auth',

&#x20;   'django.contrib.contenttypes',

&#x20;   'django.contrib.sessions',

&#x20;   'django.contrib.messages',

&#x20;   'django.contrib.staticfiles',



&#x20;   # KMV Applications

&#x20;   'apps.public',

&#x20;   'apps.accounts',

&#x20;   'apps.mortgages',

&#x20;   'apps.consultations',

&#x20;   'apps.documents',

&#x20;   'apps.enquiries',

&#x20;   'apps.dashboard',

]



\-> uske bad hame uss app ke liye jo bhai base template banayenge usko connect karna paega to uske liye,



* Configure Templates
* settings.py mein TEMPLATES search karo.
* Uske DIRS ko change karo:



&#x09;'DIRS': \[BASE\_DIR / 'templates'],



* Isse Django root ke templates folder mein HTML files search karega.



\-> uske bad hame kuch static files add karni ho to uske liye,



* settings.py ke bottom mein ye add karo:



STATIC\_URL = 'static/'



STATICFILES\_DIRS = \[

&#x20;   BASE\_DIR / 'static',

]



MEDIA\_URL = 'media/'

MEDIA\_ROOT = BASE\_DIR / 'media'



* static – CSS, JavaScript aur images.
* media – Customers ke uploaded documents.



\-> iske bad kuch folder hame bhai create karne padenge jese ki template, media, static ke liye folder.



* mkdir templates
* mkdir static
* mkdir media



\-> then hame bar bar check karte rehna he ki sab kuch sahi se chal raha he ya nahi to uske liye,



* python manage.py check
* output -> System check identified no issues (0 silenced).



#### **URL Routing and Homepage Setup karenge.**



**-> view.py me function define honge jo request accept karke render karenge**

**->** 



###### \-> **Create homepage view:**

&#x09;File open karo: apps/public/views.py



\-> Is code ko add karo:

&#x09;def home(request):

&#x20;   	    return render(request, 'public/home.html')



&#x09;-> Meaning: Jab customer homepage open karega, Django public/home.html display karega.



###### **-> Create app URLs:**

&#x09;apps/public ke andar new file create karo:
	-> urls.py



&#x09;add code : 

&#x09;	from django.urls import path

&#x09;	from . import views



&#x09;	urlpatterns = \[

&#x09;	    path('', views.home, name='home'),

&#x09;	]

###### **-> Configure main URLs:**

&#x09;Open:



&#x09;config/urls.py



&#x09;Code ko update karo:



&#x09;	from django.contrib import admin

&#x09;	from django.urls import path, include



&#x09;	urlpatterns = \[

&#x09;	    path('admin/', admin.site.urls),

&#x09;	    path('', include('apps.public.urls')),     <- add this path on this code

&#x09;	]



###### **-> Create HTML template:**



&#x09;Folders create karo:

&#x09;mkdir templates\\public





&#x09;Ab file create karo:

&#x09;templates/public/home.html

&#x09;

&#x09;Code:

&#x09;	Add code as your basic design



###### **-> Test Homepage:**



&#x09;python manage.py runserver





\-> python package list install karne ke liye,

* pip freeze > requirements.txt
* Isse tumhare project mein installed Python packages ki list save ho jayegi.



\-> requirements.txt file me kya he janne ke liye,

* Get-Content requirements.txt
























































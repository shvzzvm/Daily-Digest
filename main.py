from modules.Cardinals_fetch import get_STL_Cardinals_update
#from modules.youtube_fetch import 
#from modules.Arsenal_fetch import
#from modules.news_fetch import
from modules.drafts_send import send_to_drafts #testing out Cardinals_fetch.py dont want a millioin notes created in drafts every time i test


result = get_STL_Cardinals_update()
print(result)
send_to_drafts(result) #testing out Cardinals_fetch.py dont want a millioin notes created in drafts every time i test


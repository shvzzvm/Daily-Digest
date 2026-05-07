from modules.Cardinals_fetch import get_STL_Cardinals_update
#from modules.youtube_fetch import 
#from modules.Arsenal_fetch import
#from modules.news_fetch import
from modules.drafts_send import get_draft_uuid, send_to_drafts
#testing out Cardinals_fetch.py dont want a millioin notes created in drafts every time i test


result = get_STL_Cardinals_update()
# print(result) debug line
# print(get_draft_uuid()) debug line
send_to_drafts(result) #testing out Cardinals_fetch.py dont want a millioin notes created in drafts every time i test


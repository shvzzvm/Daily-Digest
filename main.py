from modules.Cardinals_fetch import get_STL_Cardinals_update
from modules.drafts_send import send_to_drafts

result = get_STL_Cardinals_update()
print(result)
send_to_drafts(result)


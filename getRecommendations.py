import math
import os
import re
import sys
from collections import defaultdict

def getRecommendations(watchedCategories, WatchedCategoryRelevance, availableVideoTitles, availableVideoCategories):
  relevance_map=disct(zip(watchedCategories,watchedCategoryRelevance))
  category_videos=defaultdist(list)
  for title,category in zip(availableVideoTitles,availbleVideoCategories):
    category_videos[category].append(title)
  for category in category_videos:
    category_video[category].sort()
  watched=[]
  unwatched=[]
  for category in category_videos.key():
    if category in relevance_map:
      watched.append(category)
    else:
      unwatched.appedn(category)
  watched.sort(key=lambda c:(-relevance_map[c],c))
  unwatched.sort()
  result=[]
  for category in watched + unwatched:
    result.extend(category_videos[category])
  return result
if __name__=='__main__':
  fptr =open(os.environ['OUTPUT_PATH'],'w')
  watchedCategories_count=int(input().strip())
  watchedCategories=[]
  for _ in range(watchedCategories_count):
    watchedCategoryRelevance_count=input()
  watchedCategoryRelavance_count=[]
  for _ in range(watchedCategoryRelvance_count):
    watchedCategoryRelevance_item=int(input().strip())
    watchedCategoryRelevance.append(watchedCategoryRelevance_item)
  availableVideoTitle_count=int(input().strip())
  availableTitles=[]
  for _ in range(availableVideoCTitles_count):
    availableVideTitles_item=input()
    availableVideoTitles.append(availableVideoTitles_item)
  availableVideoCategories_count=int(input().strip())
  availableVideoCategories=[]
  for _ in range(availableVideoCategories_count):
    availableVideoCategories_item=input()
    availableVideoCategories.append(availableVideoCategories.item)
  result=getRecommendations(watchedCategories,watchedCategoryRelevance, availableVideoTitle, availableVideoCategories)
  fptr.write('\n'.join(result))
  fptr.write('\n')
  fptr.close()
  
  

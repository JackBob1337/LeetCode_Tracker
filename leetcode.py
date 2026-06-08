import httpx
import os
from dotenv import load_dotenv

load_dotenv()

def makeRequest():
    leetcode_session = os.getenv("LEETCODE_SESSION")
    csrf_token = os.getenv("csrftoken")

    if not leetcode_session or not csrf_token:
        raise ValueError("In .env must be leetcode_session and csrf_token")
    
    request = httpx.post('https://leetcode.com/graphql',
                         json={
                             'operationName': 'userProgressQuestionList',
                             'query': '\n    query userProgressQuestionList($filters: UserProgressQuestionListInput) {\n  userProgressQuestionList(filters: $filters) {\n    totalNum\n    questions {\n      translatedTitle\n      frontendId\n      title\n      titleSlug\n      difficulty\n      lastSubmittedAt\n      numSubmitted\n      questionStatus\n      lastResult\n      topicTags {\n        name\n        nameTranslated\n        slug\n      }\n    }\n  }\n}\n    ',
                             'variables': {'filters': {'skip': 0, 'limit': 50}}
                         },
                         cookies={
                            'LEETCODE_SESSION': leetcode_session,
                            'csrftoken': csrf_token
                        }) 
    
    # print(request.status_code)
    # print(request.json())

    data = request.json()

    return data["data"]["userProgressQuestionList"]["questions"]



def parse_questions(questions):
    results = []
    for question in questions:
        item = {
            'id': question['frontendId'],
            'title': question['title'],
            'difficulty': question['difficulty'],
            'status': question['questionStatus'],
            'last_submitted': question['lastSubmittedAt'].split("T")[0],
            'tags': [tag['name'] for tag in question.get('topicTags', [])] 
        }
        results.append(item)

    return results

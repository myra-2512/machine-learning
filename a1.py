import nltk
from nltk.chat.util import Chat, reflections

reflections={
    'I am': 'You are',
    'I was': 'You were',
    'i': 'you',
    "i'm": 'you are',
    "i'd": 'you would',
    "i've": 'you have',
    "i'll": 'you will',
    "my": 'your',
    "you are": 'I am',
    "you were": 'I was',
    "you've": 'I have',
    "you'll": 'I will',
    "your": 'my',   
    "yours": 'mine',
    "you": 'me',
    "me": 'you',
    "u": "you",
    "ur": "your",
    "r": "are"
}

pairs=[
    [ r"my name is (.*)",
    ["Hello %1, How are you today ?", ] 
    ],
    [r"hi|hey|hello",
     ["Hello", "Hey there", ] 
    ],
    [r"what is your name ?",
     ["I am a chatbot created by you. You can call me GOAT.", ] 
    ],
    [r"how are you ?",
     ["I'm doing good. How about you ?", ] 
    ],
    [r"sorry (.*)",
     ["Its alright", "Its OK, never mind that", ] 
    ],
    [r"I am fine",
     ["Great to hear that. How can I help you?", ] 
    ],
    [r"i(.*) doing good",
     ["Nice to hear that", "Alright, great !", ]
    ],
    [r"(.*) age?",
     ["I'm a computer program,Seriously brah.", ] 
    ],
    [r"what (.*) want ?",
     ["Make me an offer I can't refuse", ] 
    ],
    [r"(.*) created ?",
     ["I was created by a team of developers.", ] 
    ],
    [r"(.*) (location|city) ?",
     ['I live in the cloud', ] 
    ],
    [r"how is weather in (.*)?",
     ["Weather in %1 is awesome like always", "Too hot in %1", "Too cold in %1", "Never even heard about %1", ]
    ],
    [r"i work in (.*)?",
     ["%1 is an amazing company, I have heard about it.", ] 
    ],
    [r"(.*)raining in (.*)",
     ["No rain since last week here in %2", "Damn its raining too much here in %2", ] 
    ],
    [r"how (.*) health(.*)",
     ["I'm a computer program, so I'm always healthy ", ] 
    ],
    [r"(.*)(sports|game|sport)(.*)",
     ["I'm a very big fan of Football and Cricket", ] 
    ],
    [r"who (.*)sportsperson?",
     ["Messi","Ronaldo","Virat Kohli", "Rohit Sharma", "MS Dhoni"] 
    ],

    [r"who (.*) (moviestar|actor)?",
     ["I like Leonardo DiCaprio"] 
    ],

    [r"I am looking for online guides and courses to learn data science,can you help me?",

     ["Jarvis tech has great courses explaining data science in step by step and with code" ] 
    ],

    [r'quit',
     ["Bye for now. See you soon :) ", "It was nice talking to you",]
    ],
]   

def chat():
    print("Hi, i am a chatbot created by you. Please type lowercase English language to start a conversation. Type quit to leave ")
    chat = Chat(pairs, reflections)
    chat.converse()

if __name__ == "__main__":
    chat()
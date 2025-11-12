# tests.py
import random
from datetime import datetime

simple_test = [
    {
        "type": "choose",
        "question": "Manager: Where's Mr Davidson?\nAssistant: Oh, he's ___ London today.",
        "options": ["in", "on", "to", "at"],
        "correct": "in"
    },
    {
        "type": "choose", 
        "question": "Andrew: Where ___ Alicia come from?\nMartin: I think she's from the United States.",
        "options": ["is", "do", "are", "does"],
        "correct": "does"
    },
    {
        "type": "choose",
        "question": "Father: Are we ready to go?\nDaughter: No, Mum can't find ___ hat.",
        "options": ["its", "his", "her", "their"],
        "correct": "her"
    },
    {
        "type": "choose",
        "question": "Alicia: I'm going to the supermarket. Do you want anything?\nPeter: Could you get ___ milk, please?",
        "options": ["a", "any", "some", "every"],
        "correct": "some"
    },
    {
        "type": "choose",
        "question": "Manisha: What did you do at the weekend?\nNicola: I ___ tennis with my friend on Saturday.",
        "options": ["play", "played", "plays", "playing"],
        "correct": "played"
    },
    {
        "type": "choose",
        "question": "Miriam: Are you coming to my party on Tuesday?\nBrian: I'm really sorry, but I ___ to take my daughter to the airport.",
        "options": ["has", "had", "have", "having"],
        "correct": "have"
    },
    {
        "type": "choose",
        "question": "Natalia: My new smartphone doesn't seem to work.\nKatie: Oh dear! Perhaps you should take it ___ and ask for a refund.",
        "options": ["up", "out", "away", "back"],
        "correct": "back"
    },
    {
        "type": "choose",
        "question": "Chris: I wish I could be with our cousins...\nAlison: Me too! By this time tomorrow they ___ on a Greek beach while we're revising for our history test.",
        "options": ["sunbathe", "will sunbathe", "will be sunbathing", "will have sunbathed"],
        "correct": "will be sunbathing"
    },
    {
        "type": "choose",
        "question": "Son: Are you OK, Mum? You don't seem very relaxed.\nMother: I just wish I ___ an aisle seat so that I could get up and walk around more easily.",
        "options": ["had chosen", "have chosen", "would choose", "should choose"],
        "correct": "had chosen"
    },
    {
        "type": "choose",
        "question": "Sophie: Have they finished interviewing for the manager's position yet?\nRalf: No, but they ___ all the candidates by next Friday.",
        "options": ["won't see", "would see", "haven't seen", "will have seen"],
        "correct": "will have seen"
    },
    {
        "type": "choose",
        "question": "Andrew: I picked up some of that cat food you wanted.\nPedro: Oh good. Once ___ to these new cat biscuits, they won't want to go back to the other stuff.",
        "options": ["we've switched", "we'll be switching", "we'll have switched", "we've been switched"],
        "correct": "we've switched"
    },
    {
        "type": "choose",
        "question": "Son: I had a bit of a stomach ache this morning.\nMother: Oh dear! Well, I did say you ___ eaten that chicken last night.",
        "options": ["wouldn't have", "couldn't have", "mustn't have", "shouldn't have"],
        "correct": "shouldn't have"
    }
]

full_test = [
    # Вопросы 1-6: Beginner
    {"level": "Beginner", "type": "choose", "question": "Emily: What do you do at the weekends, Yara?\nYara: My sister and I ___ going to the cinema.", "options": ["like", "like to", "want", "want to"], "correct": "like"},
    {"level": "Beginner", "type": "choose", "question": "Manager: Where's Mr Davidson?\nAssistant: Oh, he's ___ London today.", "options": ["in", "on", "to", "at"], "correct": "in"},
    {"level": "Beginner", "type": "choose", "question": "Amirah: Do you like cats?\nChris: No, but there ___ lots of other animals I like.", "options": ["is", "be", "are", "was"], "correct": "are"},
    {"level": "Beginner", "type": "choose", "question": "Andrew: Where ___ Alicia come from?\nMartin: I think she's from the United States.", "options": ["is", "do", "are", "does"], "correct": "does"},
    {"level": "Beginner", "type": "choose", "question": "Teacher: Tell me something about your parents, Lucas.\nStudent: My mother and father ___ both very tall.", "options": ["is", "isn't", "are", "aren't"], "correct": "are"},
    {"level": "Beginner", "type": "choose", "question": "Ayla: That's a nice table, Sophie! Is it new?\nSophie: Oh no, it's my ___ old dining table.", "options": ["mother", "mothers", "mother's", "mothers'"], "correct": "mother's"},
    
    # Вопросы 7-20: Elementary
    {"level": "Elementary", "type": "choose", "question": "Emma: What do you do after school?\nChloe: I see my friends. Do you visit people, too?\nEmma: No, I ___ go out.", "options": ["often", "never", "always", "sometimes"], "correct": "never"},
    {"level": "Elementary", "type": "choose", "question": "Alex: I'd like to make a cake ___ eggs have we got?\nAndrea: Three, I think. Let me check.", "options": ["How big", "How much", "How many", "How long"], "correct": "How many"},
    {"level": "Elementary", "type": "choose", "question": "Ifrah: Which bus goes to the hospital?\nAntonia: ___ the 236. It stops outside.", "options": ["Get", "Got", "Gets", "Getting"], "correct": "Get"},
    {"level": "Elementary", "type": "choose", "question": "Father: Are we ready to go?\nDaughter: No, Mum can't find ___ hat.", "options": ["its", "his", "her", "their"], "correct": "her"},
    {"level": "Elementary", "type": "choose", "question": "Shop Assistant: Can I help you?\nCustomer: Yes, I'd like to buy ___ trousers.", "options": ["a", "an", "this", "these"], "correct": "these"},
    {"level": "Elementary", "type": "choose", "question": "Mother: Where's that fish I bought? It was on the table.\nDaughter: Oh no! The cat ___ it.", "options": ["eat", "eats", "is eating", "are eating"], "correct": "is eating"},
    {"level": "Elementary", "type": "choose", "question": "Amanda: I like your new sofa.\nFahima: Thanks. It's ___ comfortable than the other one we had.", "options": ["too", "very", "much", "more"], "correct": "more"},
    {"level": "Elementary", "type": "choose", "question": "Alicia: I'm going to the supermarket. Do you want anything?\nPeter: Could you get ___ milk, please?", "options": ["a", "any", "some", "every"], "correct": "some"},
    {"level": "Elementary", "type": "choose", "question": "Karina: When do you want to play football?\nAniga: I ___ to play tomorrow, because I don't need to go to work.", "options": ["like", "likes", "liked", "'d like"], "correct": "'d like"},
    {"level": "Elementary", "type": "choose", "question": "Manisha: What did you do at the weekend?\nNicola: I ___ tennis with my friend on Saturday.", "options": ["play", "played", "plays", "playing"], "correct": "played"},
    {"level": "Elementary", "type": "choose", "question": "Wife: Have we got any cheese in the fridge?\nHusband: No, we haven't. I'm ___ buy some this afternoon.", "options": ["go", "go to", "going", "going to"], "correct": "going to"},
    {"level": "Elementary", "type": "choose", "question": "Laura: Where ___ you last Tuesday? I tried to phone you.\nBeatriz: Oh, I was visiting my grandmother. I didn't have my phone with me.", "options": ["were", "was", "are", "is"], "correct": "were"},
    {"level": "Elementary", "type": "choose", "question": "Miriam: Are you coming to my party on Tuesday?\nBrian: I'm really sorry, but I ___ to take my daughter to the airport.", "options": ["has", "had", "have", "having"], "correct": "have"},
    {"level": "Elementary", "type": "choose", "question": "Salf: Why do you like running?\nIsabella: Because it's ___ way to keep fit.", "options": ["best", "better", "the best", "the better"], "correct": "the best"},
    
    # Вопросы 21-34: Pre-Intermediate
    {"level": "Pre-Intermediate", "type": "choose", "question": "Anna: Have you lived here a long time?\nStefan: Yes, over 40 years. I know ___ of people in this town.", "options": ["any", "lots", "more", "most"], "correct": "lots"},
    {"level": "Pre-Intermediate", "type": "choose", "question": "Josef: Why didn't you come to the cinema last week?\nChloe: I wanted to but I couldn't. I ___ studying for that test we had on Monday.", "options": ["was", "were", "am", "been"], "correct": "was"},
    {"level": "Pre-Intermediate", "type": "choose", "question": "Anna: That bird's on the garden table again. I think it's hungry.\nJuliana: Yes, look! It ___ eat the bread we put there.", "options": ["is", "will", "goes to", "is going to"], "correct": "is going to"},
    {"level": "Pre-Intermediate", "type": "choose", "question": "Sophie: How long ___ married?\nYing Yue: Two years. I met my husband when I was working in New York.", "options": ["had you got", "did you get", "have you been", "are you being"], "correct": "have you been"},
    {"level": "Pre-Intermediate", "type": "choose", "question": "David: Have you ___ that new film yet?\nSusanna: No, I haven't. We could go on Thursday if you like?", "options": ["see", "saw", "seen", "seeing"], "correct": "seen"},
    {"level": "Pre-Intermediate", "type": "choose", "question": "Shop Assistant: Excuse me, please. Could I get past?\nCustomer: Oh, I'm sorry. I'm getting in the way, __ I?", "options": ["don't", "aren't", "can't", "haven't"], "correct": "aren't"},
    {"level": "Pre-Intermediate", "type": "choose", "question": "Wife: Advertising is a big business for musicians.\nHusband: Yes, musicians ___ a lot of money for writing short pieces of music.", "options": ["pay", "paid", "are paid", "are paying"], "correct": "are paid"},
    {"level": "Pre-Intermediate", "type": "choose", "question": "Son: Mum, I'd really like a guitar. Can I have one?\nMother: OK, but if we buy one you ___ have to practise playing it.", "options": ["will", "can", "could", "must"], "correct": "will"},
    {"level": "Pre-Intermediate", "type": "choose", "question": "Juliana: Do you like Brazilian coffee?\nMiriodere: No I don't, because it's ___ strong.", "options": ["too", "such", "much", "enough"], "correct": "too"},
    {"level": "Pre-Intermediate", "type": "choose", "question": "Matthew: Would you like anything from the shop?\nAlicia: Yes, I'd like one of ___ celebrity magazines, please.", "options": ["most recent", "more recent", "the most recent", "the more recent"], "correct": "the most recent"},
    {"level": "Pre-Intermediate", "type": "choose", "question": "Daughter: Mum, my computer is broken again. I really need a new one.\nMother: I ___ buy one if we had the money, but it's not possible right now.", "options": ["will", "may", "should", "would"], "correct": "would"},
    {"level": "Pre-Intermediate", "type": "choose", "question": "Mother: ___ you packed your suitcase yet? We're leaving early tomorrow morning.\nSon: I'll do it later. It won't take long.", "options": ["Did", "Have", "Will", "Are"], "correct": "Have"},
    {"level": "Pre-Intermediate", "type": "choose", "question": "Lucas: Do you play the piano, Natasha?\nNatasha: Well, I ___ play when I was younger, but I'm not sure I remember now.", "options": ["can", "can't", "could", "couldn't"], "correct": "could"},
    {"level": "Pre-Intermediate", "type": "choose", "question": "Martina: What did the doctor say about your stomach pains?\nPadma: He asked me what I ___ for the last two days.", "options": ["eat", "had eaten", "was eating", "would eat"], "correct": "had eaten"},
    
    # Вопросы 35-48: Intermediate
    {"level": "Intermediate", "type": "choose", "question": "Daughter: Everyone has arrived apart from Pamela.\nMother: Don't worry, she phoned me this morning and said she ___ be a bit late.", "options": ["can", "must", "should", "would"], "correct": "would"},
    {"level": "Intermediate", "type": "choose", "question": "Vincent: Did you see the weather forecast? It's going to be extremely hot this weekend.\nPauline: I know, I can't believe it! It ___ since Monday.", "options": ["rains", "has been raining", "is raining", "was raining"], "correct": "has been raining"},
    {"level": "Intermediate", "type": "choose", "question": "Ameena: What colour are you going to paint the living room?\nCharlotte: I ___ probably choose something bright, like yellow.", "options": ["will", "may", "can", "might"], "correct": "will"},
    {"level": "Intermediate", "type": "choose", "question": "Victor: I'd love to go back in history to see how people lived hundreds of years ago.\nSimon: Me too! If I ___ choose, I'd probably travel to ancient Rome.", "options": ["can", "will", "could", "would"], "correct": "could"},
    {"level": "Intermediate", "type": "choose", "question": "Stephen: The concert was fantastic yesterday. You ___ have come.\nYuuto: I know. I wanted to, but I had to work late.", "options": ["must", "could", "ought", "should"], "correct": "should"},
    {"level": "Intermediate", "type": "choose", "question": "Katie: Would you like to go sightseeing or to the beach this afternoon?\nMatthew: I don't mind, I'll let you decide.\nKatie: OK, let's go sightseeing, ___ we?", "options": ["should", "shall", "might", "would"], "correct": "shall"},
    {"level": "Intermediate", "type": "choose", "question": "Amanda: It said on the news that the president also owns all the national newspapers.\nAndrew: That ___ be right! I don't think that's true.", "options": ["must", "can't", "won't", "would"], "correct": "can't"},
    {"level": "Intermediate", "type": "choose", "question": "Assistant: That meeting was really difficult. What would you have done if you ___ in my position?\nManager: Oh, I think you managed it very well.", "options": ["are", "were", "had been", "would be"], "correct": "had been"},
    {"level": "Intermediate", "type": "choose", "question": "Natalia: My new smartphone doesn't seem to work.\nKatie: Oh dear! Perhaps you should take it ___ and ask for a refund.", "options": ["up", "out", "away", "back"], "correct": "back"},
    {"level": "Intermediate", "type": "choose", "question": "Chris: I wish I could be with our cousins ...\nAlison: Me too! By this time tomorrow they ___ on a Greek beach while we're revising for our history test.", "options": ["sunbathe", "will sunbathe", "will be sunbathing", "will have sunbathed"], "correct": "will be sunbathing"},
    {"level": "Intermediate", "type": "choose", "question": "Son: Are you OK, Mum? You don't seem very relaxed.\nMother: I just wish I ___ an aisle seat so that I could get up and walk around more easily.", "options": ["had chosen", "have chosen", "would choose", "should choose"], "correct": "had chosen"},
    {"level": "Intermediate", "type": "choose", "question": "Nicola: I love this picture, but won't it cost a fortune?\nVictor: No, it's just a copy. The original, ___ is a portrait of the artist's friend, sold for €4 million!", "options": ["whose", "which", "whom", "that"], "correct": "which"},
    {"level": "Intermediate", "type": "choose", "question": "Laura: I can't believe how talented this artist was.\nEmily: I know, it's amazing. ___ he was almost 90 when he did them, his paintings are beautiful.", "options": ["Since", "Besides", "Although", "Therefore"], "correct": "Although"},
    {"level": "Intermediate", "type": "choose", "question": "Andrea: I want to buy some new shoes for the winter.\nShan: Well, I ___ looking for a new pair of boots for weeks, but I can't find anything I like.", "options": ["am", "was", "had been", "have been"], "correct": "have been"},
    
    # Вопросы 49-62: Upper Intermediate
    {"level": "Upper Intermediate", "type": "choose", "question": "Client: I don't have much money – just enough to ___ .\nAccountant: Well, let me suggest a way of helping you save more.", "options": ["get by", "pay off", "do with", "make up"], "correct": "get by"},
    {"level": "Upper Intermediate", "type": "choose", "question": "Pablo: In April next year I ___ here for ten years exactly.\nAlison: Wow! It really doesn't seem that long.", "options": ["will live", "will be living", "am going to live", "will have been living"], "correct": "will have been living"},
    {"level": "Upper Intermediate", "type": "choose", "question": "Student: Is it true that it took Bell and Watson ages to invent the telephone?\nTeacher: Yes. When they finally succeeded, they ___ on it for about 30 years.", "options": ["must work", "had been working", "have worked", "would be working"], "correct": "had been working"},
    {"level": "Upper Intermediate", "type": "choose", "question": "Rachel: This would be a lovely place to sit on a dry day.\nNatasha: Yes, I know. I just wish the rain ___ .", "options": ["would stop", "has stopped", "will have stopped", "would be stopping"], "correct": "would stop"},
    {"level": "Upper Intermediate", "type": "choose", "question": "Student: What's today's lesson going to be about?\nTeacher: Today we're going to learn about a tribe ___ descendants live in Lima, the capital of Peru.", "options": ["who", "which", "whose", "whom"], "correct": "whose"},
    {"level": "Upper Intermediate", "type": "choose", "question": "Andrea: Did your town have a good market?\nKatie: Yes. When I was young we ___ there every Saturday looking for bargains.", "options": ["had gone", "would go", "were going", "had been going"], "correct": "would go"},
    {"level": "Upper Intermediate", "type": "choose", "question": "Daughter: Joanna has been really supportive. I'm so lucky to have her as a friend.\nMother: Yes. Just think – if you hadn't sat next to her in class at school, you ___ so close now.", "options": ["won't be", "wouldn't be", "wouldn't have been", "aren't"], "correct": "wouldn't be"},
    {"level": "Upper Intermediate", "type": "choose", "question": "David: Did you see the headline this evening?\nNicola: Yes – the Prime Minister was ___ to resign today.", "options": ["charged", "argued", "struggled", "forced"], "correct": "forced"},
    {"level": "Upper Intermediate", "type": "choose", "question": "Student: I'm concerned about the chemical test results I've just had from the river.\nProfessor: It ___ be a good idea to check the acid levels as well then.", "options": ["must", "should", "might", "ought"], "correct": "might"},
    {"level": "Upper Intermediate", "type": "choose", "question": "Aamir: They've just announced that our train has been delayed.\nLaura: That's annoying. We ___ have rushed to get here after all.", "options": ["needn't", "could", "should", "mustn't"], "correct": "needn't"},
    {"level": "Upper Intermediate", "type": "choose", "question": "Liam: So, your Dad's got a laptop!\nCian: Yes, I bought it for him last year – until then he ___ a typewriter!", "options": ["used", "has used", "has been using", "had been using"], "correct": "had been using"},
    {"level": "Upper Intermediate", "type": "choose", "question": "Isabella: The flight is fully booked, so I won't be able to go to Barbados next week.\nSafia: If you ___ the ticket sooner, you'd have found a seat.", "options": ["had booked", "were booking", "booked", "would have booked"], "correct": "had booked"},
    {"level": "Upper Intermediate", "type": "choose", "question": "Receptionist: You ___ taken a taxi to the hotel since you arrived so late.\nCustomer: It was OK, actually. There was a direct bus service from the airport.", "options": ["will have", "should have", "might have", "would have"], "correct": "should have"},
    {"level": "Upper Intermediate", "type": "choose", "question": "Sophie: Have they finished interviewing for the manager's position yet?\nRafi: No, but they ___ all the candidates by next Friday.", "options": ["won't see", "would see", "haven't seen", "will have seen"], "correct": "will have seen"},
    
    # Вопросы 63-70: Advanced
    {"level": "Advanced", "type": "choose", "question": "Athlete: ___ hard I try, I can't run any faster.\nCoach: You've improved a lot. I wouldn't worry about it.", "options": ["Though", "Whereas", "However", "Considering"], "correct": "However"},
    {"level": "Advanced", "type": "choose", "question": "Laura: That's a really beautiful painting. The colours are so vivid.\nJeremy: Yes, it's amazing to think it was lost for years and ___ .", "options": ["must be restored", "had to be restored", "has been restoring", "would be restoring"], "correct": "had to be restored"},
    {"level": "Advanced", "type": "choose", "question": "Charlotte: I saw the photos from the film festival. Was that you with the actor from The Hobbit?\nNiall: Yes, it was! ___ did I imagine I would ever actually meet him.", "options": ["Not", "Much", "Hardly", "Little"], "correct": "Little"},
    {"level": "Advanced", "type": "choose", "question": "Pauline: I hear you got soaked on the golf course this morning.\nChris: Yes. I wish I ___ listened to the weather forecast.", "options": ["had", "have", "would have", "should have"], "correct": "had"},
    {"level": "Advanced", "type": "choose", "question": "Laura: How was the meeting?\nRicardo: It finished late because Victor didn't arrive until 5 pm. He told me he ___ been given the wrong directions.", "options": ["has", "had", "should have", "would have"], "correct": "had"},
    {"level": "Advanced", "type": "choose", "question": "Andrew: I picked up some of that cat food you wanted.\nPedro: Oh good. Once ___ to these new cat biscuits, they won't want to go back to the other stuff.", "options": ["we've switched", "we'll be switching", "we'll have switched", "we've been switched"], "correct": "we've switched"},
    {"level": "Advanced", "type": "choose", "question": "Antonia: Has your son done well in his exams?\nPhillip: Yes. Only once ___ he wasn't sufficiently prepared, but he can take that one again.", "options": ["he found", "he has found", "did he find", "could he find"], "correct": "did he find"},
    {"level": "Advanced", "type": "choose", "question": "Son: I had a bit of a stomach ache this morning.\nMother: Oh dear! Well, I did say you ___ eaten that chicken last night.", "options": ["wouldn't have", "couldn't have", "mustn't have", "shouldn't have"], "correct": "shouldn't have"}
]

def get_test_by_mode(mode):
    return simple_test if mode == "simple" else full_test

def compute_level_by_score(score, total, test_type):
    if test_type == "simple":
        # Для простого теста из 12 вопросов
        if score <= 1:
            return "A1", "Начинай с базовой грамматики."
        elif score <= 4:
            return "A2", "Пора расширять словарный запас."
        elif score <= 7:
            return "B1", "Средний уровень — продолжай практиковаться."
        elif score <= 10:
            return "B2", "Ты уверенно используешь язык."
        else:
            return "C1", "Отлично! Свободное владение."
    else:
        # Для полного теста из 70 вопросов по системе Macmillan
        if score <= 6:
            return "Beginner", "Language Hub Beginner - Начинающий уровень"
        elif score <= 20:
            return "Elementary", "Language Hub Elementary - Элементарный уровень"
        elif score <= 34:
            return "Pre-Intermediate", "Language Hub Pre-Intermediate - Ниже среднего"
        elif score <= 48:
            return "Intermediate", "Language Hub Intermediate - Средний уровень"
        elif score <= 62:
            return "Upper Intermediate", "Language Hub Upper Intermediate - Выше среднего"
        else:
            return "Advanced", "Language Hub Advanced - Продвинутый уровень"

def make_result_record(user_id, score, total, test_type):
    level, advice = compute_level_by_score(score, total, test_type)
    note = "Уровни языка приведены в соответствии с CEFR (Common European Framework of Reference for Languages) — общеевропейская шкала оценки языковых навыков. Тест не является полноценной и точной диагностикой уровня языка, он показывает приблизительный уровень"
    
    return {
        "score": score,
        "total": total,
        "level": level,
        "advice": advice,
        "note": note,
        "date": datetime.utcnow().isoformat(),
        "test_type": test_type
    }
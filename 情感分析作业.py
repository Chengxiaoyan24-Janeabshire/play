# -*- coding: utf-8 -*-
"""
Created on Tue Nov 18 17:00:42 2025

@author: kelly
"""
import nltk
import pandas as pd
import jieba

df = pd.read_excel(r"F:\python语言数据\第11课时 基于情感分析的文本分类\情感分析工具\大中文用这个 连理工大学_情感词汇本体\大连理工大学_情感词汇本体\情感词汇本体.xlsx")
dictionary = list(zip(list(df['词语']), list(df['情感分类']), list(df['强度']), list(df['极性'])))

def _polarity_to_int(v):
    # Try to coerce common representations into -1/0/1
    try:
        iv = int(v)
        # Some lexicons use 1 for positive and 2 for negative — normalize 2 => -1
        if iv == 2:
            return -1
        if iv > 0:
            return 1
        if iv < 0:
            return -1
        return 0
    except Exception:
        s = str(v).strip().lower()
        if s in {'正面','正向','积极','正','pos','positive','1'}:
            return 1
        if s in {'负面','负向','消极','负','neg','negative','-1','2'}:
            return -1
        return 0

dictionary1 = {w: _polarity_to_int(v) for w, v in zip(list(df['词语']), list(df['极性']))}




###1）用snownlp对文本进行正面和负面的分类

#读取文件并分句
text = open(r"F:\python语言数据\第11课时 基于情感分析的文本分类\201212_Duty Roster.txt").read()
paraList = text.split('\n')
import re
def cut_sent(para):
    # 按标点拆分，但不会产生单独标点的句子
    parts = re.split(r'([。！？!?……]+)', para)
    sents = []
    for i in range(0, len(parts)-1, 2):
        sents.append(parts[i] + parts[i+1])
    return [s.strip() for s in sents if s.strip()]
sentsList = []
for para in paraList:
    sents = cut_sent(para)
    sentsList += sents
sentsList = [s.strip() for s in sentsList if s.strip()]
#len(sentsList)

#分类
from snownlp import SnowNLP
polarNote = []
for line in sentsList:
    sentLine = SnowNLP(line)
    polarNote.append(sentLine.sentiments)
combine = list(zip(polarNote, sentsList))
Positive = []
Negative = []
Neutral = []
L = len(combine)
for i in range(L):
    if combine[i][0] > 0.55:
        Positive.append(combine[i])#不能用+=，因为会吧tuple打散为str元素
    elif combine[i][0] < 0.45: Negative.append(combine[i])
    else: Neutral.append(combine[i])
Positive.sort()
Negative.sort()
Neutral.sort()

##结果发现分类效果不理想

###情感词典验证上述分类结果
def score(sent):
    # Use jieba for Chinese tokenization (nltk.word_tokenize is for English)
    # Add optional debug printing to help diagnose why tokens are not matched.
    def _score(sent, debug=False):
        sc = 0
        # remove stray whitespace
        s = re.sub(r"\s+", "", str(sent))
        tokens = jieba.lcut(s)
        matched = []
        for t in tokens:
            t = t.strip()
            if not t:
                continue
            if t in dictionary1:
                val = dictionary1[t]
                sc += val
                matched.append((t, val))
        if debug:
            print("[score debug] sent:", sent)
            print("[score debug] tokens:", tokens)
            print("[score debug] matched:", matched)
            print("[score debug] total score:", sc)
        if sc > 0:
            return "positive"
        if sc < 0:
            return "negative"
        return "neutral"

    # default behavior (no debug)
    return _score(sent, debug=False)
       
L1 = len(Positive)
L2 = len(Negative)
L3 = len(Neutral)
for i in range(L1):
    Positive[i]=(Positive[i][0],score(Positive[i][1]),Positive[i][1])
  













##################################################
    

###读取所有txt文件
import os
path = r'D:\python test\2_eng'
files = os.listdir(path)
textList = []
for file in files:
    f = open(path + '/' + file, encoding = 'utf-8')
    text = f.read()
    f.close()
    textList.append(text)
textList[1]
len(textList)    








def cut_sent(para):
    para = re.sub('([。！？\?])([^”’])', r"\1\n\2", para) 
    para = re.sub('(\.{6})([^”’])', r"\1\n\2", para)
    para = re.sub('(\…{2})([^”’])', r"\1\n\2", para)
    para = re.sub('([。！？\?][”’])([^，。！？\?])', r'\1\n\2', para)
    para = para.rstrip()
    return para.split("\n") 












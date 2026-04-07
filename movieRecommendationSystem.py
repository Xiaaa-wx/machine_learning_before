import pandas as pd

# 读取数据，并存储在变量df中
path = r"E:\projects\code\pythonCodes\machine_learning_before\movie_score.csv"
df = pd.read_csv(r"E:\projects\code\pythonCodes\machine_learning_before\movie_score.csv")

""" 
1、用pivot_table()构建数据透视表
2、设置index为"电影ID", columns为"用户ID"，values为"评分"
3、将结果赋值给scores 
"""
scores = df.pivot_table(index="电影ID", columns="用户ID", values="评分")

#  用corr()计算不同用户间的皮尔逊相关系数，并赋值给corrMatrix
corrMatrix = scores.corr(method="pearson")

#  定义一个空列表NullList，用于存放推荐电影数据
NullList = []

#  使用for循环，依次遍历每个用户的用户ID
for user in scores.columns:
    # 获取user与其他用户之间的皮尔逊相关系数
    userCorr = corrMatrix[user].drop(index=user)

    # 获取最大值对应的索引，并赋值给变量MaxuserCorrindex
    MaxuserCorrindex = userCorr.idxmax()

    # 获取相似用户的电影评分数据，赋值给Moviescores
    Moviescores = scores[MaxuserCorrindex]

    # 获取相似用户评分大于4的电影，重新赋值给Moviescores
    Moviescores = Moviescores[Moviescores.values > 4]

    # 获取目标用户评分过的电影数据，赋值给targetuser_scores
    targetuser_scores = scores[user].dropna()

    # 获取相似用户评分大于4的电影编号，即Moviescores的索引，并赋值给targetUser_MovieID
    targetUser_MovieID = Moviescores.index

    # 获取目标用户评分过的电影编号，即targetuser_scores的索引，并赋值给userscoreID
    userscoreID = targetuser_scores.index

    # 筛选当前用户未评分过的电影编号，并赋值给变量MovieID
    MovieID = targetUser_MovieID[~targetUser_MovieID.isin(userscoreID)]

    # 获取可推荐电影的编号
    MovieID = MovieID.values

    # 使用append()函数，将当前用户的可推荐电影编号添加到列表NullList中
    NullList.append(MovieID)
"""  
1、创建一个字典
2、将"用户ID"和"电影编号推荐列表"依次作为该字典的键
3、将数据透视表的列索引(columns)和电影编号推荐列表(NullList)依次作为该字典的值
4、将结果赋值给resultDict    
"""
resultDict = {"用户ID": scores.columns, "推荐电影编号列表": NullList}

# 使用pd.DataFrame()函数，传入字典作为必选参数，赋值给List
List = pd.DataFrame(resultDict)

# 将List输出
print(f"每个用户推荐的电影编号列表为：\n{List}")

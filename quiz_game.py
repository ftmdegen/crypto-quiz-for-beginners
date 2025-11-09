print('Welcome to holar quiz game')

game = input('Do you want to play my game?')
if game.lower() != 'yes':
    quit()


print('Let us begin!')
score = 0

#question 1
question = input('what is the name of coinbase CEO?')
if question.lower() == 'brian armstrong':
    print('Correct!')
    score += 1
else:
    print('InCorrect!')


question = input('What is the full meaning of p2p?')
if question.lower() != 'peer to peer':
    print('Incorrect')
else:
    print('Correct')
    score += 1

question = input('What is the abbreviated name of binance founder?')
if question.lower() != 'cz':
    print('Incorrect')
else:
    print ('Correct')
    score += 1

#show final score
print(f'Holla! you got {score} out of 3 questions')
print (f'your score: {score}/3')

#rating
if score == 3:
    print('Great Job!')
elif score == 2:
    print('welldone!')
else:
    print('Keep learning!')

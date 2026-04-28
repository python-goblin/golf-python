import random

def clear_screen():
    print("\033[H\033[2J", end="")
    print("\033[H\033[3J", end="")
    print("\033c", end="")

remainingHoles = 18
currentHoleRange = 0
shotDistance = 0

currentScore = 0
shotCount = 0
par = 0

class club:
    def __init__(self):
        self.range = range

statStrength = 1
maxStrength = 10

statAccuracy = 1
maxAccuracy = 10

statPoints = 0

days = 7
# currentHoleRange = currentHoleRange - shotDistance


def playShot():
    global currentHoleRange, shotCount, shotDistance, range
    print ('Distance Remaining - ' + str(currentHoleRange) + ' Total shots - ' + str(shotCount))
    print ('Your club choice is ' + str(club) + ', which has a max range of ' + str(range) + ' yards.')
    print ('Please choose between 1 - 10 to decide your power level, 10 being 100%')
    print ('Please input your choice')
    print ('1) 10% power - ' + str(round(range/10*1)) + ' 2) 20% power - ' + str(round(range/10*2)))
    print ('3) 30% power - ' + str(round(range/10*3)) + ' 4) 40% power - ' + str(round(range/10*4)))
    print ('5) 50% power - ' + str(round(range/10*5)) + ' 6) 60% power - ' + str(round(range/10*6)))
    print ('7) 70% power - ' + str(round(range/10*7)) + ' 8) 80% power - ' + str(round(range/10*8)))
    print ('9) 90% power - ' + str(round(range/10*9))+ ' 10) 100% power - ' + str(round(range/10*10)))
    choice = int(input())
    
    shotCount = shotCount + 1
    shotDistance = round(range/10 * choice)
    currentHoleRange = currentHoleRange - shotDistance
    clear_screen()
    print ('You fired off a shot for a total of ' + str(shotDistance) + ' yards.')
    playGolf()


def playGolf():
    global currentHoleRange, statStrength, shotCount, range, currentScore, club

    while currentHoleRange > 1:
        if currentHoleRange < 15:
            club = 'Putter'
            range = (20 + ((statStrength * 2)))
            playShot()
        elif currentHoleRange < 55:
            club = 'Wedge'
            range = (60 + ((statStrength * 2)))
            playShot()    
        elif currentHoleRange < 205:
            club = 'Iron'
            range = (160 + ((statStrength * 2)))
            playShot()
        elif currentHoleRange < 235:
            club = 'Wood'
            range = (180 + ((statStrength * 2)))
            playShot()
        else:
            if shotCount == 0:
                club = 'Driver'
                range = (210 + ((statStrength * 2)))
                playShot()
            else:
                club = 'Wood'
                range = (180 + ((statStrength * 2)))
                playShot()
    else:
        currentScore = shotCount - par
        print ('You have succesfully potted the ball for a total shots of ' + str(shotCount) + ' bringing you to ' + str(currentScore) +' par.')








def createHole():
    global par, currentHoleRange, remainingHoles
    remainingHoles = remainingHoles - 1
    par = (random.randrange(3, 6))
    if par == 3:
        currentHoleRange = (random.randrange(180, 250))
    elif par == 4:
        currentHoleRange = (random.randrange(251, 470))
    elif par == 5:
        currentHoleRange = (random.randrange(471, 690))
    print('Current hole is a par ' + str(par) + ' hole with a max range of ' + str(currentHoleRange) + ' yards.' )
    playGolf()            


    
    




def Course():
    if remainingHoles > 0:
        createHole()
    else:
        exit


Course()
"""
Task 9 – Club Memberships:
Given a list of (student, club) tuples (a tuple may repeat), use sets to print, each as a sorted list:
1. the distinct clubs
2. the students in both "Chess" and "Music"
3. the students in "Chess" or "Music" but not both
4. the students who are in neither "Chess" nor "Music"

Expected output:
Clubs: ['Chess', 'Drama', 'Music']
Both: ['Ada']
Exactly one: ['Ali', 'Ece', 'Mert']
Neither: ['Can']
"""

def club_report(records):
    # TODO: write your solution here
    names = set()
    subjects = set()
    chess = set()
    music = set()
    for record in records:
        name,subject = record
        names.add(name)
        subjects.add(subject)
        if subject == "Chess":
            chess.add(name)
        elif subject == "Music":
            music.add(name)
    
    print("Clubs:",sorted(subjects))
    print("Both:",sorted(chess & music))
    print("Exactly one:",sorted(chess ^ music))
    print("Neither:",sorted(names -(chess | music)))
    


club_report([("Ada", "Chess"), ("Mert", "Music"), ("Ada", "Music"), ("Ece", "Chess"),
             ("Mert", "Music"), ("Can", "Drama"), ("Ali", "Drama"), ("Ali", "Chess")])

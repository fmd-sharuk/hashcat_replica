#!/usr/bin/env python3
"""Generate wordlists for hashcrack-website."""

# Start with top1000
with open('wordlists/top1000.txt', 'r') as f:
    top1000 = [line.strip() for line in f if line.strip()]

entries = list(top1000)

# Names - male
male_names = ['john','james','robert','michael','william','david','richard','joseph','thomas','charles',
    'christopher','daniel','matthew','anthony','mark','donald','steven','paul','andrew','kenneth',
    'george','joshua','kevin','brian','edward','ronald','timothy','jason','jeffrey','ryan',
    'jacob','gary','nicholas','eric','jonathan','stephen','larry','justin','scott','brandon',
    'benjamin','samuel','raymond','gregory','frank','alexander','patrick','jack','dennis','jerry',
    'tyler','aaron','jose','adam','henry','nathan','douglas','zachary','peter','kyle',
    'walter','ethan','jeremy','harold','terry','sean','austin','christian','arthur','noah',
    'lawrence','jesse','joe','bryan','billy','jordan','albert','dylan','bruce','willie',
    'gabriel','alan','juan','wayne','elijah','roy','ralph','randy','eugene','vincent',
    'russell','louis','philip','bobby','johnny','bradley','travis','clarence','carl','howard',
    'carlos','ernest','phillip','craig','liam','mason','logan','lucas','oliver','aiden',
    'jayden','sebastian','caleb','owen','evan','brayden','colton','cameron','dominic','brody',
    'parker','grayson','ian','chase','xavier','easton','miles','sawyer','declan','weston',
    'micah','ryder','leo','silas','bryce','cole','luca','asher','corbin','jeremiah',
    'axel','maverick','hayden','hudson','emmett','elias','damian','derek','jake','braxton']

# Names - female
female_names = ['mary','patricia','jennifer','linda','barbara','elizabeth','susan','jessica','sarah','karen',
    'lisa','nancy','betty','margaret','sandra','ashley','dorothy','kimberly','emily','donna',
    'michelle','carol','amanda','melissa','deborah','stephanie','rebecca','sharon','laura','cynthia',
    'kathleen','amy','angela','shirley','anna','brenda','pamela','emma','nicole','helen',
    'samantha','katherine','christine','debra','rachel','carolyn','janet','catherine','heather','diane',
    'julie','joyce','victoria','kelly','christina','joan','evelyn','lauren','judith','olivia',
    'cheryl','megan','alice','ann','jean','danielle','madison','brittany','diana','abigail',
    'julia','amber','gloria','hannah','theresa','denise','marilyn','beverly','natalie','sophia',
    'rose','alexis','kayla','charlotte','virginia','ruth','grace','haley','tiffany','crystal',
    'brianna','natasha','vanessa','veronica','jacqueline','valerie','jasmine','autumn','faith','destiny',
    'sierra','savannah','shelby','alexia','cassandra','miranda','morgan','taylor','jordan1','riley',
    'peyton','avery','mackenzie','brooke','paige','skylar','hailey','alyssa','leah','allison']

# Keyboard patterns
keyboard = ['qwerty','qwertyuiop','asdfghjkl','zxcvbnm','qweasdzxc','qazxswedc',
    '1qaz2wsx','qweasd','asdzxc','zxcasd','qweqwe','asdasd','zxczxc',
    'qwerty1','qwerty12','qwerty123','qwerty1234','qwerty12345','qwerty123456',
    '1234qwer','qwer1234','asdf1234','1234asdf','zxcv1234','1234zxcv',
    'qazwsx','qazwsxedc','wsxedc','rfvtgb','yhnujm','edcrfv',
    'tgbyhn','ujmikl','ikljnm','plokij','mnbvcxz','lkjhgfdsa',
    'poiuytrewq','0987654321','9876543210','mnbvcx','vcxzaq','rewqas',
    'trewq','yuiop','hjkl','bnm','vbn','cvb','xcv','asd','wer',
    'ert','rty','tyu','yui','uio','iop','sdf','dfg','fgh','ghj','hjk','jkl',
    'qwerty2','qwerty3','qwerty4','qwerty5','qwerty6','qwerty7','qwerty8','qwerty9','qwerty0',
    'asdfgh1','asdfgh2','asdfgh3','asdfgh4','asdfgh5','asdfgh6','asdfgh7','asdfgh8','asdfgh9',
    'zxcvbn1','zxcvbn2','zxcvbn3','zxcvbn4','zxcvbn5','zxcvbn6','zxcvbn7','zxcvbn8','zxcvbn9',
    '1qazxsw2','2wsxzaq1','3edcxsw2','4rfvcde3','5tgbvfr4','6yhnbgt5','7ujmnhy6','8ikjnhu7',
    'qwerty!','qwerty@','qwerty#','asdfgh!','asdfgh@','asdfgh#',
    'zxcvbn!','zxcvbn@','zxcvbn#','qweasdzxc1','qazxswedc1',
    '1q2w3e4r5t','1q2w3e4r','q1w2e3r4','q1w2e3r4t5','1a2s3d4f','a1s2d3f4',
    'z1x2c3v4','1z2x3c4v','q2w3e4r5','1q2w3e','q1w2e3','a1s2d3','z1x2c3']

# Leet speak
leet = ['p@ssword','p@ssw0rd','passw0rd','p4ssword','p4ssw0rd','pa55word','pa55w0rd',
    'l3tm3in','@dmin','adm1n','r00t','t00r',
    's3cr3t','s3cur3','s3cur1ty','secur1ty','s3curity',
    'h@cker','h4cker','hack3r','h4ck3r',
    'm@ster','m4ster','mast3r','m4st3r',
    'dr@gon','dr4gon','drag0n','dr4g0n',
    'w3lcome','welc0me','w3lc0me',
    'sunsh1ne','pr1ncess','pr!ncess','princ3ss',
    'sh@dow','sh4dow','shad0w','sh4d0w',
    'sup3rman','sup3rm4n','superm4n',
    'm1chael','m!chael','micha3l',
    'f00tball','f0otball','s0ccer','socc3r',
    'b@tman','b4tman','batm4n',
    'tru5tno1','trustn01',
    '1loveyou','ilov3you','il0veyou',
    'abc!23','@bc123','4bc123',
    'passw@rd','p@ssward','passward',
    'adm!n','r00t123','r00tpass',
    'p@ss123','p@ss1234','p@ssw0rd1',
    'passw0rd1','passw0rd12','passw0rd123','passw0rd1234',
    'p4ssw0rd1','p4ssw0rd12','p4ssw0rd123',
    'pa55w0rd1','pa55w0rd12','pa55w0rd123',
    'qw3rty','qw3rty1','qw3rty12','qw3rty123',
    'P@ssword1','P@ssw0rd1','P@55word1','P@55w0rd1',
    'Admin123','Admin1234','Admin12345','Admin@123',
    'Root123','Root1234','Root@123',
    'Test123','Test1234','Test@123',
    'User123','User1234','User@123',
    'Login123','Login1234','Login@123',
    'Welcome1','Welcome12','Welcome123','Welcome1234',
    'Password1','Password12','Password123','Password1234',
    'Secret1','Secret12','Secret123','Secret1234',
    'Master1','Master12','Master123','Master1234',
    'Dragon1','Dragon12','Dragon123','Dragon1234',
    'Shadow1','Shadow12','Shadow123','Shadow1234',
    'Monkey1','Monkey12','Monkey123','Monkey1234',
    'Sunshine1','Sunshine12','Sunshine123',
    'Princess1','Princess12','Princess123',
    'Superman1','Superman12','Superman123',
    'Batman1','Batman12','Batman123',
    'Football1','Football12','Football123',
    'Baseball1','Baseball12','Baseball123',
    'Soccer1','Soccer12','Soccer123',
    'Michael1','Michael12','Michael123',
    'Iloveyou1','Iloveyou12','Iloveyou123']

# Common words
common_words = ['sunshine','rainbow','butterfly','flower','garden','paradise','heaven','angel',
    'devil','demon','ghost','spirit','magic','wizard','phoenix',
    'tiger','lion','wolf','bear','eagle','falcon','hawk','cobra',
    'viper','panther','jaguar','leopard','cheetah','buffalo','mustang','stallion',
    'ranger','hunter','sniper','warrior','knight','samurai','ninja','pirate',
    'viking','spartan','gladiator','centurion','mercenary','assassin','bounty','outlaw',
    'bandit','rogue','thief','robber','burglar','criminal','gangster','mobster',
    'mafia','cartel','syndicate','underground','hacker','cracker','coder','programmer',
    'developer','engineer','architect','designer','artist','musician','singer','dancer',
    'actor','director','producer','writer','author','poet','painter','sculptor',
    'photographer','filmmaker','journalist','reporter','editor','publisher','teacher','professor',
    'doctor','nurse','lawyer','judge','police','soldier','pilot','sailor',
    'captain','general','admiral','commander','president','king','queen','prince',
    'princess','duke','earl','baron','lord','butler','maid','chef',
    'cook','baker','farmer','fisher','miner','builder','carpenter','plumber',
    'electrician','mechanic','driver','rider','runner','swimmer','climber','jumper',
    'fighter','boxer','wrestler','gymnast','athlete','champion','winner','loser',
    'player','gamer','streamer','youtuber','blogger','vlogger','influencer','celebrity',
    'hero','villain','sidekick','mentor','student','pupil','apprentice','intern',
    'volunteer','activist','rebel','revolutionary','patriot','freedom','liberty','justice',
    'equality','democracy','republic','monarchy','anarchy','capitalism','socialism','communism',
    'spirituality','meditation','yoga','prayer','worship','church','temple','mosque',
    'synagogue','cathedral','chapel','shrine','altar','bible','quran','torah',
    'computer','laptop','desktop','tablet','smartphone','phone','mobile','device',
    'keyboard','mouse','monitor','screen','display','printer','scanner','camera',
    'microphone','speaker','headphone','earphone','webcam','router','modem','switch',
    'server','database','network','internet','wifi','bluetooth','software','hardware',
    'firmware','windows','linux','macos','android','ios','ubuntu','debian',
    'fedora','centos','redhat','python','java','javascript','typescript','csharp',
    'cplusplus','ruby','php','swift','kotlin','rust','golang','scala',
    'haskell','html','css','sql','nosql','mongodb','postgresql','mysql',
    'sqlite','redis','elasticsearch','kafka','rabbitmq','docker','kubernetes','terraform',
    'ansible','git','github','gitlab','bitbucket','jira','confluence','slack',
    'teams','zoom','skype','discord','telegram','whatsapp','signal','viber',
    'facebook','twitter','instagram','linkedin','youtube','tiktok','snapchat','pinterest',
    'google','amazon','microsoft','apple','netflix','spotify','uber','airbnb',
    'tesla','spacex','nasa','cia','fbi','nsa',
    'america','england','france','germany','italy','spain','russia','china',
    'japan','korea','india','brazil','canada','australia','mexico','argentina',
    'newyork','london','paris','berlin','rome','madrid','moscow','beijing',
    'tokyo','seoul','mumbai','delhi','sydney','toronto','chicago','losangeles',
    'houston','phoenix','philadelphia','sanantonio','sandiego','dallas','sanjose','austin',
    'jacksonville','fortworth','columbus','charlotte','sanfrancisco','indianapolis','seattle','denver',
    'washington','nashville','boston','portland','lasvegas','memphis','louisville','baltimore',
    'milwaukee','albuquerque','tucson','fresno','sacramento','mesa','atlanta','omaha',
    'raleigh','miami','virginia','oakland','minneapolis','tulsa','tampa','arlington',
    'neworleans','wichita','cleveland','bakersfield','aurora','anaheim',
    'love','hate','fire','water','earth','wind','storm','thunder',
    'lightning','ocean','river','mountain','forest','desert','jungle','valley',
    'island','castle','kingdom','empire','sword','shield','armor','lance',
    'arrow','bow','gun','rifle','pistol','bullet','bomb','rocket',
    'missile','tank','plane','ship','boat','car','truck','bike',
    'speed','race','turbo','nitro','boost','flash','spark','blaze',
    'flame','smoke','ash','dust','stone','rock','metal','iron',
    'steel','gold','silver','bronze','copper','diamond','ruby','emerald',
    'sapphire','crystal','glass','wood','paper','plastic','rubber','leather',
    'silk','cotton','wool','linen','velvet','satin','nylon','denim',
    'cedar','oak','pine','maple','birch','willow','cherry','apple',
    'orange','banana','grape','lemon','lime','mango','peach','plum',
    'pear','melon','berry','strawberry','blueberry','raspberry','blackberry','cranberry',
    'pineapple','coconut','avocado','tomato','potato','onion','garlic','pepper',
    'ginger','cinnamon','vanilla','chocolate','caramel','coffee','tea','milk',
    'juice','soda','beer','wine','vodka','whiskey','rum','gin',
    'tequila','brandy','champagne','bourbon','scotch','martini','mojito','margarita',
    'sunrise','sunset','midnight','morning','evening','twilight','dawn','dusk',
    'noon','night','spring','summer','autumn','winter',
    'january','february','march','april','june','july','august',
    'september','october','november','december',
    'monday','tuesday','wednesday','thursday','friday','saturday','sunday']

# Year-based passwords
year_passwords = []
for y in range(1970, 2026):
    year_passwords.extend([f'pass{y}', f'password{y}', f'{y}pass', f'{y}password', f'admin{y}'])

# Number combos
num_combos = []
for n in range(1, 100):
    num_combos.extend([f'pass{n}', f'{n}pass', f'abc{n}', f'{n}abc', f'qwe{n}', f'asd{n}', f'zxc{n}'])

# Special name combos
special = []
for name in ['john','mike','sarah','david','james','robert','mary','jennifer','linda','barbara',
             'chris','alex','jessica','ashley','emily','daniel','matthew','andrew','ryan','kevin']:
    for n in range(1, 10):
        special.append(f'{name}{n}')
    for y in range(1985, 2005):
        special.append(f'{name}{y}')
    special.extend([f'{name}123', f'{name}1234', f'{name}12345', f'{name}!'])

# Combine all
all_entries = entries + male_names + female_names + keyboard + leet + common_words + year_passwords + num_combos + special

# Deduplicate preserving order
seen = set()
unique = []
for e in all_entries:
    if e not in seen:
        seen.add(e)
        unique.append(e)

with open('wordlists/extended.txt', 'w') as f:
    f.write('\n'.join(unique) + '\n')

print(f'Total unique entries: {len(unique)}')

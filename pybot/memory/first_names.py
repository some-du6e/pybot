"""Common first names, lowercase, for telling "hey im jake" (a name) from "i am tired" (not one)
when the user types without capitals. pybot/memory/user_facts.py accepts a capitalized word it
does not know too ("I'm Siobhan"), unless it is in NOT_NAMES.

WORDLIKE names are also everyday words ("I'm frank with you", "I'm happy"): they count as a
name only when capitalized, or after "my name is" / "call me".
"""

NAMES = frozenset("""
aaron abby abdul abigail abraham ada adam adele adrian adriana ahmed aiden aisha alan alana albert alberto
alec alejandro alex alexa alexander alexandra alexis alfie alfred ali alice alicia alina alisha alison allison
alyssa amanda amara amelia amir amit amy ana anastasia andre andrea andreas andres andrew andy angela angelica
angelina angie anika anita ann anna annabelle anne annie anthony antonio anya archie aria ariana arjun arthur
arturo asha ashley ashton aubrey audrey austin ava avery axel ayesha barbara beatrice becky bella ben benjamin
bernard beth bethany betty bianca blake bob bobby bonnie brad bradley brandon brenda brendan brett brian
brianna bridget brittany brooke bruce bruno bryan caitlin caleb callum calvin camila cameron camille carl carla
carlos carmen carol caroline carrie carter casey cassandra catherine cathy cecilia celeste celine chad chandra
charlie charles charlotte chase chelsea cheryl chloe chris christina christine christopher cindy claire clara
claudia clayton cody colin connor conor craig cristina crystal cynthia daisy dakota dale damian dan dana daniel
daniela danielle danny darius darren dave david dean deborah debra deepak denise dennis derek devin diana diane
diego dimitri dominic don donald donna dora doris dorothy dylan eddie edgar edith eduardo edward eileen elaine
eleanor elena eli elias elijah elisa elise eliza elizabeth ella ellen ellie elliot eloise emilia emily emma
enrique eric erica erik erin ernest esther ethan eugene eva evan evelyn ezra fatima felix fernando fiona
francesca francesco francisco frankie freddie frederick freya gabriel gabriela gabriella gareth gary gavin
gemma george georgia gerald gianna gina giovanni giulia gloria gordon greg gregory gwen hailey haley hamza
hannah hans harold harper harriet harry harvey hassan hayden heather hector heidi helen helena henry hugo
hussein ian ibrahim igor imogen ingrid irene iris isaac isabel isabella isabelle isaiah ivan ivy jackie jacob
jacqueline jade jake james jamie jan jane janet janice jared jasmine jason javier jay jayden jean jeff jeffrey
jenna jennifer jenny jeremy jerome jerry jesse jessica jessie jim jimmy joan joanna joanne joe joel joey
johanna john johnny jon jonah jonathan jordan jorge jose joseph josephine josh joshua joyce juan judith judy
julia julian juliana julie juliet julio justin kai kaitlyn karen karim karina karl kate katelyn katherine
kathleen kathryn kathy katie katrina kayla keith kelly kelsey ken kendra kenneth kenny kevin khalid kim kimberly
kira kirsten kristen kristina kyle laila lana lara larry laura lauren layla leah lena leo leon leonardo leslie
levi liam lila lily linda lindsay lindsey lisa liz liza lizzie logan lois lorenzo louis louise lucas lucia
lucy luis luisa luka luke luna lydia lynn mabel madeleine madison maggie malcolm manuel marco marcus margaret
maria mariam marian marie marina mario marisa marissa marta martha martin mary mason mateo matilda matt
matthew maureen maya megan meghan melanie melissa mia michael michaela michelle miguel mike mila miles milo
mina miranda miriam mohamed mohammad mohammed molly monica morgan muhammad nadia nancy naomi natalie natasha
nathan nathaniel neil nelson nicholas nick nicky nicola nicole nikhil nina noah noel nora norman olga oliver
olivia omar oscar owen pablo paige pamela paolo patricia patrick paul paula pedro penelope peter phil philip
phoebe pierre piper priya rachel rafael rahul raj rajesh ramon randy raphael raquel ravi rebecca reggie renee
ricardo richard rick ricky riley rita rob robert roberta roberto robin rodrigo roger roman ronald ronnie rory
rosa rosie ross roy ruby russell ruth ryan sabrina sadie sally salma sam samantha samir samuel sandra sanjay
sara sarah sasha saul scarlett scott sean sebastian selena serena sergio seth shane shannon sharon shawn sheila
shelby sheldon shirley sienna simon simone sofia sonia sophia sophie stacy stanley stella stephanie stephen
steve steven stuart susan suzanne sydney sylvia tamara tanya tara ted teresa terry tess tessa theo theodore
thomas tiffany tim timothy tina toby todd tom tommy tony tracy travis trevor tristan troy tyler valentina
valerie vanessa vera veronica vicky victor victoria vikram vince vincent violet vivian wade walter wanda wayne
wendy wesley william willow wyatt xavier yasmin yolanda yusuf yuki zach zachary zara zoe zoey
""".split())

# Names that are also common words: a name only when capitalized, or after "my name is" / "call me".
WORDLIKE = frozenset("""
amber april art bill brook buddy candy cherry chip dawn destiny eve faith frank gene ginger grace guy hazel
heaven holly honey hope jack jewel joy june justice king lance lark mark max may melody mercy misty pat
patience pearl penny precious ray reed rich river rock rose ruby rusty sage sandy scout sky star stone
summer sunny tank trinity victory will winter woody
""".split())

# Capitalized words people put after "I'm" that are not names.
NOT_NAMES = frozenset("""
african american arab asian australian black brazilian british buddhist canadian catholic chinese christian
dutch english european filipino french gay german greek hindu indian irish italian japanese jewish korean
latina latino mexican muslim nigerian polish portuguese russian scottish spanish swedish turkish welsh white
monday tuesday wednesday thursday friday saturday sunday january february march august september october
november december christmas easter ok okay hi hello hey thanks sorry yes no not new back here there just
hungry thirsty busy happy sad mad angry upset ready sleepy lonely sick ill lost stuck fine good great well
bad late early done home free alone awake asleep afraid scared single pregnant broke cold hot warm full sure
glad lucky shy lazy crazy silly sorry weird bored stressed tired worried nervous anxious curious confused
excited hurt sore dizzy cool fit strong weak short tall old young retired vegan vegetarian
""".split())

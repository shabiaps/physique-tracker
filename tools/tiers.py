"""python3 tools/tiers.py, from the repo root: grades every exercise and writes tiers.json.
Goal: muscle size. Per muscle, the first rule whose pattern matches the name wins. Rule = tier, family, why, pattern."""
import json,re
R={}
R['Chest']=[
('C','Neck press','The bar comes down over the throat and the shoulders are at their weakest angle. Regular presses do the same job safely.','neck press|guillotine'),
('C','Throws and explosive push-ups','Good for power. Each rep is too short and too light to build much muscle.','plyo|chest push|chest pass|heavy bag|drop push|depth jump|isometric chest'),
('C','Balance and novelty presses','Your balance or grip gives out before your chest does.','bosu|biased|clock|wipers|side plank|svend|around the worlds|front raise and pullover|single-arm push|bodyweight fly'),
('S','Incline press','Trains the upper chest, the part most people lack, through a long range. Easy to add weight to for years.','^(?!.*(push|fly|cable|bands)).*(incline.*(press|bench)|(press|bench).*incline)'),
('S','Cable fly and pec deck','The chest stays loaded from full stretch to squeeze, with no triceps to tire first. Very safe to push close to failure.','butterfly|cable fly|cable flyes|cable crossover|cable iron cross|low-to-high'),
('S','Machine chest press','Stable, so the chest is what fails. You can train hard without a spotter, and add small jumps in weight.','machine press|bench press, machine|leverage chest'),
('A','Cable chest press','Smooth tension all the way. You have to hold yourself steady, so it cannot be loaded like a machine.','cable chest'),
('B','Decline press','Works, but the range is shorter and flat pressing or dips already cover the lower chest.','decline.*(press|smith)|press.*decline'),
('B','Floor press','The floor stops the arms before the chest is stretched, and the stretch is where much of the growth comes from.','floor press'),
('A','Flat bench press','A proven mass builder that takes heavy loads. A step below S because it tires the shoulders and triceps too, and the bar needs a spotter.','bench press, (barbell|dumbbell|smith)$|bench press - medium|flat dumbbell press|neutral grip|bench press, smith'),
('B','Bench variations','Still a good press, but the grip, bands or one-arm setup limits the load or range compared with a regular bench press.','bench press|chain press'),
('A','Chest dips','Deep stretch and heavy loading for the lower chest. Marked down because it can bother the shoulders.','dips'),
('B','Dumbbell and band flyes','Dumbbells load the stretch but almost nothing at the top; bands do the opposite. Cables do both.','flye|cross ?over|bands'),
('A','Feet-raised and strap push-ups','Harder than a floor push-up, with a deep stretch. The best chest choice without a gym.','feet elevated|feet on an|push up, (bench|exercise ball)|decline push|suspended push'),
('B','Push-ups','Great anywhere, but once you can do about 30 the load is too light to build much more.','push'),
('B','Pullovers','Shares the work between chest and lats, so neither gets a full dose.','pullover')]
R['Back']=[
('C','Swings, throws and skills','Momentum or technique does the work, not a slow loaded back muscle.','muscle up|throw|slam|london|renegade|upright band|scapular'),
('C','Behind-the-neck pulls','Puts the shoulder in a weak position and gives no extra growth over pulling to the front.','behind the neck|rear pull-up|rocky'),
('B','Uneven chins and rope climb','Impressive strength, but one side or the grip gives out before you get enough good reps for growth.','one arm chin|rope climb|mixed grip|side to side'),
('B','Assisted, inverted and strap rows','A good way in, or for home. Hard to keep adding weight.','band assisted|inverted|bodyweight mid|body row|suspended|sled row|gironda'),
('S','Pull-ups and chin-ups','Full stretch at the bottom, your whole bodyweight as load, and you can hang plates later. The main builder of a V shape.','pull-?up|pull up|\\bchin'),
('S','Lat pulldown','The same path as a pull-up with a load you choose, so you can work in the best rep range and close to failure.','^(?!.*straight).*pull ?-?down'),
('A','Straight-arm pulldown','Works the lats without the biceps tiring first. A finisher rather than a main lift, since loads are light.','straight.?arm'),
('S','Chest-supported row','The pad takes the lower back out of it, so the upper back is what fails. Lets you row hard with clean form.','chest-supported|incline row|incline bench pull|lying cambered|leverage|t-bar row with|straight bar bench'),
('A','Cable row','Smooth tension and a good stretch, easy on the lower back. Just behind the chest-supported row for heavy work.','cable row|pulley row|shotgun|high pulley'),
('A','One-arm row','Long range, heavy weight, and each side works on its own.','one-arm|one arm'),
('A','Barbell, T-bar and dumbbell row','Loads the whole back heavily. The lower back often tires before the upper back does.','row'),
('B','Pullover','Good lat stretch, but shares the work with the chest and is hard to load heavily.','pullover'),
('B','Middle back shrug','Short range. Fine as an extra after rows.','shrug')]
R['Lower back']=[
('C','Floor and ball back work','Fine for warming up or rehab. Too light to build muscle once you are trained.','superman|ball'),
('C','Seated good morning','Bends the spine under load with no help from the hips.','seated good'),
('S','Back extension','Loads the lower back and glutes directly through a full range, with very little risk or fatigue. Hold a plate as you get stronger.','hyperext'),
('A','Deadlift','Loads more muscle at once than any other lift. Not S for size: it is very tiring and the way down is usually skipped.','^deadlift, (barbell|smith|dumbbell)'),
('B','Good morning','Trains the lower back and hamstrings well, but the bar position punishes small mistakes.','good morning'),
('B','Deadlift variations for strength','Partial lifts, bands and chains help fix a weak point in a heavy deadlift. For size they add fatigue, not growth.','deadlift|rack pull')]
R['Shoulders']=[
('B','Shoulder rotation work','Keeps the small shoulder muscles healthy. Worth doing, but they will not make your shoulders look bigger.','^(?!.*flye).*rotation|cuban|wall circles|pull apart'),
('C','Olympic, throwing and get-up moves','Built for power and coordination. Legs and momentum move the weight, so the shoulders get little growth work.','jerk|clean|snatch|push press|throw|thruster|get-up|halo|pirate|battling|arm drill|return push|rack delivery|backward walk|car drivers|clean and'),
('C','Behind-the-neck and Bradford press','Strains the shoulder joint for no extra muscle.','behind (the )?neck|bradford|rocky'),
('S','Rear delt fly on cable or machine','Constant tension on the rear shoulder, the part that rowing and pressing miss. Easy to take close to failure.','machine flye|cable rear delt fly|bent-over lateral cable|rear lateral cable|low-pulley side lateral'),
('A','Rear delt dumbbell raises and rows','Hits the rear shoulder well. Dumbbells go light at the bottom, and the back can take over.','rear|reverse fly|face pull|row to neck|lying rear'),
('B','Band raises, flyes and presses','Fine at home. The band is slack in the stretch, where you want the most load.','back flyes|sled reverse|lateral raise - with bands|press - with bands'),
('S','Lateral raise','The side shoulder is what makes you look wide, and pressing barely trains it. This hits it directly, and it recovers fast enough to do often.','lateral (dumbbell )?raise|side lateral(?!.*front)|lateral raise|low-pulley deltoid'),
('B','Upright row','Trains side shoulders and traps, but the turned-in arm bothers many people. Use a wide grip and stop at chest height.','upright|^dumbbell raise'),
('C','Front raise','The front shoulder already gets plenty from every press you do. This mostly adds fatigue.','front|incline shoulder raise|deltoid raise|single dumbbell raise|straight raises|incline dumbbell raise|iron cross'),
('B','Partial and angled raises','Useful to extend a hard set. A full lateral raise does more on its own.','partials|scaption'),
('B','Kettlebell, landmine and handstand press','Real shoulder work, but balance or awkward loading limits how hard the muscle works.','kettlebell|landmine|jammer|handstand|anti-gravity|see-saw|one.arm|bent press'),
('B','Arnold press and incline press variations','The twist or angle cuts the weight you can use and mostly adds front shoulder.','arnold|incline shoulder press'),
('A','Overhead press','The best way to load the shoulders heavily, sitting or standing. Not S because it is mostly front shoulder, which the bench already trains.','press')]
R['Traps and neck']=[
('C','Speed shrugs and small drills','The bar is thrown up by the legs, or the movement is too small to load.','clean shrug|snatch shrug|scapular'),
('B','Upright row and high pull','Works the traps, but the grip and shoulders limit it.','upright|high pull'),
('B','Behind-the-back shrug','Shorter range, because the bar rubs against you.','behind'),
('S','Dumbbell, cable and machine shrug','Arms hang naturally at your sides, so the traps get a full stretch and squeeze. Pause at the top.','shrugs?, (dumbbell|cable)|cable shrug|dumbbell shrug|leverage shrug|calf-machine'),
('A','Barbell shrug','Takes the most weight, but it is easy to bounce and the bar limits the range.','shrug'),
('A','Plate and harness neck work','The only direct way to grow the neck. Start very light and move slowly.','plate neck|harness'),
('B','Static neck holds','Safe place to start. Holding still builds less than moving through a range.','static|isometric')]
R['Biceps']=[
('C','Curls on a ball, on one leg or mixed with leg moves','Balance limits the weight, so the biceps never work hard. Do a curl or do legs, not both.','ball|dome|stork|lunge|step up|squat|deadlift'),
('S','Incline dumbbell curl','Your arm sits behind your body, so the biceps works from a full stretch.','^(?!.*(hammer|prone|lying|spider)).*incline.*curl|^flexor incline'),
('A','Hammer and cross-body curl','Builds the muscle under and beside the biceps, which makes the arm look thicker. Pair it with a normal curl.','hammer'),
('S','Preacher curl','The pad stops cheating and loads the biceps hardest when it is stretched.','^(?!.*(reverse|zottman)).*(preacher|over incline bench)'),
('B','Curls that work the shortened position','Spider, concentration and high-cable curls squeeze hard but give little load in the stretch. Good as a finisher.','spider|concentration|high cable|high bench|high pulley|overhead|prone|lying incline|lying against'),
('B','Reverse and Zottman curl','Good for the forearms, but the weak grip means the biceps gets a light load.','reverse|zottman'),
('B','Drag, band and one-hand barbell curl','They work, but range, tension or balance is worse than in a normal curl.','drag|band|one arm bicep curl with olympic'),
('A','Cable and machine curl','Tension stays on all the way, and small weight jumps are easy.','cable|machine'),
('A','Barbell, EZ-bar and dumbbell curl','The classic. Heavy and simple to progress, though it goes easy at the bottom and is easy to swing.','curl')]
R['Triceps']=[
('C','Throws, towel and ball work','Too light or too unstable to grow the triceps.','towel|throw|ball|old school'),
('B','Bench dips','Easy to do anywhere, but it pushes the shoulder into a poor position once you add weight.','bench dip'),
('B','Kickback','Hardest when the triceps is short and nearly weightless when it is stretched.','kickback|bent-over'),
('B','Partial presses for strength','Pins, boards, bands, chains and the floor cut the range to train a sticking point. Good for a bigger bench, less so for size.','board|pin press|chain(?! handle)|reverse band|floor press|powerlifting'),
('S','Overhead extension','Stretches the long head, the biggest part of the triceps. In a 12-week study it grew the triceps about 1.4 times as much as pushdowns.','overhead|^triceps extension, dumbbell \\((standing|seated|one arm|standing, one arm)|^triceps extension, barbell \\((standing|seated|incline)|triceps extension, dumbbell \\(incline|triceps extension, cable \\((low|incline|kneeling|one arm)|low-pulley|seated triceps press'),
('B','Reverse-grip, Tate and single-arm angles','They do train the triceps, but grip or elbow comfort limits the weight.','reverse|tate|supinated|pronated|across face|one arm tricep|kneeling'),
('S','Skull crusher','Heavy, with a good stretch if you lower the weight behind your head rather than to the forehead.','skull|lying|decline|band skull|triceps press|chain handle'),
('A','Dips','Heavy and simple, using your bodyweight. The chest shares the work.','dip'),
('A','Close-grip press','Lets you load the triceps heavier than any extension. The chest and shoulders take part of it.','close.grip.*(press|ez)|press.*close grip|jm press'),
('A','Pushdown','Easy on the elbows and easy to push hard. Below S because the long head stays short.','pushdown|machine'),
('B','Close push-ups and body presses','Good without equipment. Hard to add weight.','push|body')]
R['Forearms']=[
('S','Palms-up wrist curl','Loads the biggest forearm muscles directly through a full range. Slow reps of 12 to 20 work well.','palm-up|palms-up (?!barbell behind)|cable wrist|low-pulley'),
('A','Palms-down wrist curl','Trains the top of the forearm and balances the palms-up curl. Uses much less weight.','palms-down'),
('A','Wrist roller','Works both sides of the forearm hard. The shoulders can tire first.','roller'),
('B','Finger curls and behind-the-back curl','Good for grip, with a small range of movement.','finger|behind the back'),
('B','Plate holds','Builds grip strength more than size, since nothing moves.','pinch|squeeze'),
('B','Wrist turning','Good for elbow health. The muscles are small and the load is light.','pronation|supination'),
('C','Bottoms-up clean and bar rotations','Skill and balance drills, not loaded forearm work.','')]
R['Quads']=[
('C','Olympic lifts','Superb for power, but they take months to learn and the bar is moving too fast to build much quad.','snatch|clean(?! grip)|jerk'),
('C','Jumps, hops and sprints','For speed and spring. Little time under load, so little growth.','jump|hop|bound|sprint|leap|skipping|shuffle|butt kick|push-off|mountain|quick'),
('C','Overhead, speed and combined squats','Balance, speed or a second movement limits the load on the quads.','overhead|speed|plate movers|frankenstein|iron cross|side deadlift|bicep curl|hip flexion|one arm'),
('B','Band and chain squats','For lifters breaking a strength plateau. A normal squat gives the same growth with less setup.','band|chain'),
('S','Hack squat','Back supported, knees travel far forward, deep stretch. The quads fail before anything else does.','^(?!.*barbell).*hack squat|lying (machine )?squat'),
('S','Leg press','Very heavy quad work without tiring the lower back. Lower it as deep as your hips stay down.','leg press'),
('A','Leg extension','Trains the front thigh muscle that squats mostly miss. Best next to a squat or press, not instead of one.','leg.* extension'),
('A','Sissy squat','A big quad stretch with little weight. Hard on the knees if you rush it.','sissy'),
('A','Lunges and split squats','Deep and hard on each leg, with less load on the spine. Balance and tiredness hold it back a little.','lunge|split squat'),
('B','Pistol and one-leg squat','Balance usually ends the set before the quads do.','pistol|one leg|single leg squat|single-leg'),
('B','Box and bench squats','Sitting down takes the load off at the deepest point. Useful for learning depth.','box squat|to bench|chair'),
('B','Step-ups','Decent, but the back leg helps and the range is short.','step up'),
('B','Wide, side and Zercher squats','Moves work to the inner thighs and hips, or the hold gives out first.','wide|plie|side squat|jefferson|zercher|weighted squat'),
('A','Front squat','Upright, so more quad and less back. The front hold limits the weight.','front squat'),
('B','Goblet, dumbbell and barbell hack squat','Good for learning. You outgrow the weight you can hold.','goblet|dumbbell|hack|leverage deadlift|cable deadlift|two kettlebell'),
('B','Trap bar deadlift','Great strength lift, but the hips share the load.','trap bar|pull'),
('C','Bodyweight squat','Fine as a warm-up. Too light once you train.','bodyweight'),
('S','Squat','Heavy, deep, and works quads, glutes and inner thighs together. You can add weight for years. Go down until your thighs are at least level.','squat')]
R['Hamstrings']=[
('S','Seated leg curl','Bent hips stretch the hamstrings while they work. In a 12-week study it grew them more than the lying curl: 14% against 9%.','seated leg curl'),
('S','Romanian and stiff-leg deadlift','Loads the hamstrings heavily in a deep stretch. Covers the hip half of their job, which leg curls miss.','^(?!.*sumo).*(romanian|stiff)'),
('A','Lying and standing leg curl','Direct hamstring work and easy to push hard. Just behind the seated version because the stretch is smaller.','leg curl(?!.*ball)(?<!ball leg curl)'),
('A','Glute-ham raise and Nordic curl','Very hard and very effective, needing little kit. Hard to scale to your level at first.','ham raise'),
('B','Clean-grip and snatch-grip deadlift','A slow, heavy pull that works the whole back of the body. The Romanian version keeps more of it on the hamstrings.','(clean|snatch) deadlift'),
('C','Olympic lifts and power pulls','Trains speed. The hamstrings get little slow, loaded work.','clean|snatch|swing'),
('C','Jumps, sprints and drills','Athletic work, not muscle building.','jump|skip|hop|drill|start|claw|flutter|pass through'),
('B','Good morning','Similar to the Romanian deadlift, but harder to do safely with a bar on your back.','good morning'),
('B','Sumo and one-leg deadlifts','Sumo is mostly hips and inner thighs. On one leg, balance limits the load.','sumo|one-legged|jefferson'),
('B','Lunges','A very good leg exercise, but for quads and glutes. The hamstrings only assist.','lunge'),
('B','Ball, band and slider curls, reverse hyper','Useful at home or as an extra. The load is light next to a leg curl machine.','')]
R['Glutes']=[
('S','Barbell hip thrust','Heaviest direct glute work there is, without tiring the back. In a 9-week study it grew the glutes about as much as squats.','hip thrust'),
('A','Barbell glute bridge','Like a hip thrust from the floor, with a shorter range.','barbell glute'),
('A','Cable kickback and pull-through','Constant tension and easy on the back. Lighter than a hip thrust.','cable kickback|pull through'),
('B','One-leg bridge and step-up','Good without a barbell. Balance or bodyweight limits it.','single leg glute|step-up|kneeling squat|hip lift|with bands'),
('C','Bodyweight glute moves','Good for waking the glutes up before training. Too light to grow them.','')]
R['Calves']=[
('S','Standing calf raise','Straight knees stretch the big calf muscle. In a 12-week study it grew by 9 to 12% standing, and 1 to 2% seated. Pause at the bottom.','^(?!.*(rocking|reverse|band|donkey|seated|dumbbell)).*(standing.*cal(f|ves)|calf raises?$|smith machine calf)'),
('S','Calf press on the leg press','The same straight-knee stretch as standing, with no load on the spine.','calf press|calves press'),
('B','Seated calf raise','Bent knees switch off the big calf muscle. It still works the deeper one, so use it as an extra.','seated'),
('A','Donkey and dumbbell calf raise','Good stretch, but harder to load heavily.','donkey|dumbbell'),
('B','Rocking and reverse calf raise','Rocking adds momentum. The reverse raise trains the shin, which is useful but small.','rocking|reverse|band'),
('C','Ankle mobility and balance','Good for joints, not for size.','')]
R['Inner and outer thigh']=[
('S','Adductor machine and cable','Direct, stable work with a big stretch for the inner thigh, which adds a lot of thigh size.','thigh adductor|cable hip add|^hip adduction'),
('A','Abductor machine','The simplest way to load the side of the hip. Lean forward a little for more range.','abductor'),
('B','Band walks and band adduction','Handy warm-up or home option. The load is light.','band|monster'),
('C','Side jumps and footwork','For agility, not size.','')]
R['Abs']=[
('C','Slams, throws, swings and windmills','Whole-body moves. The abs brace, but they do not get worked through a range.','slam|throw|sledge|windmill|figure 8|between the legs|bent press|judo|spider crawl|spell caster|landmine'),
('C','Barbell twist','Fast twisting under a bar strains the spine and barely loads the waist.','barbell twist'),
('S','Cable and machine crunch','You can add weight like any other lift, so the abs actually get thicker. The safest route to visible abs.','^(?!bosu).*(cable crunch|rope crunch)|with cable|cable seated crunch|ab crunch machine|kneeling cable'),
('S','Hanging leg raise','Works the lower abs hard through a long range. Curl the hips up; do not just lift the legs.','hanging'),
('S','Ab wheel and rollout','Loads the abs at full stretch. Among the hardest ab moves for the time it takes.','roll-?out|ab wheel|fallout'),
('A','Dragon flag','Very hard for the whole front of the body. Needs a strength base first.','dragon'),
('A','Reverse crunch and knee raise','Good lower-ab work and gentle on the neck. Harder to load than a hanging raise.','reverse crunch|knee/hip|hip raise|bent knee|bottoms up|chin/crunch|ball pull in|suspended'),
('A','Weighted, decline and ball crunch','Adds load or stretch to a plain crunch, which is what makes it build muscle.','weighted (crunch|sit)|^decline crunch|stability ball abdominal|exercise ball crunch|otis|bosu'),
('A','Cable wood chop and lift','Loads the side abs through a real twist, with tension all the way.','wood chop|cable lift|cable russian'),
('B','Side bend, side plank and Pallof press','Good for a strong, stable waist. Holds and short ranges build less muscle.','side bend|side plank|pallof|side jack'),
('B','Plank and holds','Teaches bracing, which helps your squat. Past a minute it is endurance, not growth.','plank|dead bug|butt-ups|draw in'),
('B','Russian twist and oblique crunch','Works the sides, but most people swing the weight. Go slowly.','twist|oblique|cross body|elbow to knee|heel touch|air bike'),
('B','Leg raises and tucks on floor or bench','The hip muscles do much of the work, and it is hard to add weight.','^(?!.*crunch).*leg|jackknife|cocoon|tuck'),
('B','Crunches and sit-ups','Fine for beginners. Without added weight you soon need very high reps.','')]
R['Cardio']=[
('S','Walking and easy cycling','Burns calories and helps the heart with almost no cost to your leg training. You can do it daily.','walking, tread|walking, out|bicycling|recumbent|hiking|rucking'),
('A','Elliptical, stairs, rowing and fan bike','Strong heart work that is kind to the joints. A bit more tiring than walking.','elliptical|stair|step mill|rowing|fan bike'),
('A','Swimming','Whole-body and no impact. You need a pool and some skill to keep the pace.','swim|aqua'),
('B','Running','Very good for fitness. The impact can cut into leg growth if you do a lot of it.','running|jogging|runner'),
('B','Sprints and sled pushes','A lot of work in little time, but they tire the legs like a leg day. Once a week is plenty.','sprint|shuttle|prowler|skating'),
('B','Rope jumping and boxing','Good conditioning that needs little space. Hard to keep steady for long.','rope|boxing'),
('C','Burpees, jumping jacks and high knees','Fine with no equipment. They tire you before you have done much, and form breaks down fast.','')]
MOVED={'e0041':('Shoulders','traps'),'e0086':('Back','middle back'),'e0090':('Back','lats'),'e0091':('Back','lats'),'e0098':('Chest','chest'),'e0135':('Legs','inner thigh'),'e0157':('Legs','inner thigh'),'e0156':('Legs','outer thigh')}  # filed under the wrong muscle at the source
part=lambda g,m:{'Chest':'Chest','Cardio':'Cardio','Abs':'Abs'}.get(g) or {'lats':'Back','middle back':'Back','lower back':'Lower back','shoulders':'Shoulders','rear shoulders':'Shoulders','traps':'Traps and neck','neck':'Traps and neck','inner thigh':'Inner and outer thigh','outer thigh':'Inner and outer thigh'}.get(m) or m.capitalize()
def grade(name,p):
    for i,(t,f,w,rx) in enumerate(R[p]):
        if re.search(rx,name.lower()):return i
if __name__=='__main__':
    rows=json.load(open('exercises.json'))
    for r in rows:
        if r[0] in MOVED:r[2],r[3]=MOVED[r[0]]
    open('exercises.json','w').write('[\n'+',\n'.join(json.dumps(r,ensure_ascii=False,separators=(',',':')) for r in rows)+'\n]\n')
    s=open('index.html').read();names=dict(re.findall(r"E\('(\w+)','([^']+)'",s));names['legraise']='Hanging leg raise';names['cablecrunch']='Cable crunch'
    pic={k:(g,m) for k,g,m in re.findall(r"(\w+):\['[^']*','(\w+)','([^']+)'",s) if k in names}
    allx=[(r[0],r[1],r[2],r[3]) for r in rows]+[(k,names[k],*pic[k]) for k in pic]
    fam=[];ix={};of={};bad=[]
    for p in R:
        for i,(t,f,w,_) in enumerate(R[p]):ix[p,i]=len(fam);fam.append([p,t,f,w])
    for i,n,g,m in allx:
        p=part(g,m);k=grade(n,p)
        if k is None:bad.append((p,n));continue
        of[i]=ix[p,k]
    assert not bad,bad
    used=set(of.values());print('empty families',[fam[i][:3] for i in range(len(fam)) if i not in used])
    json.dump({'families':fam,'of':of},open('tiers.json','w'),ensure_ascii=False,separators=(',',':'))
    import sys
    if '-v' in sys.argv:
        for j,f in enumerate(fam):print('\n',f[0],f[1],f[2],'::',' | '.join(n for i,n,g,m in allx if of[i]==j))

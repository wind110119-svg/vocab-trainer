"""單字手冊：題庫 + src/books/＜主題代號＞.txt -> ＜主題代號＞-book.html，並更新選主題頁 handbook.html
用法：python3 src/book.py               產生全部手冊（需要 pip install cmudict），再執行 python3 src/build.py，手機才會抓到新版
      python3 src/book.py --pick mech   替 mech.txt 裡掛代號的卡挑符合主題的例句（寫回 @n），並列出來檢查
新增主題：建立 src/books/＜代號＞.txt（一行一頁，格式參考 mech.txt）；小圖放 src/books/icons/＜代號＞.txt（可以沒有）"""
import re, sys, glob, os, html
sys.dont_write_bytecode = True
import kk
SRC = os.path.dirname(os.path.abspath(__file__)); C = {}; k = None
for f in glob.glob(SRC + '/words/*.txt'):
    if os.path.basename(f)[0] == '_' or f.endswith('README.txt'): continue
    home = os.path.basename(f)[:-4]
    for l in open(f, encoding='utf-8'):
        l = l.rstrip('\n')
        if l[:1] == '@':
            k, p, z, _, *t = l[1:].split('|'); C[k] = (p, z, [], home, {home, *(t[0].split(',') if t else [])})
        elif l.count('|') == 2 and k: C[k][2].append(l.split('|')[:2])
SAY = {w: 'to ' + w for w in 'close lead live alternate refuse reject produce'.split()} | {'contract#2': 'to contract', 'convict': 'to convict', 'annex#2': 'to annex', 'rpm': 'R P M', 'PLC': 'P L C', 'GD&T': 'G D and T', 'ECN': 'E C N', 'R&D': 'R and D', 'LED': 'L E D', 'UPS': 'U P S', 'AOI': 'A O I', 'HMI': 'H M I', 'PID control': 'P I D control', 'I/O module': 'I O module', 'EtherCAT': 'ether cat', 'SCARA robot': 'scara robot', 'SCADA': 'scada', 'lockout/tagout': 'lockout tagout', 'lead-free': 'led free', 'lead#2': 'led', 'VOC': 'V O C', 'ppm': 'P P M', 'pH': 'P H', 'UV curing': 'U V curing', 'UV index': 'U V index', 'CO2 laser': 'C O 2 laser', 'IT department': 'I T department', 'AI agent': 'A I agent', 'API': 'A P I', 'URL': 'U R L', 'GPU': 'G P U', 'VPN': 'V P N', 'SLA': 'S L A', 'RMA': 'R M A', 'ERP': 'E R P', 'MES': 'M E S', 'QR code': 'Q R code', 'IP address': 'I P address', 'USB flash drive': 'U S B flash drive', 'read-only': 'reed only', '5S': 'five S', 'OEE': 'O E E', 'CNC': 'C N C', 'EDM': 'E D M', 'SOP': 'S O P', 'AGV': 'A G V', 'AMR': 'A M R', 'AQL': 'A Q L', 'CMM': 'C M M', 'Cpk': 'C P K', 'FMEA': 'F M E A', 'SPC': 'S P C', 'PDCA': 'P D C A', 'PPAP': 'P pap', '8D report': '8 D report', 'gauge R&R': 'gauge R and R', 'go/no-go gauge': 'go no go gauge', '5 Whys': 'five whys', '100% inspection': 'one hundred percent inspection', 'use-as-is': 'use as is', 'ABS': 'A B S', 'PVC': 'P V C', 'IDM': 'I D M', 'EUV': 'E U V', 'CVD': 'C V D', 'PVD': 'P V D', 'ALD': 'A L D', 'CMP': 'C M P', 'MTBF': 'M T B F', 'MTTR': 'M T T R', 'OHT': 'O H T', 'FOUP': 'foop', 'EFEM': 'E fem', 'WIP': 'whip', 'DRAM': 'D ram', 'RF generator': 'R F generator', 'SECS/GEM': 'secks gem', 'HEPA filter': 'heppa filter', 'high-k': 'high K', 'MOSFET': 'moss fet', 'FinFET': 'fin fet', 'n-type': 'N type', 'p-type': 'P type', 'OSAT': 'O sat', 'BGA': 'B G A', 'QFN': 'Q F N', 'EMI shielding': 'E M I shielding', 'HAST': 'hast', 'CPR': 'C P R', 'CT scan': 'C T scan', 'MRI': 'M R I', 'IV drip': 'I V drip', 'ESG': 'E S G', 'CBAM': 'C bam', 'HVAC': 'H vack', 'ATM': 'A T M', 'DIY': 'D I Y', 'RSVP': 'R S V P', 'cc': 'C C', 'bcc': 'B C C', 'address#2': 'to address', 'KPI': 'K P I', 'OEM': 'O E M', 'SKU': 'S K U', 'MRP': 'M R P', 'tax ID number': 'tax I D number', 'Q&A': 'Q and A', 'present#1': 'to present', 'object': 'to object', 'elaborate': 'to elaborate', 'coordinate#2': 'to coordinate', 'delegate': 'to delegate', 'ETA': 'E T A', 'ETD': 'E T D', 'FCL': 'F C L', 'LCL': 'L C L', 'HS code': 'H S code', 'FOB': 'F O B', 'CIF': 'C I F', 'EXW': 'E X W', 'DDP': 'D D P', 'Incoterms': 'inco terms', 'roll-on/roll-off': 'roll on roll off', 'caller ID': 'caller I D', 'IPO': 'I P O', 'GDP': 'G D P', 'GPS': 'G P S', 'GPA': 'G P A', 'student ID': 'student I D', 'live#2': 'live TV', 'read': 'to read', 'conduct#2': 'to conduct', 'conduct#1': 'to conduct', 'use': 'to use', 'extract': 'to extract', 'read through': 'to read through', 'tear up': 'to tear up', 'tear down': 'to tear down', 'close down': 'to close down', 'record#3': 'a record'}  # 一字兩音：加 to 讓語音唸動詞
BRK = {'under no circumstances': 'under no circum&shy;stances', 'take responsibility for': 'take responsi&shy;bility for', 'take into consideration': 'take into consider&shy;ation', 'telemarketing': 'telemar&shy;keting', 'speakerphone': 'speaker&shy;phone', 'correspondence': 'correspon&shy;dence', 'undeliverable': 'undeliver&shy;able', 'inconvenience': 'inconve&shy;nience', 'understanding': 'under&shy;standing', 'notwithstanding': 'notwith<wbr>standing', 'glove compartment': 'glove compart&shy;ment', 'housekeeping': 'house&shy;keeping', 'compensation': 'compen&shy;sation', 'concentration': 'concen&shy;tration', 'monochromatic': 'mono&shy;chromatic', '[ˏmɑnəkroˋmætɪk]': '[ˏmɑnəkro<wbr>ˋmætɪk]', 'spectrometer': 'spectro&shy;meter', 'transmittance': 'transmit&shy;tance', 'interferometer': 'interfero&shy;meter', 'laser interferometer': 'laser interfero&shy;meter', 'misalignment': 'misalign&shy;ment', 'magnification': 'magnifi&shy;cation', '[ˏmægnəfəˋkeʃən]': '[ˏmægnəfə<wbr>ˋkeʃən]', '[kənˏtæməˋneʃən]': '[kənˏtæmə<wbr>ˋneʃən]', 'galvanometer': 'galvano&shy;meter', 'contamination': 'contami&shy;nation', 'embrittlement': 'embrittle&shy;ment', 'electromagnetic': 'electro&shy;magnetic', '[ɪˏlɛktromægˋnɛtɪk]': '[ɪˏlɛktro<wbr>mægˋnɛtɪk]', 'lockout/tagout': 'lockout/<wbr>tagout', 'semiconductor': 'semi&shy;conductor', 'microcontroller': 'micro&shy;controller', '[ˋmaɪkrokənˏtrolɚ]': '[ˋmaɪkro<wbr>kənˏtrolɚ]', 'potentiometer': 'potentio&shy;meter', 'programmable': 'program&shy;mable', 'thermocouple': 'thermo&shy;couple',
       'perpendicularity': 'perpendicu&shy;larity', 'multiplication': 'multi&shy;plication', 'approximately': 'approxi&shy;mately', 'approximation': 'approxi&shy;mation', 'measurement': 'measure&shy;ment', 'dimensionless': 'dimension&shy;less', 'perpendicular': 'perpen&shy;dicular', 'circumference': 'circum&shy;ference', 'displacement': 'displace&shy;ment', 'compressible': 'compres&shy;sible', 'incompressible': 'incompres&shy;sible', '[ˏpɝpənˏdɪkjəˋlærəti]': '[ˏpɝpənˏdɪkjə<wbr>ˋlærəti]',
       'additive manufacturing': 'additive manu&shy;facturing', '[ˋædətɪv ˏmænjəˋfæktʃərɪŋ]': '[ˋædətɪv ˏmænjə<wbr>ˋfæktʃərɪŋ]', 'machinability': 'machin&shy;ability', 'biocompatible': 'bio&shy;compatible', '[ˏbaɪokəmˋpætəbəl]': '[ˏbaɪokəm<wbr>ˋpætəbəl]', 'stress concentration': 'stress concen&shy;tration', 'electroplating': 'electro&shy;plating', 'decarburization': 'decarburi&shy;zation', '[diˏkɑrbjərəˋzeʃən]': '[diˏkɑrbjərə<wbr>ˋzeʃən]', 'superconductor': 'super&shy;conductor', 'polycrystalline': 'poly&shy;crystalline', 'recrystallization': 'recrystal&shy;lization', 'microstructure': 'micro&shy;structure', '[ˋmaɪkroˏstrʌktʃɚ]': '[ˋmaɪkro<wbr>ˏstrʌktʃɚ]', 'homogeneous': 'homo&shy;geneous', 'compound semiconductor': 'compound semi&shy;conductor', 'thermoplastic': 'thermo&shy;plastic', 'polycarbonate': 'poly&shy;carbonate', 'reinforcement': 'reinforce&shy;ment', 'nondestructive testing': 'non&shy;destructive testing', 'metallography': 'metal&shy;lography',
       'breakthrough': 'break&shy;through', 'commercialize': 'commer&shy;cialize', 'configuration': 'configu&shy;ration', 'documentation': 'documen&shy;tation', '[ˏdɑkjəmɛnˋteʃən]': '[ˏdɑkjəmɛn<wbr>ˋteʃən]', 'confidentiality': 'confiden&shy;tiality', '[ˏkɑnfəˏdɛnʃiˋæləti]': '[ˏkɑnfəˏdɛnʃi<wbr>ˋæləti]',
       'two-factor authentication': 'two-factor authenti&shy;cation', 'programming': 'program&shy;ming', 'unresponsive': 'unrespon&shy;sive', 'cybersecurity': 'cyber&shy;security', 'misinformation': 'misinfor&shy;mation', 'supercomputer': 'super&shy;computer', 'lean manufacturing': 'lean manu&shy;facturing', '[lin ˏmænjəˋfæktʃərɪŋ]': '[lin ˏmænjə<wbr>ˋfæktʃərɪŋ]', 'commissioning': 'commis&shy;sioning', 'decommission': 'decom&shy;mission',
       'displacement sensor': 'displace&shy;ment sensor', 'reproducibility': 'reproduci&shy;bility', '[ˏriprəˏdusəˋbɪləti]': '[ˏriprəˏdusə<wbr>ˋbɪləti]', 'measurement error': 'measure&shy;ment error', 'measurement uncertainty': 'measure&shy;ment uncertainty', 'nonconforming': 'noncon&shy;forming', 'nonconformance': 'noncon&shy;formance', '[ˏnɑnkənˋfɔrməns]': '[ˏnɑnkən<wbr>ˋfɔrməns]', 'countermeasure': 'counter&shy;measure', 'effectiveness': 'effective&shy;ness', 'special characteristic': 'special character&shy;istic', 'noncompliance': 'noncom&shy;pliance', '[ˏnɑnkəmˋplaɪəns]': '[ˏnɑnkəm<wbr>ˋplaɪəns]',
       'polypropylene': 'poly&shy;propylene', 'microplastics': 'micro&shy;plastics', '[ˏmaɪkroˋplæstɪks]': '[ˏmaɪkro<wbr>ˋplæstɪks]', 'thermocompression bonding': 'thermo&shy;compression bonding', '[ˏθɝmokəmˋprɛʃən ˋbɑndɪŋ]': '[ˏθɝmokəm<wbr>ˋprɛʃən ˋbɑndɪŋ]', 'redistribution layer': 'redistri&shy;bution layer', 'heterogeneous integration': 'hetero&shy;geneous integration', 'preconditioning': 'precondi&shy;tioning', 'electromigration': 'electro&shy;migration', '[ɪˏlɛktromaɪˋgreʃən]': '[ɪˏlɛktromaɪ<wbr>ˋgreʃən]', 'decapsulation': 'decapsu&shy;lation',
       'error compensation': 'error compen&shy;sation', 'offline programming': 'offline program&shy;ming',
       'biodegradable': 'bio&shy;degradable', '[ˏbaɪodəˋgredəbəl]': '[ˏbaɪodə<wbr>ˋgredəbəl]',
       'environmental': 'environ&shy;mental', 'environmental protection': 'environ&shy;mental protection', 'deforestation': 'defores&shy;tation', 'remanufacture': 'remanu&shy;facture', 'extended producer responsibility': 'extended producer responsi&shy;bility', 'organizational boundary': 'organi&shy;zational boundary', 'misstatement': 'misstate&shy;ment', 'environmental product declaration': 'environ&shy;mental product declaration', 'environmental impact assessment': 'environ&shy;mental impact assessment', 'environmental policy': 'environ&shy;mental policy', 'environmental management system': 'environ&shy;mental management system', 'sustainability': 'sustain&shy;ability', 'corporate social responsibility': 'corporate social responsi&shy;bility', 'sustainability report': 'sustain&shy;ability report', 'greenwashing': 'green&shy;washing', 'supplier questionnaire': 'supplier question&shy;naire', 'questionnaire': 'question&shy;naire', '[ɪnˏvaɪrənˋmɛntəl]': '[ɪnˏvaɪrən<wbr>ˋmɛntəl]', '[ˏriˏmænjuˋfæktʃɚ]': '[ˏriˏmænju<wbr>ˋfæktʃɚ]',
       'subcontractor': 'subcon&shy;tractor', 'groundbreaking': 'ground&shy;breaking', 'prefabricated': 'prefabri&shy;cated', 'waterproofing': 'water&shy;proofing', 'weatherproof': 'weather&shy;proof', 'condensation': 'conden&shy;sation', 'fire compartment': 'fire compart&shy;ment', 'workmanship': 'workman&shy;ship', '[ˋgraʊndˏbrekɪŋ]': '[ˋgraʊnd<wbr>ˏbrekɪŋ]',
       'nonrefundable': 'nonrefund&shy;able', 'announcement': 'announce&shy;ment', 'public transportation': 'public transpor&shy;tation', 'neighborhood': 'neighbor&shy;hood', 'accommodation': 'accommo&shy;dation', 'complimentary': 'compli&shy;mentary', 'reimbursement': 'reimburse&shy;ment',
       'recommendation': 'recommen&shy;dation', 'mouthwatering': 'mouth&shy;watering', 'stomachache': 'stomach&shy;ache',
       'housewarming': 'house&shy;warming', '[ˏdihjuˋmɪdəˏfaɪɚ]': '[ˏdihju<wbr>ˋmɪdəˏfaɪɚ]',
       'uncomfortable': 'uncom&shy;fortable', 'disappointment': 'disappoint&shy;ment', 'disappointing': 'disap&shy;pointing', 'embarrassing': 'embar&shy;rassing', 'overwhelmed': 'over&shy;whelmed', 'misunderstand': 'misunder&shy;stand', 'misunderstanding': 'misunder&shy;standing', '[ˏmɪsəndɚˋstændɪŋ]': '[ˏmɪsəndɚ<wbr>ˋstændɪŋ]',
       'granddaughter': 'grand&shy;daughter', '[ˋgretˋgrændˏfɑðɚ]': '[ˋgret<wbr>ˋgrændˏfɑðɚ]', 'acquaintance': 'acquain&shy;tance', 'communicate': 'communi&shy;cate', 'congratulations': 'congratu&shy;lations', '[kənˏgrætʃəˋleʃənz]': '[kənˏgrætʃə<wbr>ˋleʃənz]', 'Thanksgiving': 'Thanks&shy;giving',
       'thunderstorm': 'thunder&shy;storm', 'unpredictable': 'unpredict&shy;able', 'meteorologist': 'meteor&shy;ologist', 'unfortunately': 'unfortu&shy;nately',
       'disagreement': 'disagree&shy;ment', 'disadvantage': 'disad&shy;vantage', 'responsibility': 'responsi&shy;bility', 'representative': 'represen&shy;tative', 'manufacturer': 'manufac&shy;turer', '[ˏmænjəˋfæktʃərɚ]': '[ˏmænjə<wbr>ˋfæktʃərɚ]', 'sales representative': 'sales represen&shy;tative', 'memorandum of understanding': 'memo&shy;randum of under&shy;standing', 'underestimate': 'under&shy;estimate',
       'demonstration': 'demon&shy;stration', 'headquarters': 'head&shy;quarters', 'refreshments': 'refresh&shy;ments',
       'transportation': 'transpor&shy;tation', 'transshipment': 'transship&shy;ment',
       'communication': 'communi&shy;cation', 'compensatory leave': 'compen&shy;satory leave', 'micromanage': 'micro&shy;manage', '[ˏmaɪkroˋmænɪdʒ]': '[ˏmaɪkro<wbr>ˋmænɪdʒ]', 'discrimination': 'discrimi&shy;nation', 'unemployment': 'unemploy&shy;ment',
       'cryptocurrency': 'crypto&shy;currency', '[ˋkrɪptoˏkɝənsi]': '[ˋkrɪpto<wbr>ˏkɝənsi]', 'manufacturing sector': 'manufac&shy;turing sector', '[ˏmænjəˋfæktʃərɪŋ ˋsɛktɚ]': '[ˏmænjə<wbr>ˋfæktʃərɪŋ ˋsɛktɚ]',
       'independence': 'indepen&shy;dence', 'accountability': 'accounta&shy;bility', 'infrastructure': 'infra&shy;structure', '[ˏhjuˏmænəˋtɛriən]': '[ˏhjuˏmænə<wbr>ˋtɛriən]', 'nongovernmental organization': 'nongovern&shy;mental organi&shy;zation', '[nɑnˏgʌvɚnˋmɛntəl ˏɔrgənəˋzeʃən]': '[nɑnˏgʌvɚn<wbr>ˋmɛntəl ˏɔrgənə<wbr>ˋzeʃən]', 'peacekeeping': 'peace&shy;keeping', 'spokesperson': 'spokes&shy;person', 'whistleblower': 'whistle&shy;blower', 'unprecedented': 'unprece&shy;dented',
       'championship': 'champion&shy;ship', 'determination': 'determi&shy;nation', 'sportsmanship': 'sportsman&shy;ship', 'photographer': 'photog&shy;rapher',
       'heartwarming': 'heart&shy;warming', 'advertisement': 'advertise&shy;ment', 'choreography': 'choreog&shy;raphy', 'entertainment': 'entertain&shy;ment',
       'undergraduate': 'under&shy;graduate', 'listening comprehension': 'listening compre&shy;hension', 'reading comprehension': 'reading compre&shy;hension', 'pronunciation': 'pronunci&shy;ation', 'extracurricular': 'extra&shy;curricular', '[ˏɛkstrəkəˋrɪkjəlɚ]': '[ˏɛkstrəkə<wbr>ˋrɪkjəlɚ]', 'letter of recommendation': 'letter of recommen&shy;dation',
       'sophisticated': 'sophisti&shy;cated', 'extraordinary': 'extraor&shy;dinary', '[ˏɛkstrəˋɔrdəˏnɛri]': '[ˏɛkstrə<wbr>ˋɔrdəˏnɛri]', 'interchangeable': 'interchange&shy;able', '[ˏɪntɚˋtʃendʒəbəl]': '[ˏɪntɚ<wbr>ˋtʃendʒəbəl]', 'inappropriate': 'inappro&shy;priate', 'unreasonable': 'unreason&shy;able', 'straightforward': 'straight&shy;forward', 'comprehensive': 'compre&shy;hensive', 'unacceptable': 'unaccept&shy;able',
       'intermittently': 'intermit&shy;tently', 'simultaneously': 'simulta&shy;neously', 'subsequently': 'subse&shy;quently', 'counterclockwise': 'counter&shy;clockwise', 'unnecessarily': 'unneces&shy;sarily', 'predominantly': 'predomi&shy;nantly', 'comparatively': 'compara&shy;tively', 'systematically': 'system&shy;atically', 'proportionally': 'propor&shy;tionally', 'automatically': 'auto&shy;matically', 'electronically': 'electron&shy;ically', 'independently': 'indepen&shy;dently', 'professionally': 'profes&shy;sionally', 'unexpectedly': 'unex&shy;pectedly', 'consequently': 'conse&shy;quently', '[ˏkaʊntɚˋklɑkwaɪz]': '[ˏkaʊntɚ<wbr>ˋklɑkwaɪz]'}  # 手機寬度放不下的長字：可以斷行的位置
esc = html.escape; OUT = os.path.dirname(SRC)
word = lambda c: c.split('#')[0]
def load(tag):  # -> [(頁標題, [(卡片 id, 第幾句)])]
    G = []
    for l in open(f'{SRC}/books/{tag}.txt', encoding='utf-8'):
        l = l.strip()
        if not l or l[0] in '#%': continue
        t, _, r = l.rpartition(':'); ws = []
        for w in r.split():
            c, _, n = w.replace('~', ' ').partition('@')
            if c not in C and c + '#1' in C: c += '#1'  # 後來才拆卡的字：原本的意思是 #1
            if c not in C: sys.exit(f'{tag}.txt：題庫沒有「{c}」')
            if int(n or 0) >= len(C[c][2]): sys.exit(f'{tag}.txt：「{c}」沒有第 {n} 句')
            ws.append((c, int(n or 0)))
        G.append((t or ' / '.join(dict.fromkeys(word(c) for c, _ in ws)), ws))
    return G

if sys.argv[1:2] == ['--pick']:
    tag = sys.argv[2]; path = f'{SRC}/books/{tag}.txt'
    V = re.compile(r'\b(' + '|'.join(re.escape(word(c)) for c in C if C[c][3] == tag) + r')(s|es|ed|ing)?\b', re.I); out = []
    for l in open(path, encoding='utf-8'):
        if l[0] not in '#%' and l.strip():
            t, _, r = l.strip().rpartition(':'); ws = r.split()
            for i, w in enumerate(ws):
                c = w.replace('~', ' ')
                if '@' in w or c not in C or C[c][3] == tag: continue
                def pts(s): x = re.sub(r'\[.*?\]', '', s); return len({m[0].lower() for m in V.finditer(x)}) - abs(len(x) - 45) / 60
                n = max(range(len(C[c][2])), key=lambda n: pts(C[c][2][n][0])); ws[i] = f'{w}@{n}'; print(ws[i], C[c][2][n][0])
            l = f'{t}: ' + ' '.join(ws) + '\n'
        out.append(l)
    open(path, 'w', encoding='utf-8').writelines(out); sys.exit()

ICON = {}; OWN = {}
for f in sorted(glob.glob(SRC + '/books/icons/*.txt')):
    own = OWN[os.path.basename(f)[:-4]] = {}
    for l in open(f, encoding='utf-8'):
        if l[0] != '#' and '|' in l: c, _, g = l.rstrip('\n').partition('|'); own[c.rstrip('!')] = g; c[-1] == '!' or ICON.setdefault(c, g)  # 卡片後面加 ! ＝只給自己這本用
def icon(c, tag):  # 自己手冊畫的圖優先（同一個字在不同情境可以有不同的圖），沒有才共用別本的
    g = OWN.get(tag, {}).get(c) or ICON.get(c)
    return '' if not g else f'<span class="ic" aria-hidden="true">{f"<svg viewBox=%s0 0 48 48%s>{g}</svg>" % (chr(34), chr(34)) if g[0] == "<" else g}</span>'

if sys.argv[1:2] == ['--icons']:  # 把某個主題用到的圖排成一頁，截圖檢查用
    css = re.search(r'\.ic\{.*?(?=\n/\* 遮)', open(SRC + '/book.template.html', encoding='utf-8').read(), re.S)[0]
    L = [c for _, ws in load(sys.argv[2]) for c, _ in ws]
    open('/tmp/icons.html', 'w', encoding='utf-8').write(f'<meta charset="utf-8"><style>:root{{--acc:#2448d8}}body{{font:12px sans-serif;margin:8px;display:grid;grid-template-columns:repeat(12,1fr);gap:8px}}div{{text-align:center}}{css}.ic{{width:80px;height:80px;margin:auto;font-size:60px;line-height:80px}}</style>'
        + ''.join(f'<div>{icon(c, sys.argv[2])}{esc(c)}<br>{esc(C[c][1])}</div>' for c in L if icon(c, sys.argv[2])))
    print('/tmp/icons.html', sum(icon(c, sys.argv[2]) != '' for c in L), '張，沒有圖：', '、'.join(c for c in L if not icon(c, sys.argv[2]))); sys.exit()

USE = {'S': '＋句子', 'N': '＋名詞或 V-ing', 'V': '＋原形動詞', 'A': '放句首，後面加逗號'}
def notes(tag):  # 功能詞的用法：src/books/notes/＜代號＞.txt，一行「卡片|說明」，開頭的代碼 S N V A 會展開
    p = f'{SRC}/books/notes/{tag}.txt'; N = {}
    for l in open(p, encoding='utf-8') if os.path.exists(p) else []:
        if l[0] == '#' or '|' not in l: continue
        c, _, t = l.strip().partition('|'); a, _, b = t.partition(' '); N[c] = USE[a] + (f'；{b}' if b else '') if a in USE else t
    return N

T = open(SRC + '/book.template.html', encoding='utf-8').read(); items = ''; group = ''; head = ''; nokk = set()
for line in open(SRC + '/words/_tags.txt', encoding='utf-8'):
    if line[0] == '=': group = line[1:].strip()
    if '|' not in line or line[0] == '#': continue
    tag, name = line.strip().split('|')
    if not os.path.exists(f'{SRC}/books/{tag}.txt'): continue
    G = load(tag); NOTE = notes(tag); noic = '% 不放圖' in open(f'{SRC}/books/{tag}.txt', encoding='utf-8').read(); pages = toc = ''; topic = tag != 'confuse'  # 易混淆字是對照用的版面，其他主題是情境分頁
    for n, (t, ws) in enumerate(G):
        t, _, tip = t.partition('｜')
        rows = ''; long = 0
        for c, i in ws:
            h = word(c); p, z, s, *_ = C[c]; en, zh = s[i]; q = c if c in kk.FIX else h; miss = kk.missing(q); nokk |= set(miss)  # 同字不同音的卡（lead#2 鉛）用卡片 id 查
            ph = '' if miss else kk.kk(q); long = max(long, len(h) + len(ph)); plain = re.sub(r'[\[\]]', '', en)
            rows += (f'<div class="row"><b class="w" lang="en">{BRK.get(h, esc(h))}</b><span class="k">{BRK.get(ph, ph)}</span><span class="z"><i>{esc(p)}</i> {esc(z)}</span>{icon(c, tag) if topic and not noic else ""}'
                     f'<button class="say" data-t="{esc(SAY.get(c, SAY.get(h, h)))}" aria-label="唸 {esc(h)}">🔊</button>{f"<p class=u>{esc(NOTE[c])}</p>" if c in NOTE else ""}'
                     f'<button class="ex" data-t="{esc(plain)}"><span lang="en">{re.sub(r"\[(.+?)\]", r"<b>\1</b>", esc(en))}</span><small>{esc(zh)}</small></button></div>')
        pages += f'<section class="{("topic noic" if noic else "topic") if topic else "long" if long > 21 else ""}"><h1>{esc(t)}</h1>{f"<p class=tip>{esc(tip)}</p>" if tip else ""}<div class="grid">{rows}</div></section>'
        toc += f'<button data-n="{n}"><em>{n+1}</em>{esc(t)}</button>'
    page = T.replace('/*PAGES*/', pages).replace('/*TOC*/', toc).replace('/*NAME*/', name).replace('/*KEY*/', tag + '-book')
    open(f'{OUT}/{tag}-book.html', 'w', encoding='utf-8').write(page)
    if group != head: items += f'<h2>{group}</h2>'; head = group
    items += f'<a href="{tag}-book.html">{name}<small>{len(G)} 頁</small></a>'
    L = [c for _, ws in G for c, _ in ws]
    if (x := [c for c in NOTE if c not in L]): print('  ⚠ 有用法但不在手冊：', '、'.join(x))
    print('手冊', name, len(G), '頁', len(L), '字，有圖', sum(icon(c, tag) != '' for c in L))
    if topic:
        if len(set(L)) < len(L): print('  ⚠ 重複：', '、'.join(sorted({c for c in L if L.count(c) > 1})))
        if (x := [c for c in C if tag in C[c][4] and c not in L]): print('  沒收進手冊：', '、'.join(x))
if nokk: print('⚠ 查不到音標（補進 src/kk.py 的 FIX）：', '、'.join(sorted(nokk)))
M = open(SRC + '/handbook.template.html', encoding='utf-8').read()
open(OUT + '/handbook.html', 'w', encoding='utf-8').write(M.replace('/*ITEMS*/', items))

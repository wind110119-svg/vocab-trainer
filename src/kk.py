import cmudict,re
D=cmudict.dict()
M=dict(zip("AA AE AO AW AY B CH D DH EH EY F G HH IH IY JH K L M N NG OW OY P R S SH T TH UH UW V W Y Z ZH".split(),"ɑ æ ɔ aʊ aɪ b tʃ d ð ɛ e f g h ɪ i dʒ k l m n ŋ o ɔɪ p r s ʃ t θ ʊ u v w j z ʒ".split()))
ON={tuple(x.split()) for x in "P R,P L,B R,B L,T R,D R,K R,K L,G R,G L,F R,F L,TH R,SH R,S P,S T,S K,S M,S N,S L,S W,T W,K W,D W,S P R,S T R,S K R,S P L,S K W,K Y,P Y,B Y,M Y,F Y,V Y,HH Y,S P Y,S K Y".split(',')}
# 同形異音或需指定讀音的字：第幾個讀音，或直接寫音標
FIX={'lead':'lid','live':'lɪv','alternate':'ˋɔltɚˏnet','compliment':'ˋkɑmpləmənt','cost':'kɔst','damage':'ˋdæmɪdʒ','hire':'haɪr','tired':'taɪrd',
'used':'just','personal':'ˋpɝsənəl','refuse':'rɪˋfjuz','your':'jʊr','every':'ˋɛvri','everyday':'ˋɛvrɪˋde','research':'rɪˋsɝtʃ','remind':'rɪˋmaɪnd',
'especially':'əˋspɛʃəli','ideal':'aɪˋdiəl','ensure':'ɪnˋʃʊr','stationary':'ˋsteʃənˏɛri','stationery':'ˋsteʃənˏɛri','advice':'ədˋvaɪs','advise':'ədˋvaɪz','accept':'əkˋsɛpt',
'engineer':'ˏɛndʒəˋnɪr','lightweight':'ˋlaɪtˏwet','interpolation':'ɪnˏtɝpəˋleʃən','overheat':'ˏovɚˋhit','compact':'kəmˋpækt','toolbox':'ˋtulˏbɑks',
'3d':'ˋθriˋdi','actuation':'ˏæktʃuˋeʃən','bushing':'ˋbʊʃɪŋ','cantilever':'ˋkæntəˏlivɚ','chamfer':'ˋtʃæmfɚ','encoder':'ɛnˋkodɚ','flexure':'ˋflɛkʃɚ','gusset':'ˋgʌsɪt',
'keyway':'ˋkiˏwe','misalignment':'ˏmɪsəˋlaɪnmənt','preload':'ˋpriˏlod','reducer':'rɪˋdusɚ','runout':'ˋrʌnˏaʊt','spline':'splaɪn','stiction':'ˋstɪkʃən','threadlocker':'ˋθrɛdˏlɑkɚ',
'plc':'ˋpiˋɛlˋsi','cavitation':'ˏkævəˋteʃən','clevis':'ˋklɛvɪs','degrease':'diˋgris','intensifier':'ɪnˋtɛnsəˏfaɪɚ','kink':'kɪŋk','poppet':'ˋpɑpɪt','pulsation':'pʌlˋseʃən','solenoid':'ˋsoləˏnɔɪd','strainer':'ˋstrenɚ','trunnion':'ˋtrʌnjən',
'telescopic':'ˏtɛləˋskɑpɪk','actuate':'ˋæktʃuˏet','actuator':'ˋæktʃuˏetɚ','silencer':'ˋsaɪlənsɚ','gripper':'ˋgrɪpɚ','refill':'riˋfɪl','fluid':'ˋfluɪd','two-way':'ˋtuˋwe','airtight':'ˋɛrˏtaɪt','pinhole':'ˋpɪnˏhol','backup':'ˋbækˏʌp','forklift':'ˋfɔrkˏlɪft','outlet':'ˋaʊtˏlɛt','inlet':'ˋɪnˏlɛt',
'anodizing':'ˋænəˏdaɪzɪŋ','callout':'ˋkɔlˏaʊt','centerline':'ˋsɛntɚˏlaɪn','circularity':'ˏsɝkjəˋlærəti','concentricity':'ˏkɑnsɛnˋtrɪsəti','counterbore':'ˋkaʊntɚˏbɔr','countersink':'ˋkaʊntɚˏsɪŋk','cylindricity':'ˏsɪlɪnˋdrɪsəti','deburr':'diˋbɝ','dimensioning':'dɪˋmɛnʃənɪŋ','ecn':'ˋiˋsiˋɛn','gd&t':'ˋdʒiˋdiənˋti','isometric':'ˏaɪsəˋmɛtrɪk','keyseat':'ˋkiˏsit','knurl':'nɝl','orthographic':'ˏɔrθəˋgræfɪk','perpendicularity':'ˏpɝpənˏdɪkjəˋlærəti','r&d':'ˋɑrənˋdi','redline':'ˋrɛdˏlaɪn','roundness':'ˋraʊndnɪs','spotface':'ˋspɑtˏfes','straightness':'ˋstretnɪs','weldment':'ˋwɛldmənt','wireframe':'ˋwaɪrˏfrem',
'convert':'kənˋvɝt','fillet':'ˋfɪlɪt','offset':'ˋɔfˏsɛt','undo':'ʌnˋdu','auxiliary':'ɔgˋzɪljəri','engineering':'ˏɛndʒəˋnɪrɪŋ',
'breadboard':'ˋbrɛdˏbɔrd','conformal':'kənˋfɔrməl','contactor':'ˋkɑnˏtæktɚ','desolder':'diˋsɑdɚ','ethercat':'ˋiθɚˏkæt','ferrule':'ˋfɛrəl','fiducial':'fəˋduʃəl','fieldbus':'ˋfildˏbʌs','hmi':'ˋetʃˋɛmˋaɪ','i/o':'ˋaɪˋo','inrush':'ˋɪnˏrʌʃ','inverter':'ɪnˋvɝtɚ','lockout/tagout':'ˋlɑkˏaʊt ˋtægˏaʊt','microcontroller':'ˋmaɪkrokənˏtrolɚ','multimeter':'ˋmʌltəˏmitɚ',
'optocoupler':'ˋɑptoˏkʌplɚ','overcurrent':'ˋovɚˏkɝənt','overvoltage':'ˋovɚˏvoltədʒ','undervoltage':'ˋʌndɚˏvoltədʒ','photodiode':'ˏfotoˋdaɪod','pid':'ˋpiˋaɪˋdi','piezo':'piˋezo','polyimide':'ˏpɑliˋɪmaɪd','potentiometer':'pəˏtɛnʃiˋɑmətɚ','reflow':'ˋriˏflo','resistivity':'ˏrizɪsˋtɪvəti','scada':'ˋskedə','setpoint':'ˋsɛtˏpɔɪnt','silkscreen':'ˋsɪlkˏskrin','stator':'ˋstetɚ','swappable':'ˋswɑpəbəl','thermocouple':'ˋθɝməˏkʌpəl','varistor':'vəˋrɪstɚ',
'live wire':'ˋlaɪv ˋwaɪɚ','lead-free':'ˋlɛdˋfri','UPS':'ˋjuˋpiˋɛs','LED':'ˋɛlˋiˋdi','aoi':'ˋeˋoˋaɪ','rohs':'ˋrohɔs','disconnect':'ˏdɪskəˋnɛkt','fluctuate':'ˋflʌktʃuˏet','interlock':'ˋɪntɚˏlɑk','unplug':'ʌnˋplʌg','electrostatic':'ɪˏlɛktroˋstætɪk','electromagnetic':'ɪˏlɛktromægˋnɛtɪk','sensitivity':'ˏsɛnsəˋtɪvəti','modulate':'ˋmɑdʒəˏlet','settling':'ˋsɛtlɪŋ','electronic':'ɪˏlɛkˋtrɑnɪk','electronics':'ɪˏlɛkˋtrɑnɪks','visual':'ˋvɪʒuəl','phosphor':'ˋfɑsfɚ','input':'ˋɪnˏpʊt',
'lead#2':'lɛd','acid':'ˋæsɪd','liquid':'ˋlɪkwɪd','combustible':'kəmˋbʌstəbəl','deionized':'diˋaɪəˏnaɪzd','diesel':'ˋdizəl','electrolysis':'ɪˏlɛkˋtrɑləsɪs','electrolyte':'ɪˋlɛktrəˏlaɪt','embrittlement':'ɪmˋbrɪtəlmənt','emissivity':'ˏɛmɪˋsɪvəti','emulsify':'ɪˋmʌlsəˏfaɪ','etchant':'ˋɛtʃənt','hydrochloric':'ˏhaɪdrəˋklɔrɪk','hydrofluoric':'ˏhaɪdrəˋflʊrɪk','hydrolysis':'haɪˋdrɑləsɪs','isopropyl':'ˏaɪsəˋpropəl','osmosis':'ɑzˋmosɪs','passivation':'ˏpæsəˋveʃən','photoresist':'ˏfotorɪˋzɪst','refractive':'rɪˋfræktɪv','restricted':'rɪˋstrɪktɪd','retardant':'rɪˋtɑrdənt','silane':'ˋsɪlen','soft':'sɔft','sublimate':'ˋsʌbləˏmet','synthesis':'ˋsɪnθəsɪs','titration':'taɪˋtreʃən','transmit':'trænsˋmɪt','transmittance':'trænsˋmɪtəns','urea':'jʊˋriə','voc':'ˋviˋoˋsi','wastewater':'ˋwestˏwɔtɚ',
'bisect':'baɪˋsɛkt','centripetal':'sɛnˋtrɪpətəl','compressible':'kəmˋprɛsəbəl','cosine':'ˋkosaɪn','dimensionless':'dɪˋmɛnʃənlɪs','equilateral':'ˏikwəˋlætərəl','hypotenuse':'haɪˋpɑtəˏnus','refraction':'rɪˋfrækʃən','semicircle':'ˋsɛmɪˏsɝkəl','trapezoid':'ˋtræpəˏzɔɪd','trigonometry':'ˏtrɪgəˋnɑmətri','arithmetic':'əˋrɪθməˏtɪk','contract#2':'kənˋtrækt','probability':'ˏprɑbəˋbɪləti','three-dimensional':'ˏθridɪˋmɛnʃənəl','even':'ˋivən','ballpark':'ˋbɔlˏpɑrk','laminar':'ˋlæmənɚ','hertz':'hɝts','gravitational':'ˏgrævəˋteʃənəl','uncertainty':'ʌnˋsɝtənti','precision':'prɪˋsɪʒən','convex':'ˋkɑnvɛks','concave':'ˋkɑnkev','intercept':'ˋɪntɚˏsɛpt','centrifugal':'sɛnˋtrɪfjəgəl','acceleration':'ækˏsɛləˋreʃən','outlier':'ˋaʊtˏlaɪɚ','horsepower':'ˋhɔrsˏpaʊɚ','circumference':'sɚˋkʌmfərəns',
'aspheric':'eˋsfɛrɪk','autofocus':'ˋɔtoˏfokəs','bandpass':'ˋbændˏpæs','borescope':'ˋbɔrˏskop','chromatic':'kroˋmætɪk','cladding':'ˋklædɪŋ','co2':'ˋsiˋoˋtu','collimate':'ˋkɑləˏmet','colorimeter':'ˏkʌləˋrɪmətɚ','confocal':'kɑnˋfokəl','crosshair':'ˋkrɔsˏhɛr','diffuser':'dɪˋfjuzɚ','expander':'ɪkˋspændɚ','femtosecond':'ˋfɛmtoˏsɛkənd','galvanometer':'ˏgælvəˋnɑmətɚ','germanium':'dʒɚˋmeniəm','grayscale':'ˋgreˏskel','kerf':'kɝf','lidar':'ˋlaɪdɑr','rangefinder':'ˋrendʒˏfaɪndɚ','reflectivity':'ˏriflɛkˋtɪvəti','refract':'rɪˋfrækt','specular':'ˋspɛkjəlɚ','telecentric':'ˏtɛləˋsɛntrɪk','ultrafast':'ˏʌltrəˋfæst','viewport':'ˋvjuˏpɔrt','vignetting':'vɪnˋjɛtɪŋ','wavefront':'ˋwevˏfrʌnt','waveplate':'ˋwevˏplet','illuminate':'ɪˋluməˏnet','illumination':'ɪˏluməˋneʃən','diverge':'daɪˋvɝdʒ','close-up':'ˋklosˏʌp','ablation':'æbˋleʃən','coaxial':'koˋæksiəl','tissue':'ˋtɪʃu',
'anisotropic':'ˏænaɪsəˋtrɑpɪk','austenite':'ˋɔstəˏnaɪt','biocompatible':'ˏbaɪokəmˋpætəbəl','brazing':'ˋbrezɪŋ','carburize':'ˋkɑrbjəˏraɪz','compressive':'kəmˋprɛsɪv','decarburization':'diˏkɑrbjərəˋzeʃən','delamination':'diˏlæməˋneʃən','flexural':'ˋflɛkʃərəl','graphene':'ˋgræfin','hardenability':'ˏhɑrdənəˋbɪləti','isotropic':'ˏaɪsəˋtrɑpɪk','machinability':'məˏʃinəˋbɪləti','martensite':'ˋmɑrtənˏzaɪt','metallography':'ˏmɛtəˋlɑgrəfi','metallurgist':'ˋmɛtəˏlɝdʒɪst','microcrack':'ˋmaɪkroˏkræk','microstructure':'ˋmaɪkroˏstrʌktʃɚ','nanoparticle':'ˋnænoˏpɑrtɪkəl','nanotube':'ˋnænoˏtub','necking':'ˋnɛkɪŋ','nitriding':'ˋnaɪtraɪdɪŋ','nondestructive':'ˏnɑndɪˋstrʌktɪv','outgassing':'ˋaʊtˏgæsɪŋ','pearlite':'ˋpɝlaɪt','peening':'ˋpinɪŋ','polycarbonate':'ˏpɑlɪˋkɑrbənɪt','polycrystalline':'ˏpɑlɪˋkrɪstəlɪn','porosity':'pəˋrɑsəti','preheat':'priˋhit','prepreg':'ˋpriˏprɛg','recrystallization':'riˏkrɪstələˋzeʃən','sinter':'ˋsɪntɚ','solidification':'səˏlɪdəfəˋkeʃən','spalling':'ˋspɔlɪŋ','superalloy':'ˋsupɚˏælɔɪ','thermoset':'ˋθɝməˏsɛt','viscoelastic':'ˏvɪskoɪˋlæstɪk','weldability':'ˏwɛldəˋbɪləti','zirconia':'zɚˋkoniə',
'concrete':'ˋkɑnkrit','dislocation':'ˏdɪsloˋkeʃən','impact strength':'ˋɪmpækt strɛŋkθ','deform':'dɪˋfɔrm','modulus':'ˋmɑdʒələs','crystalline':'ˋkrɪstəlɪn','aramid':'ˋærəmɪd','raw':'rɔ','report':'rɪˋpɔrt','transparent':'trænsˋpɛrənt','refractory':'rɪˋfræktəri','piezoelectric':'piˏezoɪˋlɛktrɪk','ductility':'dʌkˋtɪləti','breakdown':'ˋbrekˏdaʊn','electroplating':'ɪˋlɛktroˏpletɪŋ',
'assignee':'ˏæsəˋni','reproducible':'ˏriprəˋdusəbəl','teardown':'ˋtɛrˏdaʊn','usability':'ˏjuzəˋbɪləti',
'researcher':'rɪˋsɝtʃɚ','record#2':'ˋrɛkɚd','simulate':'ˋsɪmjəˏlet','abstract':'ˋæbstrækt','invalid':'ɪnˋvælɪd','durability':'ˏdʊrəˋbɪləti','interpolate':'ɪnˋtɝpəˏlet','optimization':'ˏɑptəməˋzeʃən','validate':'ˋvæləˏdet','cause':'kɔz','refine':'rɪˋfaɪn','regression':'rɪˋgrɛʃən','significant':'sɪgˋnɪfəkənt','reduction':'rɪˋdʌkʃən','breakthrough':'ˋbrekˏθru','brainstorm':'ˋbrenˏstɔrm','benchmark':'ˋbɛntʃˏmɑrk','baseline':'ˋbesˏlaɪn','know-how':'ˋnoˏhaʊ','milestone':'ˋmaɪlˏston','roadmap':'ˋrodˏmæp','setback':'ˋsɛtˏbæk','kickoff':'ˋkɪkˏɔf','trade-off':'ˋtredˏɔf','startup':'ˋstɑrtˏʌp','notebook':'ˋnotˏbʊk','trademark':'ˋtredˏmɑrk','keyword':'ˋkiˏwɝd','lawsuit':'ˋlɔˏsut','mock-up':'ˋmɑkˏʌp','exclusive':'ɪkˋsklusɪv','prototyping':'ˋprotəˏtaɪpɪŋ'}
def one(w):
    if w in FIX and isinstance(FIX[w],str): return FIX[w]
    p=[]
    q=D[w][0]
    for i,x in enumerate(q):  # 弱音 ɚ 後接母音時寫成 ər
        p+=['AH0','R'] if x=='ER0' and i+1<len(q) and q[i+1][-1].isdigit() else [x]
    v=[i for i,x in enumerate(p) if x[-1].isdigit()]
    st={}
    for n,i in enumerate(v):
        if n==0: st[i]=0;continue
        a=v[n-1]+1; c=p[a:i]; k=0
        while k<len(c) and not (len(c)-k==1 and c[k]!='NG' or tuple(c[k:]) in ON): k+=1
        st[i]=a+k
    mark={st[i]:{'1':'ˋ','2':'ˏ'}.get(p[i][-1],'') for i in v} if len(v)>1 else {}
    pr=[n for n,i in enumerate(v) if p[i][-1]=='1']
    for n,i in enumerate(v):  # 緊鄰主重音的次重音不標
        if p[i][-1]=='2' and any(abs(n-m)==1 for m in pr): mark[st[i]]=''
    o=''
    for i,x in enumerate(p):
        b=x.rstrip('012'); s=x[-1]
        o+=mark.get(i,'')+({'AH':'ə' if s=='0' else 'ʌ','ER':'ɚ' if s=='0' else 'ɝ'}.get(b) or M[b])
    return o
def known(x): return x in D or x in FIX
def missing(w): return [x for x in parts(w) if not known(x)]
def parts(w): return [w] if w in FIX else [w.lower()] if known(w.lower()) else [y for x in w.lower().split() for y in ([x] if known(x) else x.split('-')) if y]
def kk(w): return '['+' '.join(one(x) for x in parts(w))+']'

from customtkinter import *
from PIL import Image

win = CTk()
win.geometry('600x600')
win.title('Effect Structures')

label = CTkLabel(win, text='Pick an Effect!', font=('Arial', 14, 'bold'))
label.grid(row=0,column=2,columnspan=3,pady=20,padx=10)


def btn_1_click():
    global leng
    if leng=='eng':
        label_text.configure(text='''Fire: is the rapid oxidation of a fuel 
        in the exothermic chemical process of combustion, releasing heat, light, 
        and various reaction products. Flames, the most visible portion of the fire, 
        are produced in the combustion reaction when the fuel reaches its 
        ignition point temperature.''')
    elif leng=="uk":
        label_text.configure(text='''Вогонь: це швидке окислення палива в
        екзотермічному хімічному процесі горіння,  що вивільняє тепло, світло
        та різні продукти реакції. Полум'я, найпомітніша частина вогню, утворюється
        в реакції горіння, коли паливо досягає температури точки займання.''')
img1= Image.open('fire3.jpg')
img_ctk1 = CTkImage(light_image=img1, size=(100, 100))
btn_1 = CTkButton(win, text='Fire',width=100,image=img_ctk1,command=btn_1_click)
btn_1.grid(row=1,column=1,pady=20,padx=10)

def btn_2_click():
    global leng
    if leng=='eng':
        label_text.configure(text='''Water: is the liquid that descends from the clouds as rain, 
    forms streams, lakes, and seas. it's a major constituent of all living matter 
    and that when pure is an odorless, tasteless, and very slightly compressible.
    liquid oxide of hydrogen H2O which appears bluish in thick layers, 
    it freezes at 0°C and boils at 100°C.''')
    elif leng=="uk":
        label_text.configure(text='''Вода: це рідина, яка спускається з хмар у вигляді дощу,
    утворює струмки, озера та моря. Вона є основним компонентом усієї живої матерії,
    і в чистому вигляді є без запаху, без смаку та дуже слабо стискається.
    рідкий оксид водню H2O, який у товстих шарах має синюватий колір, він замерзає
    при 0°C і кипить при 100°C.''')
img2= Image.open('water5.jpg')
img_ctk2 = CTkImage(light_image=img2, size=(100, 100))
btn_2 = CTkButton(win, text='Water',width=100,image=img_ctk2,command=btn_2_click)
btn_2.grid(row=1, column=2,pady=20,padx=10)

def btn_3_click():
    global leng
    if leng=='eng':
        label_text.configure(text='''Acid: A chemical that gives off tons in water 
        and forms salts by combining with certain metals. Which also has different types.
        Acids have a sour taste and turn certain dyes red. Some acids made by the body,
        such as gastric acid, can help organs work the way they should.
        An example of an acid is hydrochloric acid.''')
    elif leng=="uk":
        label_text.configure(text='''Кислота: хімічна речовина, яка у воді виділяє тони
        та утворює солі, з'єднуючись з певними металами. Яка також має різні типи.
        Кислоти мають кислий смак і забарвлюють певні барвники в червоний колір.
        Деякі кислоти, що виробляються організмом, такі як шлункова кислота, 
        можуть допомогти органам працювати належним чином. Прикладом кислоти є 
        хлоридна кислота.''')
img3= Image.open('acid5.jpg')
img_ctk3 = CTkImage(light_image=img3, size=(100, 100))
btn_3 = CTkButton(win, text='Acid',width=100,image=img_ctk3,command=btn_3_click)
btn_3.grid(row=1,column=3,pady=20,padx=10)

def btn_4_click():
    global leng
    if leng=='eng':
        label_text.configure(text='''Lava: is molten or partially molten rock (magma) 
        that has been expelled from the interior of a terrestrial planet 
        (such as Earth) or a moon onto its surface. Lava may be erupted at a volcano
        or through a fracture in the crust, on land or underwater, 
        usually at temperatures from 800 to 1,200 °C (1,470 to 2,190 °F).''')
    elif leng=="uk":
        label_text.configure(text='''Лава: це розплавлена ​​або частково розплавлена ​​гірська порода
        (магма) яка була викинута з надр планети земного типу (наприклад, Землі) або місяця
        на її поверхню. Лава може вивергатися на вулкані або через розлом у земній корі, на суші
        або під водою, зазвичай при температурі від 800 до 1200 °C (від 1470 до 2190 °F).''')
img4= Image.open('lava.jpg')
img_ctk4 = CTkImage(light_image=img4, size=(100, 100))
btn_4 = CTkButton(win, text='Lava',width=100,image=img_ctk4,command=btn_4_click)
btn_4.grid(row=2, column=1,pady=20,padx=10)

def btn_5_click():
    global leng
    if leng=='eng':
        label_text.configure(text='''Night: the time between sunset and sunrise 
    while it is dark outside. it has long been a symbol of mystery, darkness, 
    and the unknown. It holds a significant place in literature, art, and culture,
    often representing a time of introspection, transformation, and revelation.''')
    elif leng=="uk":
        label_text.configure(text='''Ніч: час між заходом і сходом сонця коли надворі темно.
     Вона здавна є символом таємниці, темряви та невідомого.
     Вона займає значне місце в літературі, мистецтві та культурі,
    часто уособлюючи час самоаналізу, трансформації та одкровення.''')
img5= Image.open('night.jpg')
img_ctk5 = CTkImage(light_image=img5, size=(100, 100))
btn_5 = CTkButton(win, text='Night',width=100,image=img_ctk5,command=btn_5_click)
btn_5.grid(row=2,column=2,pady=20,padx=10)

def btn_6_click():
    global leng
    if leng=='eng':
        label_text.configure(text='''Plasma: is a state of matter along with solids,
        liquids and gases. When a neutral gas is heated such that some of the electrons
        are freed from the atoms or molecules, it changes state and becomes a plasma.
        It consists of a partially-ionized gas, containing ions, electrons, 
        and neutral atoms.''')
    elif leng=="uk":
        label_text.configure(text='''Плазма: це стан речовини разом із твердими тілами, рідинами та газами.
        Коли нейтральний газ нагрівається таким чином, що деякі електрони звільняються від атомів
        або молекул, він змінює стан і перетворюється на плазму. Вона складається з частково
        іонізованого газу, що містить іони, електрони, та нейтральні атоми.''')
img6= Image.open('plasma2.jpg')
img_ctk6 = CTkImage(light_image=img6, size=(100, 100))
btn_6 = CTkButton(win, text='Plasma',width=100,image=img_ctk6,command=btn_6_click)
btn_6.grid(row=2, column=3,pady=20,padx=10)

leng='eng'
def ENG_UK():
    global leng
    leng="uk"

def UK_ENG():
    global leng
    leng="eng"

img_UK= Image.open('uk2.jpg')
img_ctk7 = CTkImage(light_image=img_UK, size=(70, 40))
btn_UK = CTkButton(win, text='Переключити На Українську', width=70,image=img_ctk7,command=ENG_UK)
btn_UK.grid(row=3,column=1,pady=20,padx=10)

img_ENG= Image.open('greatbritain.jpg')
img_ctk8 = CTkImage(light_image=img_ENG, size=(70, 40))
btn_ENG = CTkButton (win, text='Switch To English', width=70,image=img_ctk8,command=UK_ENG)
btn_ENG.grid(row=3,column=2,pady=20,padx=10)

label_text = CTkLabel(win, text='''There's supposed to be the text you're gonna see!
Тут повинен бути текст який ти побачиш!''', font=('Arial', 14, 'bold'))
label_text.grid(row=4,column=1,columnspan=3,pady=20,padx=10)

win.mainloop()
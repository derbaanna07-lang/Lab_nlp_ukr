import pymorphy3
import re

# Ініціалізація морфологічного аналізатора
morph = pymorphy3.MorphAnalyzer(lang='uk')

def get_nouns_from_text(text):
    if not text or not isinstance(text, str):
        raise ValueError("Текст не може бути порожнім.")

    tokens = re.findall(r'\w+|[^\w\s]|\s+', text, re.UNICODE)
    highlight_data = []
    found_nouns = set()

    for token in tokens:
        if token.isspace():
            highlight_data.append((token, None))
            continue
            
        if token.isalnum():
            parsed = morph.parse(token)[0]
            
            # Якщо найкращий варіант — це іменник, то беремо його
            if 'NOUN' in parsed.tag:
                highlight_data.append((token, "Іменник"))
                found_nouns.add(parsed.normal_form)
            else:
                highlight_data.append((token, None))
        else:
            highlight_data.append((token, None))
            
    return highlight_data, sorted(list(found_nouns))

def determine_declension_group(parsed):
    """Визначає відміну та групу."""
    gender = parsed.tag.gender
    word = parsed.normal_form
    tag = parsed.tag
    
    declension = "Невизначено"
    group = "Невизначено"

    # Відміни
    if 'NOUN' in tag:
        if (gender in ['femn', 'masc']) and word.endswith(('а', 'я')):
            declension = "I відміна"
        elif (gender == 'masc' and not word.endswith(('а', 'я'))) or \
             (gender == 'neut' and word.endswith(('о', 'е', 'я'))):
             declension = "II відміна"
        elif gender == 'femn' and not word.endswith(('а', 'я')):
             declension = "III відміна"
        elif gender == 'neut' and word.endswith(('а', 'я')):
             declension = "IV відміна"

    # Групи 
    if word.endswith(('а', 'я', 'о', 'е', 'і', 'у', 'ю')):
        stem = word[:-1]
    else:
        stem = word
        
    last_char = stem[-1] if stem else ''
    
    if last_char in ['ш', 'ч', 'ж', 'дж']:
        group = "Мішана"
    elif last_char in ['ь', 'й', 'я', 'ю', 'є', 'ї'] or word.endswith('я'):
        group = "М'яка"
    else:
        group = "Тверда"

    return declension, group

def analyze_specific_noun(word):
    if not word:
        return "Слово не обрано."

    parses = morph.parse(word)
    
    # Сортування: іменники вище, неістоти вище (стандартна логіка)
    parses.sort(key=lambda p: (
        'NOUN' in p.tag,      
        'inan' in p.tag,      
        p.score               
    ), reverse=True)

    parsed = parses[0]
    
    if 'NOUN' not in parsed.tag:
        return f"Слово '{word}' у словнику визначено як {parsed.tag.POS} (не іменник)."

    # Рід
    gender_map = {'masc': 'Чоловічий', 'femn': 'Жіночий', 'neut': 'Середній', 'ms-f': 'Спільний'}
    number_map = {'sing': 'Однина', 'plur': 'Множина'}
    case_map = {
        'nomn': 'Називний', 'gent': 'Родовий', 'datv': 'Давальний', 
        'accs': 'Знахідний', 'ablt': 'Орудний', 'loct': 'Місцевий', 'voct': 'Кличний'
    }

    gender = gender_map.get(parsed.tag.gender, 'Невизначено')
    
    number = number_map.get(parsed.tag.number)
    if not number:
        if 'Pltm' in parsed.tag:
            number = "Тільки множина"
        elif 'Sgtm' in parsed.tag:
            number = "Тільки однина"
        else:
            number = "-"

    case = case_map.get(parsed.tag.case, '-')

    abstract_suffixes = ('ість', 'ння', 'ття', 'ство', 'ізм', 'ція')
    has_abstract_suffix = parsed.normal_form.endswith(abstract_suffixes)

    if has_abstract_suffix:
        abstract_str = "Абстрактний"
    else:
        abstract_str = "Конкретний"

    declension, group = determine_declension_group(parsed)

    return (
        f"🔎 АНАЛІЗ СЛОВА: {word.upper()}\n"
        f"========================\n"
        f"📖 Початкова форма: {parsed.normal_form}\n\n"
        f"1. МОРФОЛОГІЯ:\n"
        f"   • Рід:      {gender}\n"
        f"   • Число:    {number}\n"
        f"   • Відмінок: {case}\n\n"
        f"2. СЕМАНТИКА:\n"
        f"   • Тип:      {abstract_str}\n\n"
        f"3. КЛАСИФІКАЦІЯ:\n"
        f"   • Відміна:  {declension}\n"
        f"   • Група:    {group}"
    )
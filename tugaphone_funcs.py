"""مولّد تلقائياً — مكتبة tugaphone لـ APL.

مكتبة tugaphone للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tugaphone، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TUGAPHONE_FUNCS = {
    "توجافون_اكسينت_اكسينت_وفيرلي": "tugaphone.accent.AccentOverlay",
    "توجافون_اكسينت_اكسينت_وفيرلي_إلى_جسون": "tugaphone.accent.AccentOverlay.to_json",
    "توجافون_اكسينت_اكسينت_وفيرلي_إلى_قاموس": "tugaphone.accent.AccentOverlay.to_dict",
    "توجافون_اكسينت_اكسينت_وفيرلي_ابلي": "tugaphone.accent.AccentOverlay.apply",
    "توجافون_اكسينت_اكسينت_وفيرلي_فروم_جسون": "tugaphone.accent.AccentOverlay.from_json",
    "توجافون_اكسينت_اكسينت_وفيرلي_فروم_قاموس": "tugaphone.accent.AccentOverlay.from_dict",
    "توجافون_اكسينت_ترانسفورم": "tugaphone.accent.Transform",
    "توجافون_اكسينت_ترانسفورم_إلى_قاموس": "tugaphone.accent.Transform.to_dict",
    "توجافون_اكسينت_ترانسفورم_ابلي": "tugaphone.accent.Transform.apply",
    "توجافون_اكسينت_ترانسفورم_فروم_قاموس": "tugaphone.accent.Transform.from_dict",
    "توجافون_اكسينت_ريسبيل": "tugaphone.accent.respell",
    "توجافون_اكسينت_ريسبيل_رول": "tugaphone.accent.RespellRule",
    "توجافون_اكسينت_ريسبيل_رول_مطابقات": "tugaphone.accent.RespellRule.matches",
    "توجافون_اكسينت_ريسبيل_كلمة": "tugaphone.accent.respell_word",
    "توجافون_اكسينت_فورك_اكسينت": "tugaphone.accent.force_accent",
    "توجافون_توجا_فونيميزير": "tugaphone.TugaPhonemizer",
    "توجافون_توجا_فونيميزير_فورك_اكسينت": "tugaphone.TugaPhonemizer.force_accent",
    "توجافون_توجا_فونيميزير_فونيميز_سينتينك": "tugaphone.TugaPhonemizer.phonemize_sentence",
    "توجافون_توجا_فونيميزير_هل_سوبورتيد": "tugaphone.TugaPhonemizer.is_supported",
    "توجافون_توكينيزير_بروناونسيس_كو_جو_و": "tugaphone.tokenizer.pronounces_qu_gu_u",
    "توجافون_توكينيزير_جرافيم_توكين": "tugaphone.tokenizer.GraphemeToken",
    "توجافون_توكينيزير_جرافيم_توكين_التالي_جرافيم": "tugaphone.tokenizer.GraphemeToken.next_grapheme",
    "توجافون_توكينيزير_جرافيم_توكين_التالي_سيلابل": "tugaphone.tokenizer.GraphemeToken.next_syllable",
    "توجافون_توكينيزير_جرافيم_توكين_بارينت_سيلابل": "tugaphone.tokenizer.GraphemeToken.parent_syllable",
    "توجافون_توكينيزير_جرافيم_توكين_بارينت_سينتينك": "tugaphone.tokenizer.GraphemeToken.parent_sentence",
    "توجافون_توكينيزير_جرافيم_توكين_بريف_جرافيم": "tugaphone.tokenizer.GraphemeToken.prev_grapheme",
    "توجافون_توكينيزير_جرافيم_توكين_بريف_سيلابل": "tugaphone.tokenizer.GraphemeToken.prev_syllable",
    "توجافون_توكينيزير_جرافيم_توكين_تريجيرس_بالاتاليزاتيون": "tugaphone.tokenizer.GraphemeToken.triggers_palatalization",
    "توجافون_توكينيزير_جرافيم_توكين_سيلابل_بوسيتيون": "tugaphone.tokenizer.GraphemeToken.syllable_position",
    "توجافون_توكينيزير_جرافيم_توكين_فونولوجيكال_ويغت": "tugaphone.tokenizer.GraphemeToken.phonological_weight",
    "توجافون_توكينيزير_جرافيم_توكين_نورماليزيد": "tugaphone.tokenizer.GraphemeToken.normalized",
    "توجافون_توكينيزير_جرافيم_توكين_هل_ارتشيسم": "tugaphone.tokenizer.GraphemeToken.is_archaism",
    "توجافون_توكينيزير_جرافيم_توكين_هل_بالاتال": "tugaphone.tokenizer.GraphemeToken.is_palatal",
    "توجافون_توكينيزير_جرافيم_توكين_هل_تريجراف": "tugaphone.tokenizer.GraphemeToken.is_trigraph",
    "توجافون_توكينيزير_جرافيم_توكين_هل_تريفثونج": "tugaphone.tokenizer.GraphemeToken.is_triphthong",
    "توجافون_توكينيزير_جرافيم_توكين_هل_ديجراف": "tugaphone.tokenizer.GraphemeToken.is_digraph",
    "توجافون_توكينيزير_جرافيم_توكين_هل_ديفثونج": "tugaphone.tokenizer.GraphemeToken.is_diphthong",
    "توجافون_توكينيزير_جرافيم_توكين_هل_ريسينج_ديفثونج": "tugaphone.tokenizer.GraphemeToken.is_rising_diphthong",
    "توجافون_توكينيزير_جرافيم_توكين_هل_فالينج_ديفثونج": "tugaphone.tokenizer.GraphemeToken.is_falling_diphthong",
    "توجافون_توكينيزير_جرافيم_توكين_هل_فوريجن_ديجراف": "tugaphone.tokenizer.GraphemeToken.is_foreign_digraph",
    "توجافون_توكينيزير_جرافيم_توكين_هل_فويل_جرافيم": "tugaphone.tokenizer.GraphemeToken.is_vowel_grapheme",
    "توجافون_توكينيزير_جرافيم_توكين_هل_كونسونانت_جرافيم": "tugaphone.tokenizer.GraphemeToken.is_consonant_grapheme",
    "توجافون_توكينيزير_جرافيم_توكين_هل_كونسونانت_هياتوس": "tugaphone.tokenizer.GraphemeToken.is_consonant_hiatus",
    "توجافون_توكينيزير_جرافيم_توكين_هل_ناسال": "tugaphone.tokenizer.GraphemeToken.is_nasal",
    "توجافون_توكينيزير_جرافيم_توكين_هل_ناسال_ديفثونج": "tugaphone.tokenizer.GraphemeToken.is_nasal_diphthong",
    "توجافون_توكينيزير_جرافيم_توكين_هل_ورال_ديفثونج": "tugaphone.tokenizer.GraphemeToken.is_oral_diphthong",
    "توجافون_توكينيزير_جرافيم_توكين_يبا": "tugaphone.tokenizer.GraphemeToken.ipa",
    "توجافون_توكينيزير_جرافيم_توكين_يملك_بريماري_ستريس": "tugaphone.tokenizer.GraphemeToken.has_primary_stress",
    "توجافون_توكينيزير_جرافيم_توكين_يملك_سيكونداري_ستريس": "tugaphone.tokenizer.GraphemeToken.has_secondary_stress",
    "توجافون_توكينيزير_جرافيم_توكين_يملك_كومبليكس_ونسيت": "tugaphone.tokenizer.GraphemeToken.has_complex_onset",
    "توجافون_توكينيزير_حرف_توكين": "tugaphone.tokenizer.CharToken",
    "توجافون_توكينيزير_حرف_توكين_التالي_حرف": "tugaphone.tokenizer.CharToken.next_char",
    "توجافون_توكينيزير_حرف_توكين_بارينت_سيلابل": "tugaphone.tokenizer.CharToken.parent_syllable",
    "توجافون_توكينيزير_حرف_توكين_بارينت_سينتينك": "tugaphone.tokenizer.CharToken.parent_sentence",
    "توجافون_توكينيزير_حرف_توكين_بارينت_كلمة": "tugaphone.tokenizer.CharToken.parent_word",
    "توجافون_توكينيزير_حرف_توكين_بريف_حرف": "tugaphone.tokenizer.CharToken.prev_char",
    "توجافون_توكينيزير_حرف_توكين_بلاك_من_ارتيكولاتيون": "tugaphone.tokenizer.CharToken.place_of_articulation",
    "توجافون_توكينيزير_حرف_توكين_فويسينج": "tugaphone.tokenizer.CharToken.voicing",
    "توجافون_توكينيزير_حرف_توكين_فويل_باكنيس": "tugaphone.tokenizer.CharToken.vowel_backness",
    "توجافون_توكينيزير_حرف_توكين_فويل_راونديدنيس": "tugaphone.tokenizer.CharToken.vowel_roundedness",
    "توجافون_توكينيزير_حرف_توكين_فويل_هيغت": "tugaphone.tokenizer.CharToken.vowel_height",
    "توجافون_توكينيزير_حرف_توكين_مانير_من_ارتيكولاتيون": "tugaphone.tokenizer.CharToken.manner_of_articulation",
    "توجافون_توكينيزير_حرف_توكين_نورماليزيد": "tugaphone.tokenizer.CharToken.normalized",
    "توجافون_توكينيزير_حرف_توكين_هل_آخر_كلمة_ليتير": "tugaphone.tokenizer.CharToken.is_last_word_letter",
    "توجافون_توكينيزير_حرف_توكين_هل_أول_كلمة_ليتير": "tugaphone.tokenizer.CharToken.is_first_word_letter",
    "توجافون_توكينيزير_حرف_توكين_هل_افتح_فويل": "tugaphone.tokenizer.CharToken.is_open_vowel",
    "توجافون_توكينيزير_حرف_توكين_هل_باك_فويل": "tugaphone.tokenizer.CharToken.is_back_vowel",
    "توجافون_توكينيزير_حرف_توكين_هل_بلوسيف": "tugaphone.tokenizer.CharToken.is_plosive",
    "توجافون_توكينيزير_حرف_توكين_هل_بونكت": "tugaphone.tokenizer.CharToken.is_punct",
    "توجافون_توكينيزير_حرف_توكين_هل_بيتوين_فويل_كونسونانت": "tugaphone.tokenizer.CharToken.is_between_vowel_consonant",
    "توجافون_توكينيزير_حرف_توكين_هل_بيتوين_كونسونانت_فويل": "tugaphone.tokenizer.CharToken.is_between_consonant_vowel",
    "توجافون_توكينيزير_حرف_توكين_هل_راونديد_فويل": "tugaphone.tokenizer.CharToken.is_rounded_vowel",
    "توجافون_توكينيزير_حرف_توكين_هل_رهوتيك": "tugaphone.tokenizer.CharToken.is_rhotic",
    "توجافون_توكينيزير_حرف_توكين_هل_سونورانت": "tugaphone.tokenizer.CharToken.is_sonorant",
    "توجافون_توكينيزير_حرف_توكين_هل_سيبيلانت": "tugaphone.tokenizer.CharToken.is_sibilant",
    "توجافون_توكينيزير_حرف_توكين_هل_سيلينت": "tugaphone.tokenizer.CharToken.is_silent",
    "توجافون_توكينيزير_حرف_توكين_هل_سيميفويل": "tugaphone.tokenizer.CharToken.is_semivowel",
    "توجافون_توكينيزير_حرف_توكين_هل_فرونت_فويل": "tugaphone.tokenizer.CharToken.is_front_vowel",
    "توجافون_توكينيزير_حرف_توكين_هل_فريكاتيف": "tugaphone.tokenizer.CharToken.is_fricative",
    "توجافون_توكينيزير_حرف_توكين_هل_فوريجن": "tugaphone.tokenizer.CharToken.is_foreign",
    "توجافون_توكينيزير_حرف_توكين_هل_فويل": "tugaphone.tokenizer.CharToken.is_vowel",
    "توجافون_توكينيزير_حرف_توكين_هل_كلوسيد_فويل": "tugaphone.tokenizer.CharToken.is_closed_vowel",
    "توجافون_توكينيزير_حرف_توكين_هل_كودا": "tugaphone.tokenizer.CharToken.is_coda",
    "توجافون_توكينيزير_حرف_توكين_هل_كونسونانت": "tugaphone.tokenizer.CharToken.is_consonant",
    "توجافون_توكينيزير_حرف_توكين_هل_ليكويد": "tugaphone.tokenizer.CharToken.is_liquid",
    "توجافون_توكينيزير_حرف_توكين_هل_ناسال_فويل": "tugaphone.tokenizer.CharToken.is_nasal_vowel",
    "توجافون_توكينيزير_حرف_توكين_هل_ناسال_كونسونانت": "tugaphone.tokenizer.CharToken.is_nasal_consonant",
    "توجافون_توكينيزير_حرف_توكين_هل_نوكليوس": "tugaphone.tokenizer.CharToken.is_nucleus",
    "توجافون_توكينيزير_حرف_توكين_هل_وبستروينت": "tugaphone.tokenizer.CharToken.is_obstruent",
    "توجافون_توكينيزير_حرف_توكين_هل_ونسيت": "tugaphone.tokenizer.CharToken.is_onset",
    "توجافون_توكينيزير_حرف_توكين_هل_ينتيرفوكاليك": "tugaphone.tokenizer.CharToken.is_intervocalic",
    "توجافون_توكينيزير_حرف_توكين_يبا": "tugaphone.tokenizer.CharToken.ipa",
    "توجافون_توكينيزير_حرف_توكين_يدكس_ين_سيلابل": "tugaphone.tokenizer.CharToken.idx_in_syllable",
    "توجافون_توكينيزير_حرف_توكين_يملك_بريماري_ستريس": "tugaphone.tokenizer.CharToken.has_primary_stress",
    "توجافون_توكينيزير_حرف_توكين_يملك_دياكريتيكس": "tugaphone.tokenizer.CharToken.has_diacritics",
    "توجافون_توكينيزير_حرف_توكين_يملك_سيكونداري_ستريس": "tugaphone.tokenizer.CharToken.has_secondary_stress",
    "توجافون_توكينيزير_ديتيكت_ستريس_بوسيتيون": "tugaphone.tokenizer.detect_stress_position",
    "توجافون_توكينيزير_ديمونسترات_ترانسكريبتيون": "tugaphone.tokenizer.demonstrate_transcription",
    "توجافون_توكينيزير_سينتينك": "tugaphone.tokenizer.Sentence",
    "توجافون_توكينيزير_سينتينك_نورماليزيد": "tugaphone.tokenizer.Sentence.normalized",
    "توجافون_توكينيزير_سينتينك_يبا": "tugaphone.tokenizer.Sentence.ipa",
    "توجافون_توكينيزير_كلمة_توكين": "tugaphone.tokenizer.WordToken",
    "توجافون_توكينيزير_كلمة_توكين_التالي_كلمة": "tugaphone.tokenizer.WordToken.next_word",
    "توجافون_توكينيزير_كلمة_توكين_بريف_كلمة": "tugaphone.tokenizer.WordToken.prev_word",
    "توجافون_توكينيزير_كلمة_توكين_ستريس_باتيرن": "tugaphone.tokenizer.WordToken.stress_pattern",
    "توجافون_توكينيزير_كلمة_توكين_ستريس_توكين": "tugaphone.tokenizer.WordToken.stress_token",
    "توجافون_توكينيزير_كلمة_توكين_ستريسيد_سيلابل_يدكس": "tugaphone.tokenizer.WordToken.stressed_syllable_idx",
    "توجافون_توكينيزير_كلمة_توكين_سيلابل_ستروكتور_باتيرن": "tugaphone.tokenizer.WordToken.syllable_structure_pattern",
    "توجافون_توكينيزير_كلمة_توكين_فونيم_عدد": "tugaphone.tokenizer.WordToken.phoneme_count",
    "توجافون_توكينيزير_كلمة_توكين_فويل_تسلسل": "tugaphone.tokenizer.WordToken.vowel_sequence",
    "توجافون_توكينيزير_كلمة_توكين_كونسونانت_تسلسل": "tugaphone.tokenizer.WordToken.consonant_sequence",
    "توجافون_توكينيزير_كلمة_توكين_نورماليزيد": "tugaphone.tokenizer.WordToken.normalized",
    "توجافون_توكينيزير_كلمة_توكين_نورماليزيد_سيلابليس": "tugaphone.tokenizer.WordToken.normalized_syllables",
    "توجافون_توكينيزير_كلمة_توكين_هل_ارتشيك": "tugaphone.tokenizer.WordToken.is_archaic",
    "توجافون_توكينيزير_كلمة_توكين_هل_فونكتيون_كلمة": "tugaphone.tokenizer.WordToken.is_function_word",
    "توجافون_توكينيزير_كلمة_توكين_هل_هوموجراف": "tugaphone.tokenizer.WordToken.is_homograph",
    "توجافون_توكينيزير_كلمة_توكين_هل_هيفين_كليتيك": "tugaphone.tokenizer.WordToken.is_hyphen_clitic",
    "توجافون_توكينيزير_كلمة_توكين_هل_يريجولار": "tugaphone.tokenizer.WordToken.is_irregular",
    "توجافون_توكينيزير_كلمة_توكين_هيفين_جمّع": "tugaphone.tokenizer.WordToken.hyphen_group",
    "توجافون_توكينيزير_كلمة_توكين_يبا": "tugaphone.tokenizer.WordToken.ipa",
    "توجافون_توكينيزير_كلمة_توكين_يملك_بالاتال_ساوندس": "tugaphone.tokenizer.WordToken.has_palatal_sounds",
    "توجافون_توكينيزير_كلمة_توكين_يملك_ديفثونجس": "tugaphone.tokenizer.WordToken.has_diphthongs",
    "توجافون_توكينيزير_كلمة_توكين_يملك_كونسونانت_كلوستيرس": "tugaphone.tokenizer.WordToken.has_consonant_clusters",
    "توجافون_توكينيزير_كلمة_توكين_يملك_ناسال_ساوندس": "tugaphone.tokenizer.WordToken.has_nasal_sounds",
    "توجافون_توكينيزير_هل_جرافيم_سيلينت": "tugaphone.tokenizer.is_grapheme_silent",
    "توجافون_دياليكتس_انجولان_بورتوجويس": "tugaphone.dialects.AngolanPortuguese",
    "توجافون_دياليكتس_برازيليان_بورتوجويس": "tugaphone.dialects.BrazilianPortuguese",
    "توجافون_دياليكتس_تيموريس_بورتوجويس": "tugaphone.dialects.TimoresePortuguese",
    "توجافون_دياليكتس_دياليكت_ينفينتوري": "tugaphone.dialects.DialectInventory",
    "توجافون_دياليكتس_ريو_جانيرو_بورتوجويس": "tugaphone.dialects.RioJaneiroPortuguese",
    "توجافون_دياليكتس_ساو_باولو_بورتوجويس": "tugaphone.dialects.SaoPauloPortuguese",
    "توجافون_دياليكتس_ليسبون_بورتوجويس": "tugaphone.dialects.LisbonPortuguese",
    "توجافون_دياليكتس_موزامبيكان_بورتوجويس": "tugaphone.dialects.MozambicanPortuguese",
    "توجافون_دياليكتس_يوروبين_بورتوجويس": "tugaphone.dialects.EuropeanPortuguese",
    "توجافون_رقم_وتيلس_رقم_بارسير": "tugaphone.number_utils.NumberParser",
    "توجافون_رقم_وتيلس_رقم_بارسير_إلى_صحيح": "tugaphone.number_utils.NumberParser.to_int",
    "توجافون_رقم_وتيلس_رقم_بارسير_إلى_عشري": "tugaphone.number_utils.NumberParser.to_float",
    "توجافون_رقم_وتيلس_رقم_بارسير_بروناونك_رقم_كلمة": "tugaphone.number_utils.NumberParser.pronounce_number_word",
    "توجافون_رقم_وتيلس_رقم_بارسير_بروناونك_علمي": "tugaphone.number_utils.NumberParser.pronounce_scientific",
    "توجافون_رقم_وتيلس_رقم_بارسير_جلب_رقم_جيندير": "tugaphone.number_utils.NumberParser.get_number_gender",
    "توجافون_رقم_وتيلس_رقم_بارسير_قسّم_تريلينج_بونكتواتيون": "tugaphone.number_utils.NumberParser.split_trailing_punctuation",
    "توجافون_رقم_وتيلس_رقم_بارسير_قسّم_يدجيس": "tugaphone.number_utils.NumberParser.split_edges",
    "توجافون_رقم_وتيلس_رقم_بارسير_هل_ترتيبي": "tugaphone.number_utils.NumberParser.is_ordinal",
    "توجافون_رقم_وتيلس_رقم_بارسير_هل_ديسيمال": "tugaphone.number_utils.NumberParser.is_decimal",
    "توجافون_رقم_وتيلس_رقم_بارسير_هل_صحيح": "tugaphone.number_utils.NumberParser.is_int",
    "توجافون_رقم_وتيلس_رقم_بارسير_هل_عشري": "tugaphone.number_utils.NumberParser.is_float",
    "توجافون_رقم_وتيلس_رقم_بارسير_هل_علمي_نوتاتيون": "tugaphone.number_utils.NumberParser.is_scientific_notation",
    "توجافون_رقم_وتيلس_رقم_بارسير_ونيت_اسم": "tugaphone.number_utils.NumberParser.unit_name",
    "توجافون_رقم_وتيلس_رقم_بارسير_ونيت_تاكيس_بلورال": "tugaphone.number_utils.NumberParser.unit_takes_plural",
    "توجافون_رقم_وتيلس_نورماليز_أرقام": "tugaphone.number_utils.normalize_numbers",
    "توجافون_رقم_وتيلس_ونريد_فورم_وارنينج": "tugaphone.number_utils.UnreadFormWarning",
    "توجافون_ريجيستري_افتراضي_كونتاكت": "tugaphone.registry.default_contact",
    "توجافون_ريجيستري_جلب_دياليكت_ينفينتوري": "tugaphone.registry.get_dialect_inventory",
    "توجافون_ريجيستري_ريسولف_دياليكت": "tugaphone.registry.resolve_dialect",
    "توجافون_ريجيستري_ريسولف_ليكت": "tugaphone.registry.resolve_lect",
    "توجافون_ريجيستري_قائمة_دياليكتس": "tugaphone.registry.list_dialects",
    "توجافون_ريجيستري_ليكسيكون_ريجيون": "tugaphone.registry.lexicon_region",
    "توجافون_ريجيستري_نورماليز_دياليكت_كود": "tugaphone.registry.normalize_dialect_code",
    "توجافون_ريجيستري_هل_سوبورتيد": "tugaphone.registry.is_supported",
    "توجافون_كوديسويتش_ترانسكريب_كونتاكت": "tugaphone.codeswitch.transcribe_contact",
    "توجافون_كوديسويتش_قسّم_رونس": "tugaphone.codeswitch.split_runs",
    "توجافون_كوديسويتش_كونتاكت_لانجواج": "tugaphone.codeswitch.contact_language",
    "توجافون_كوديسويتش_هل_كنون_لونورد": "tugaphone.codeswitch.is_known_loanword",
    "توجافون_كوديسويتش_هل_كونتاكت_كلمة": "tugaphone.codeswitch.is_contact_word",
    "توجافون_لاتيك_كور_امسح_كاتشيس": "tugaphone.lattice_core.clear_caches",
    "توجافون_لاتيك_كور_بيبيلين": "tugaphone.lattice_core.pipeline",
    "توجافون_لاتيك_كور_فونيميز": "tugaphone.lattice_core.phonemize",
    "توجافون_لانجديتيكت_فولد_دياكريتيكس": "tugaphone.langdetect.fold_diacritics",
    "توجافون_لانجديتيكت_ماركوف_لانج_ديتيكتور": "tugaphone.langdetect.MarkovLangDetector",
    "توجافون_لانجديتيكت_ماركوف_لانج_ديتيكتور_ديتيكت": "tugaphone.langdetect.MarkovLangDetector.detect",
    "توجافون_لانجديتيكت_ماركوف_لانج_ديتيكتور_سكور": "tugaphone.langdetect.MarkovLangDetector.score",
    "توجافون_لانجديتيكت_ماركوف_لانج_ديتيكتور_فروم_دير": "tugaphone.langdetect.MarkovLangDetector.from_dir",
    "توجافون_لانجديتيكت_ماركوف_لانج_ديتيكتور_هل_كونتاكت": "tugaphone.langdetect.MarkovLangDetector.is_contact",
    "توجافون_لانجديتيكت_هل_كيب_كلمة": "tugaphone.langdetect.is_keep_word",
    "توجافون_نص_نورماليزاتيون_ستيس_بورتوجويس": "tugaphone.text_normalization.stays_portuguese",
    "توجافون_نص_نورماليزاتيون_سيبارات_ونيت_سيمبولس": "tugaphone.text_normalization.separate_unit_symbols",
    "توجافون_نص_نورماليزاتيون_قسّم_رقم_رانجيس": "tugaphone.text_normalization.split_number_ranges",
    "توجافون_نص_نورماليزاتيون_نورماليز_رقم_سيباراتورس": "tugaphone.text_normalization.normalize_number_separators",
    "توجافون_نص_نورماليزاتيون_نورماليز_ورثوجرافي": "tugaphone.text_normalization.normalize_orthography",
    "توجافون_نص_نورماليزاتيون_يكسباند_ابريفياتيونس": "tugaphone.text_normalization.expand_abbreviations",
    "توجافون_نص_نورماليزاتيون_يكسباند_اكرونيمس": "tugaphone.text_normalization.expand_acronyms",
    "توجافون_نص_نورماليزاتيون_يكسباند_ريجنال_نوميرالس": "tugaphone.text_normalization.expand_regnal_numerals",
    "توجافون_نص_نورماليزاتيون_يكسباند_كلوك_تيميس": "tugaphone.text_normalization.expand_clock_times",
    "توجافون_نص_نورماليزاتيون_يكسباند_ليتير_ديجيت_كوديس": "tugaphone.text_normalization.expand_letter_digit_codes",
}

TUGAPHONE_CONSTS = {
    "توجافون_توكينيزير_فيرسيون_MAJOR": "tugaphone.tokenizer.VERSION_MAJOR",
    "توجافون_دياليكتس_دياليكت_ينفينتوري_بريماري_ستريس_TOKEN": "tugaphone.dialects.DialectInventory.PRIMARY_STRESS_TOKEN",
    "توجافون_دياليكتس_دياليكت_ينفينتوري_سيكونداري_ستريس_TOKEN": "tugaphone.dialects.DialectInventory.SECONDARY_STRESS_TOKEN",
    "توجافون_دياليكتس_دياليكت_ينفينتوري_هياتوس_TOKEN": "tugaphone.dialects.DialectInventory.HIATUS_TOKEN",
    "توجافون_دياليكتس_فيرسيون_MAJOR": "tugaphone.dialects.VERSION_MAJOR",
    "توجافون_رقم_وتيلس_رقم_بارسير_ترتيبي_MALE": "tugaphone.number_utils.NumberParser.ORDINAL_MALE",
    "توجافون_رقم_وتيلس_رقم_بارسير_ترتيبي_فيمال": "tugaphone.number_utils.NumberParser.ORDINAL_FEMALE",
    "توجافون_رقم_وتيلس_رقم_بارسير_تريلينج_بونكتواتيون": "tugaphone.number_utils.NumberParser.TRAILING_PUNCTUATION",
    "توجافون_رقم_وتيلس_رقم_بارسير_رقم_SIGNS": "tugaphone.number_utils.NumberParser.NUMBER_SIGNS",
    "توجافون_رقم_وتيلس_رقم_بارسير_رقم_سوفيكسيس": "tugaphone.number_utils.NumberParser.NUMBER_SUFFIXES",
    "توجافون_رقم_وتيلس_رقم_بارسير_ليدينج_بونكتواتيون": "tugaphone.number_utils.NumberParser.LEADING_PUNCTUATION",
    "توجافون_ريجيستري_فيرسيون_MAJOR": "tugaphone.registry.VERSION_MAJOR",
    "توجافون_ريجيستري_ليكسيكون_ريجيون_ريموفال_فيرسيون": "tugaphone.registry.LEXICON_REGION_REMOVAL_VERSION",
    "توجافون_فيرسيون_فيرسيون_ALPHA": "tugaphone.version.VERSION_ALPHA",
    "توجافون_فيرسيون_فيرسيون_BUILD": "tugaphone.version.VERSION_BUILD",
    "توجافون_فيرسيون_فيرسيون_MAJOR": "tugaphone.version.VERSION_MAJOR",
    "توجافون_فيرسيون_فيرسيون_MINOR": "tugaphone.version.VERSION_MINOR",
    "توجافون_لانجديتيكت_افتراضي_مارجين": "tugaphone.langdetect.DEFAULT_MARGIN",
}

IMPORT_MODULES = ['tugaphone', 'tugaphone.accent', 'tugaphone.codeswitch', 'tugaphone.dialects', 'tugaphone.langdetect', 'tugaphone.lattice_core', 'tugaphone.number_utils', 'tugaphone.registry', 'tugaphone.text_normalization', 'tugaphone.tokenizer', 'tugaphone.version']
IMPORT_CHECK = r"(?<![\w.])(?:tugaphone)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TUGAPHONE_HELP = [
    "# tugaphone - مكتبة tugaphone للغة APL",
]

_TUGAPHONE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tugaphone_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TUGAPHONE_CONSTS:
        return TUGAPHONE_CONSTS[word]
    if word in TUGAPHONE_FUNCS:
        return TUGAPHONE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TUGAPHONE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TUGAPHONE_TOKEN.sub(_tugaphone_replace, text)

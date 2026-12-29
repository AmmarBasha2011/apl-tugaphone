Last updated: 2026-12-06

# مكتبة tugaphone للغة APL

مكتبة tugaphone للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `tugaphone`.

## التثبيت

```
عمار مكتبة تحميل tugaphone
```

أو من داخل مشروعك:

```apl
استورد tugaphone
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `tugaphone`، فلازم تكون متسطبة:

```
pip install tugaphone
```

## الكلمات اللي بتضيفها

**202 عنصراً عربياً** (الدوال: 184، الثوابت: 18).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `توجافون_اكسينت_اكسينت_وفيرلي` | `tugaphone.accent.AccentOverlay` | دالة |
| `توجافون_اكسينت_اكسينت_وفيرلي_إلى_جسون` | `tugaphone.accent.AccentOverlay.to_json` | دالة |
| `توجافون_اكسينت_اكسينت_وفيرلي_إلى_قاموس` | `tugaphone.accent.AccentOverlay.to_dict` | دالة |
| `توجافون_اكسينت_اكسينت_وفيرلي_ابلي` | `tugaphone.accent.AccentOverlay.apply` | دالة |
| `توجافون_اكسينت_اكسينت_وفيرلي_فروم_جسون` | `tugaphone.accent.AccentOverlay.from_json` | دالة |
| `توجافون_اكسينت_اكسينت_وفيرلي_فروم_قاموس` | `tugaphone.accent.AccentOverlay.from_dict` | دالة |
| `توجافون_اكسينت_ترانسفورم` | `tugaphone.accent.Transform` | دالة |
| `توجافون_اكسينت_ترانسفورم_إلى_قاموس` | `tugaphone.accent.Transform.to_dict` | دالة |
| `توجافون_اكسينت_ترانسفورم_ابلي` | `tugaphone.accent.Transform.apply` | دالة |
| `توجافون_اكسينت_ترانسفورم_فروم_قاموس` | `tugaphone.accent.Transform.from_dict` | دالة |
| `توجافون_اكسينت_ريسبيل` | `tugaphone.accent.respell` | دالة |
| `توجافون_اكسينت_ريسبيل_رول` | `tugaphone.accent.RespellRule` | دالة |
| `توجافون_اكسينت_ريسبيل_رول_مطابقات` | `tugaphone.accent.RespellRule.matches` | دالة |
| `توجافون_اكسينت_ريسبيل_كلمة` | `tugaphone.accent.respell_word` | دالة |
| `توجافون_اكسينت_فورك_اكسينت` | `tugaphone.accent.force_accent` | دالة |
| `توجافون_توجا_فونيميزير` | `tugaphone.TugaPhonemizer` | دالة |
| `توجافون_توجا_فونيميزير_فورك_اكسينت` | `tugaphone.TugaPhonemizer.force_accent` | دالة |
| `توجافون_توجا_فونيميزير_فونيميز_سينتينك` | `tugaphone.TugaPhonemizer.phonemize_sentence` | دالة |
| `توجافون_توجا_فونيميزير_هل_سوبورتيد` | `tugaphone.TugaPhonemizer.is_supported` | دالة |
| `توجافون_توكينيزير_بروناونسيس_كو_جو_و` | `tugaphone.tokenizer.pronounces_qu_gu_u` | دالة |
| `توجافون_توكينيزير_جرافيم_توكين` | `tugaphone.tokenizer.GraphemeToken` | دالة |
| `توجافون_توكينيزير_جرافيم_توكين_التالي_جرافيم` | `tugaphone.tokenizer.GraphemeToken.next_grapheme` | دالة |
| `توجافون_توكينيزير_جرافيم_توكين_التالي_سيلابل` | `tugaphone.tokenizer.GraphemeToken.next_syllable` | دالة |
| `توجافون_توكينيزير_جرافيم_توكين_بارينت_سيلابل` | `tugaphone.tokenizer.GraphemeToken.parent_syllable` | دالة |
| `توجافون_توكينيزير_جرافيم_توكين_بارينت_سينتينك` | `tugaphone.tokenizer.GraphemeToken.parent_sentence` | دالة |
| `توجافون_توكينيزير_جرافيم_توكين_بريف_جرافيم` | `tugaphone.tokenizer.GraphemeToken.prev_grapheme` | دالة |
| `توجافون_توكينيزير_جرافيم_توكين_بريف_سيلابل` | `tugaphone.tokenizer.GraphemeToken.prev_syllable` | دالة |
| `توجافون_توكينيزير_جرافيم_توكين_تريجيرس_بالاتاليزاتيون` | `tugaphone.tokenizer.GraphemeToken.triggers_palatalization` | دالة |
| `توجافون_توكينيزير_جرافيم_توكين_سيلابل_بوسيتيون` | `tugaphone.tokenizer.GraphemeToken.syllable_position` | دالة |
| `توجافون_توكينيزير_جرافيم_توكين_فونولوجيكال_ويغت` | `tugaphone.tokenizer.GraphemeToken.phonological_weight` | دالة |
| `توجافون_توكينيزير_جرافيم_توكين_نورماليزيد` | `tugaphone.tokenizer.GraphemeToken.normalized` | دالة |
| `توجافون_توكينيزير_جرافيم_توكين_هل_ارتشيسم` | `tugaphone.tokenizer.GraphemeToken.is_archaism` | دالة |
| `توجافون_توكينيزير_جرافيم_توكين_هل_بالاتال` | `tugaphone.tokenizer.GraphemeToken.is_palatal` | دالة |
| `توجافون_توكينيزير_جرافيم_توكين_هل_تريجراف` | `tugaphone.tokenizer.GraphemeToken.is_trigraph` | دالة |
| `توجافون_توكينيزير_جرافيم_توكين_هل_تريفثونج` | `tugaphone.tokenizer.GraphemeToken.is_triphthong` | دالة |
| `توجافون_توكينيزير_جرافيم_توكين_هل_ديجراف` | `tugaphone.tokenizer.GraphemeToken.is_digraph` | دالة |
| `توجافون_توكينيزير_جرافيم_توكين_هل_ديفثونج` | `tugaphone.tokenizer.GraphemeToken.is_diphthong` | دالة |
| `توجافون_توكينيزير_جرافيم_توكين_هل_ريسينج_ديفثونج` | `tugaphone.tokenizer.GraphemeToken.is_rising_diphthong` | دالة |
| `توجافون_توكينيزير_جرافيم_توكين_هل_فالينج_ديفثونج` | `tugaphone.tokenizer.GraphemeToken.is_falling_diphthong` | دالة |
| `توجافون_توكينيزير_جرافيم_توكين_هل_فوريجن_ديجراف` | `tugaphone.tokenizer.GraphemeToken.is_foreign_digraph` | دالة |
| `توجافون_توكينيزير_جرافيم_توكين_هل_فويل_جرافيم` | `tugaphone.tokenizer.GraphemeToken.is_vowel_grapheme` | دالة |
| `توجافون_توكينيزير_جرافيم_توكين_هل_كونسونانت_جرافيم` | `tugaphone.tokenizer.GraphemeToken.is_consonant_grapheme` | دالة |
| `توجافون_توكينيزير_جرافيم_توكين_هل_كونسونانت_هياتوس` | `tugaphone.tokenizer.GraphemeToken.is_consonant_hiatus` | دالة |
| `توجافون_توكينيزير_جرافيم_توكين_هل_ناسال` | `tugaphone.tokenizer.GraphemeToken.is_nasal` | دالة |
| `توجافون_توكينيزير_جرافيم_توكين_هل_ناسال_ديفثونج` | `tugaphone.tokenizer.GraphemeToken.is_nasal_diphthong` | دالة |
| `توجافون_توكينيزير_جرافيم_توكين_هل_ورال_ديفثونج` | `tugaphone.tokenizer.GraphemeToken.is_oral_diphthong` | دالة |
| `توجافون_توكينيزير_جرافيم_توكين_يبا` | `tugaphone.tokenizer.GraphemeToken.ipa` | دالة |
| `توجافون_توكينيزير_جرافيم_توكين_يملك_بريماري_ستريس` | `tugaphone.tokenizer.GraphemeToken.has_primary_stress` | دالة |
| `توجافون_توكينيزير_جرافيم_توكين_يملك_سيكونداري_ستريس` | `tugaphone.tokenizer.GraphemeToken.has_secondary_stress` | دالة |
| `توجافون_توكينيزير_جرافيم_توكين_يملك_كومبليكس_ونسيت` | `tugaphone.tokenizer.GraphemeToken.has_complex_onset` | دالة |
| `توجافون_توكينيزير_حرف_توكين` | `tugaphone.tokenizer.CharToken` | دالة |
| `توجافون_توكينيزير_حرف_توكين_التالي_حرف` | `tugaphone.tokenizer.CharToken.next_char` | دالة |
| `توجافون_توكينيزير_حرف_توكين_بارينت_سيلابل` | `tugaphone.tokenizer.CharToken.parent_syllable` | دالة |
| `توجافون_توكينيزير_حرف_توكين_بارينت_سينتينك` | `tugaphone.tokenizer.CharToken.parent_sentence` | دالة |
| `توجافون_توكينيزير_حرف_توكين_بارينت_كلمة` | `tugaphone.tokenizer.CharToken.parent_word` | دالة |
| `توجافون_توكينيزير_حرف_توكين_بريف_حرف` | `tugaphone.tokenizer.CharToken.prev_char` | دالة |
| `توجافون_توكينيزير_حرف_توكين_بلاك_من_ارتيكولاتيون` | `tugaphone.tokenizer.CharToken.place_of_articulation` | دالة |
| `توجافون_توكينيزير_حرف_توكين_فويسينج` | `tugaphone.tokenizer.CharToken.voicing` | دالة |
| `توجافون_توكينيزير_حرف_توكين_فويل_باكنيس` | `tugaphone.tokenizer.CharToken.vowel_backness` | دالة |
| `توجافون_توكينيزير_حرف_توكين_فويل_راونديدنيس` | `tugaphone.tokenizer.CharToken.vowel_roundedness` | دالة |
| `توجافون_توكينيزير_حرف_توكين_فويل_هيغت` | `tugaphone.tokenizer.CharToken.vowel_height` | دالة |
| `توجافون_توكينيزير_حرف_توكين_مانير_من_ارتيكولاتيون` | `tugaphone.tokenizer.CharToken.manner_of_articulation` | دالة |
| `توجافون_توكينيزير_حرف_توكين_نورماليزيد` | `tugaphone.tokenizer.CharToken.normalized` | دالة |
| `توجافون_توكينيزير_حرف_توكين_هل_آخر_كلمة_ليتير` | `tugaphone.tokenizer.CharToken.is_last_word_letter` | دالة |
| `توجافون_توكينيزير_حرف_توكين_هل_أول_كلمة_ليتير` | `tugaphone.tokenizer.CharToken.is_first_word_letter` | دالة |
| `توجافون_توكينيزير_حرف_توكين_هل_افتح_فويل` | `tugaphone.tokenizer.CharToken.is_open_vowel` | دالة |
| `توجافون_توكينيزير_حرف_توكين_هل_باك_فويل` | `tugaphone.tokenizer.CharToken.is_back_vowel` | دالة |
| `توجافون_توكينيزير_حرف_توكين_هل_بلوسيف` | `tugaphone.tokenizer.CharToken.is_plosive` | دالة |
| `توجافون_توكينيزير_حرف_توكين_هل_بونكت` | `tugaphone.tokenizer.CharToken.is_punct` | دالة |
| `توجافون_توكينيزير_حرف_توكين_هل_بيتوين_فويل_كونسونانت` | `tugaphone.tokenizer.CharToken.is_between_vowel_consonant` | دالة |
| `توجافون_توكينيزير_حرف_توكين_هل_بيتوين_كونسونانت_فويل` | `tugaphone.tokenizer.CharToken.is_between_consonant_vowel` | دالة |
| `توجافون_توكينيزير_حرف_توكين_هل_راونديد_فويل` | `tugaphone.tokenizer.CharToken.is_rounded_vowel` | دالة |
| `توجافون_توكينيزير_حرف_توكين_هل_رهوتيك` | `tugaphone.tokenizer.CharToken.is_rhotic` | دالة |
| `توجافون_توكينيزير_حرف_توكين_هل_سونورانت` | `tugaphone.tokenizer.CharToken.is_sonorant` | دالة |
| `توجافون_توكينيزير_حرف_توكين_هل_سيبيلانت` | `tugaphone.tokenizer.CharToken.is_sibilant` | دالة |
| `توجافون_توكينيزير_حرف_توكين_هل_سيلينت` | `tugaphone.tokenizer.CharToken.is_silent` | دالة |
| `توجافون_توكينيزير_حرف_توكين_هل_سيميفويل` | `tugaphone.tokenizer.CharToken.is_semivowel` | دالة |
| `توجافون_توكينيزير_حرف_توكين_هل_فرونت_فويل` | `tugaphone.tokenizer.CharToken.is_front_vowel` | دالة |
| `توجافون_توكينيزير_حرف_توكين_هل_فريكاتيف` | `tugaphone.tokenizer.CharToken.is_fricative` | دالة |
| `توجافون_توكينيزير_حرف_توكين_هل_فوريجن` | `tugaphone.tokenizer.CharToken.is_foreign` | دالة |
| `توجافون_توكينيزير_حرف_توكين_هل_فويل` | `tugaphone.tokenizer.CharToken.is_vowel` | دالة |
| `توجافون_توكينيزير_حرف_توكين_هل_كلوسيد_فويل` | `tugaphone.tokenizer.CharToken.is_closed_vowel` | دالة |
| `توجافون_توكينيزير_حرف_توكين_هل_كودا` | `tugaphone.tokenizer.CharToken.is_coda` | دالة |
| `توجافون_توكينيزير_حرف_توكين_هل_كونسونانت` | `tugaphone.tokenizer.CharToken.is_consonant` | دالة |
| `توجافون_توكينيزير_حرف_توكين_هل_ليكويد` | `tugaphone.tokenizer.CharToken.is_liquid` | دالة |
| `توجافون_توكينيزير_حرف_توكين_هل_ناسال_فويل` | `tugaphone.tokenizer.CharToken.is_nasal_vowel` | دالة |
| `توجافون_توكينيزير_حرف_توكين_هل_ناسال_كونسونانت` | `tugaphone.tokenizer.CharToken.is_nasal_consonant` | دالة |
| `توجافون_توكينيزير_حرف_توكين_هل_نوكليوس` | `tugaphone.tokenizer.CharToken.is_nucleus` | دالة |
| `توجافون_توكينيزير_حرف_توكين_هل_وبستروينت` | `tugaphone.tokenizer.CharToken.is_obstruent` | دالة |
| `توجافون_توكينيزير_حرف_توكين_هل_ونسيت` | `tugaphone.tokenizer.CharToken.is_onset` | دالة |
| `توجافون_توكينيزير_حرف_توكين_هل_ينتيرفوكاليك` | `tugaphone.tokenizer.CharToken.is_intervocalic` | دالة |
| `توجافون_توكينيزير_حرف_توكين_يبا` | `tugaphone.tokenizer.CharToken.ipa` | دالة |
| `توجافون_توكينيزير_حرف_توكين_يدكس_ين_سيلابل` | `tugaphone.tokenizer.CharToken.idx_in_syllable` | دالة |
| `توجافون_توكينيزير_حرف_توكين_يملك_بريماري_ستريس` | `tugaphone.tokenizer.CharToken.has_primary_stress` | دالة |
| `توجافون_توكينيزير_حرف_توكين_يملك_دياكريتيكس` | `tugaphone.tokenizer.CharToken.has_diacritics` | دالة |
| `توجافون_توكينيزير_حرف_توكين_يملك_سيكونداري_ستريس` | `tugaphone.tokenizer.CharToken.has_secondary_stress` | دالة |
| `توجافون_توكينيزير_ديتيكت_ستريس_بوسيتيون` | `tugaphone.tokenizer.detect_stress_position` | دالة |
| `توجافون_توكينيزير_ديمونسترات_ترانسكريبتيون` | `tugaphone.tokenizer.demonstrate_transcription` | دالة |
| `توجافون_توكينيزير_سينتينك` | `tugaphone.tokenizer.Sentence` | دالة |
| `توجافون_توكينيزير_سينتينك_نورماليزيد` | `tugaphone.tokenizer.Sentence.normalized` | دالة |
| `توجافون_توكينيزير_سينتينك_يبا` | `tugaphone.tokenizer.Sentence.ipa` | دالة |
| `توجافون_توكينيزير_كلمة_توكين` | `tugaphone.tokenizer.WordToken` | دالة |
| `توجافون_توكينيزير_كلمة_توكين_التالي_كلمة` | `tugaphone.tokenizer.WordToken.next_word` | دالة |
| `توجافون_توكينيزير_كلمة_توكين_بريف_كلمة` | `tugaphone.tokenizer.WordToken.prev_word` | دالة |
| `توجافون_توكينيزير_كلمة_توكين_ستريس_باتيرن` | `tugaphone.tokenizer.WordToken.stress_pattern` | دالة |
| `توجافون_توكينيزير_كلمة_توكين_ستريس_توكين` | `tugaphone.tokenizer.WordToken.stress_token` | دالة |
| `توجافون_توكينيزير_كلمة_توكين_ستريسيد_سيلابل_يدكس` | `tugaphone.tokenizer.WordToken.stressed_syllable_idx` | دالة |
| `توجافون_توكينيزير_كلمة_توكين_سيلابل_ستروكتور_باتيرن` | `tugaphone.tokenizer.WordToken.syllable_structure_pattern` | دالة |
| `توجافون_توكينيزير_كلمة_توكين_فونيم_عدد` | `tugaphone.tokenizer.WordToken.phoneme_count` | دالة |
| `توجافون_توكينيزير_كلمة_توكين_فويل_تسلسل` | `tugaphone.tokenizer.WordToken.vowel_sequence` | دالة |
| `توجافون_توكينيزير_كلمة_توكين_كونسونانت_تسلسل` | `tugaphone.tokenizer.WordToken.consonant_sequence` | دالة |
| `توجافون_توكينيزير_كلمة_توكين_نورماليزيد` | `tugaphone.tokenizer.WordToken.normalized` | دالة |
| `توجافون_توكينيزير_كلمة_توكين_نورماليزيد_سيلابليس` | `tugaphone.tokenizer.WordToken.normalized_syllables` | دالة |
| `توجافون_توكينيزير_كلمة_توكين_هل_ارتشيك` | `tugaphone.tokenizer.WordToken.is_archaic` | دالة |
| `توجافون_توكينيزير_كلمة_توكين_هل_فونكتيون_كلمة` | `tugaphone.tokenizer.WordToken.is_function_word` | دالة |
| `توجافون_توكينيزير_كلمة_توكين_هل_هوموجراف` | `tugaphone.tokenizer.WordToken.is_homograph` | دالة |
| `توجافون_توكينيزير_كلمة_توكين_هل_هيفين_كليتيك` | `tugaphone.tokenizer.WordToken.is_hyphen_clitic` | دالة |
| `توجافون_توكينيزير_كلمة_توكين_هل_يريجولار` | `tugaphone.tokenizer.WordToken.is_irregular` | دالة |
| `توجافون_توكينيزير_كلمة_توكين_هيفين_جمّع` | `tugaphone.tokenizer.WordToken.hyphen_group` | دالة |
| `توجافون_توكينيزير_كلمة_توكين_يبا` | `tugaphone.tokenizer.WordToken.ipa` | دالة |
| `توجافون_توكينيزير_كلمة_توكين_يملك_بالاتال_ساوندس` | `tugaphone.tokenizer.WordToken.has_palatal_sounds` | دالة |
| `توجافون_توكينيزير_كلمة_توكين_يملك_ديفثونجس` | `tugaphone.tokenizer.WordToken.has_diphthongs` | دالة |
| `توجافون_توكينيزير_كلمة_توكين_يملك_كونسونانت_كلوستيرس` | `tugaphone.tokenizer.WordToken.has_consonant_clusters` | دالة |
| `توجافون_توكينيزير_كلمة_توكين_يملك_ناسال_ساوندس` | `tugaphone.tokenizer.WordToken.has_nasal_sounds` | دالة |
| `توجافون_توكينيزير_هل_جرافيم_سيلينت` | `tugaphone.tokenizer.is_grapheme_silent` | دالة |
| `توجافون_دياليكتس_انجولان_بورتوجويس` | `tugaphone.dialects.AngolanPortuguese` | دالة |
| `توجافون_دياليكتس_برازيليان_بورتوجويس` | `tugaphone.dialects.BrazilianPortuguese` | دالة |
| `توجافون_دياليكتس_تيموريس_بورتوجويس` | `tugaphone.dialects.TimoresePortuguese` | دالة |
| `توجافون_دياليكتس_دياليكت_ينفينتوري` | `tugaphone.dialects.DialectInventory` | دالة |
| `توجافون_دياليكتس_ريو_جانيرو_بورتوجويس` | `tugaphone.dialects.RioJaneiroPortuguese` | دالة |
| `توجافون_دياليكتس_ساو_باولو_بورتوجويس` | `tugaphone.dialects.SaoPauloPortuguese` | دالة |
| `توجافون_دياليكتس_ليسبون_بورتوجويس` | `tugaphone.dialects.LisbonPortuguese` | دالة |
| `توجافون_دياليكتس_موزامبيكان_بورتوجويس` | `tugaphone.dialects.MozambicanPortuguese` | دالة |
| `توجافون_دياليكتس_يوروبين_بورتوجويس` | `tugaphone.dialects.EuropeanPortuguese` | دالة |
| `توجافون_رقم_وتيلس_رقم_بارسير` | `tugaphone.number_utils.NumberParser` | دالة |
| `توجافون_رقم_وتيلس_رقم_بارسير_إلى_صحيح` | `tugaphone.number_utils.NumberParser.to_int` | دالة |
| `توجافون_رقم_وتيلس_رقم_بارسير_إلى_عشري` | `tugaphone.number_utils.NumberParser.to_float` | دالة |
| `توجافون_رقم_وتيلس_رقم_بارسير_بروناونك_رقم_كلمة` | `tugaphone.number_utils.NumberParser.pronounce_number_word` | دالة |
| `توجافون_رقم_وتيلس_رقم_بارسير_بروناونك_علمي` | `tugaphone.number_utils.NumberParser.pronounce_scientific` | دالة |
| `توجافون_رقم_وتيلس_رقم_بارسير_جلب_رقم_جيندير` | `tugaphone.number_utils.NumberParser.get_number_gender` | دالة |
| `توجافون_رقم_وتيلس_رقم_بارسير_قسّم_تريلينج_بونكتواتيون` | `tugaphone.number_utils.NumberParser.split_trailing_punctuation` | دالة |
| `توجافون_رقم_وتيلس_رقم_بارسير_قسّم_يدجيس` | `tugaphone.number_utils.NumberParser.split_edges` | دالة |
| `توجافون_رقم_وتيلس_رقم_بارسير_هل_ترتيبي` | `tugaphone.number_utils.NumberParser.is_ordinal` | دالة |
| `توجافون_رقم_وتيلس_رقم_بارسير_هل_ديسيمال` | `tugaphone.number_utils.NumberParser.is_decimal` | دالة |
| `توجافون_رقم_وتيلس_رقم_بارسير_هل_صحيح` | `tugaphone.number_utils.NumberParser.is_int` | دالة |
| `توجافون_رقم_وتيلس_رقم_بارسير_هل_عشري` | `tugaphone.number_utils.NumberParser.is_float` | دالة |
| `توجافون_رقم_وتيلس_رقم_بارسير_هل_علمي_نوتاتيون` | `tugaphone.number_utils.NumberParser.is_scientific_notation` | دالة |
| `توجافون_رقم_وتيلس_رقم_بارسير_ونيت_اسم` | `tugaphone.number_utils.NumberParser.unit_name` | دالة |
| `توجافون_رقم_وتيلس_رقم_بارسير_ونيت_تاكيس_بلورال` | `tugaphone.number_utils.NumberParser.unit_takes_plural` | دالة |
| `توجافون_رقم_وتيلس_نورماليز_أرقام` | `tugaphone.number_utils.normalize_numbers` | دالة |
| `توجافون_رقم_وتيلس_ونريد_فورم_وارنينج` | `tugaphone.number_utils.UnreadFormWarning` | دالة |
| `توجافون_ريجيستري_افتراضي_كونتاكت` | `tugaphone.registry.default_contact` | دالة |
| `توجافون_ريجيستري_جلب_دياليكت_ينفينتوري` | `tugaphone.registry.get_dialect_inventory` | دالة |
| `توجافون_ريجيستري_ريسولف_دياليكت` | `tugaphone.registry.resolve_dialect` | دالة |
| `توجافون_ريجيستري_ريسولف_ليكت` | `tugaphone.registry.resolve_lect` | دالة |
| `توجافون_ريجيستري_قائمة_دياليكتس` | `tugaphone.registry.list_dialects` | دالة |
| `توجافون_ريجيستري_ليكسيكون_ريجيون` | `tugaphone.registry.lexicon_region` | دالة |
| `توجافون_ريجيستري_نورماليز_دياليكت_كود` | `tugaphone.registry.normalize_dialect_code` | دالة |
| `توجافون_ريجيستري_هل_سوبورتيد` | `tugaphone.registry.is_supported` | دالة |
| `توجافون_كوديسويتش_ترانسكريب_كونتاكت` | `tugaphone.codeswitch.transcribe_contact` | دالة |
| `توجافون_كوديسويتش_قسّم_رونس` | `tugaphone.codeswitch.split_runs` | دالة |
| `توجافون_كوديسويتش_كونتاكت_لانجواج` | `tugaphone.codeswitch.contact_language` | دالة |
| `توجافون_كوديسويتش_هل_كنون_لونورد` | `tugaphone.codeswitch.is_known_loanword` | دالة |
| `توجافون_كوديسويتش_هل_كونتاكت_كلمة` | `tugaphone.codeswitch.is_contact_word` | دالة |
| `توجافون_لاتيك_كور_امسح_كاتشيس` | `tugaphone.lattice_core.clear_caches` | دالة |
| `توجافون_لاتيك_كور_بيبيلين` | `tugaphone.lattice_core.pipeline` | دالة |
| `توجافون_لاتيك_كور_فونيميز` | `tugaphone.lattice_core.phonemize` | دالة |
| `توجافون_لانجديتيكت_فولد_دياكريتيكس` | `tugaphone.langdetect.fold_diacritics` | دالة |
| `توجافون_لانجديتيكت_ماركوف_لانج_ديتيكتور` | `tugaphone.langdetect.MarkovLangDetector` | دالة |
| `توجافون_لانجديتيكت_ماركوف_لانج_ديتيكتور_ديتيكت` | `tugaphone.langdetect.MarkovLangDetector.detect` | دالة |
| `توجافون_لانجديتيكت_ماركوف_لانج_ديتيكتور_سكور` | `tugaphone.langdetect.MarkovLangDetector.score` | دالة |
| `توجافون_لانجديتيكت_ماركوف_لانج_ديتيكتور_فروم_دير` | `tugaphone.langdetect.MarkovLangDetector.from_dir` | دالة |
| `توجافون_لانجديتيكت_ماركوف_لانج_ديتيكتور_هل_كونتاكت` | `tugaphone.langdetect.MarkovLangDetector.is_contact` | دالة |
| `توجافون_لانجديتيكت_هل_كيب_كلمة` | `tugaphone.langdetect.is_keep_word` | دالة |
| `توجافون_نص_نورماليزاتيون_ستيس_بورتوجويس` | `tugaphone.text_normalization.stays_portuguese` | دالة |
| `توجافون_نص_نورماليزاتيون_سيبارات_ونيت_سيمبولس` | `tugaphone.text_normalization.separate_unit_symbols` | دالة |
| `توجافون_نص_نورماليزاتيون_قسّم_رقم_رانجيس` | `tugaphone.text_normalization.split_number_ranges` | دالة |
| `توجافون_نص_نورماليزاتيون_نورماليز_رقم_سيباراتورس` | `tugaphone.text_normalization.normalize_number_separators` | دالة |
| `توجافون_نص_نورماليزاتيون_نورماليز_ورثوجرافي` | `tugaphone.text_normalization.normalize_orthography` | دالة |
| `توجافون_نص_نورماليزاتيون_يكسباند_ابريفياتيونس` | `tugaphone.text_normalization.expand_abbreviations` | دالة |
| `توجافون_نص_نورماليزاتيون_يكسباند_اكرونيمس` | `tugaphone.text_normalization.expand_acronyms` | دالة |
| `توجافون_نص_نورماليزاتيون_يكسباند_ريجنال_نوميرالس` | `tugaphone.text_normalization.expand_regnal_numerals` | دالة |
| `توجافون_نص_نورماليزاتيون_يكسباند_كلوك_تيميس` | `tugaphone.text_normalization.expand_clock_times` | دالة |
| `توجافون_نص_نورماليزاتيون_يكسباند_ليتير_ديجيت_كوديس` | `tugaphone.text_normalization.expand_letter_digit_codes` | دالة |
| `توجافون_توكينيزير_فيرسيون_MAJOR` | `tugaphone.tokenizer.VERSION_MAJOR` | ثابت |
| `توجافون_دياليكتس_دياليكت_ينفينتوري_بريماري_ستريس_TOKEN` | `tugaphone.dialects.DialectInventory.PRIMARY_STRESS_TOKEN` | ثابت |
| `توجافون_دياليكتس_دياليكت_ينفينتوري_سيكونداري_ستريس_TOKEN` | `tugaphone.dialects.DialectInventory.SECONDARY_STRESS_TOKEN` | ثابت |
| `توجافون_دياليكتس_دياليكت_ينفينتوري_هياتوس_TOKEN` | `tugaphone.dialects.DialectInventory.HIATUS_TOKEN` | ثابت |
| `توجافون_دياليكتس_فيرسيون_MAJOR` | `tugaphone.dialects.VERSION_MAJOR` | ثابت |
| `توجافون_رقم_وتيلس_رقم_بارسير_ترتيبي_MALE` | `tugaphone.number_utils.NumberParser.ORDINAL_MALE` | ثابت |
| `توجافون_رقم_وتيلس_رقم_بارسير_ترتيبي_فيمال` | `tugaphone.number_utils.NumberParser.ORDINAL_FEMALE` | ثابت |
| `توجافون_رقم_وتيلس_رقم_بارسير_تريلينج_بونكتواتيون` | `tugaphone.number_utils.NumberParser.TRAILING_PUNCTUATION` | ثابت |
| `توجافون_رقم_وتيلس_رقم_بارسير_رقم_SIGNS` | `tugaphone.number_utils.NumberParser.NUMBER_SIGNS` | ثابت |
| `توجافون_رقم_وتيلس_رقم_بارسير_رقم_سوفيكسيس` | `tugaphone.number_utils.NumberParser.NUMBER_SUFFIXES` | ثابت |
| `توجافون_رقم_وتيلس_رقم_بارسير_ليدينج_بونكتواتيون` | `tugaphone.number_utils.NumberParser.LEADING_PUNCTUATION` | ثابت |
| `توجافون_ريجيستري_فيرسيون_MAJOR` | `tugaphone.registry.VERSION_MAJOR` | ثابت |
| `توجافون_ريجيستري_ليكسيكون_ريجيون_ريموفال_فيرسيون` | `tugaphone.registry.LEXICON_REGION_REMOVAL_VERSION` | ثابت |
| `توجافون_فيرسيون_فيرسيون_ALPHA` | `tugaphone.version.VERSION_ALPHA` | ثابت |
| `توجافون_فيرسيون_فيرسيون_BUILD` | `tugaphone.version.VERSION_BUILD` | ثابت |
| `توجافون_فيرسيون_فيرسيون_MAJOR` | `tugaphone.version.VERSION_MAJOR` | ثابت |
| `توجافون_فيرسيون_فيرسيون_MINOR` | `tugaphone.version.VERSION_MINOR` | ثابت |
| `توجافون_لانجديتيكت_افتراضي_مارجين` | `tugaphone.langdetect.DEFAULT_MARGIN` | ثابت |

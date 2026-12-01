# قاموس تحرير النص العربي المهني

[العربية](#قاموس-تحرير-النص-العربي-المهني) | [English](#arabic-professional-editing-dictionary)

مرجع مفتوح لتحرير النصوص الإدارية والاستشارية والمحتوى الرقمي باللغة العربية المهنية المتداولة. يجمع الصياغات التي تُثقل النص أو تكشف الترجمة الحرفية أو تجعله يبدو مكتوباً آلياً، ولكل صياغة بديل بحسب السياق ودرجة حكم واضحة.

القاموس الكامل في ملف [DICTIONARY.md](DICTIONARY.md).

## لمن هذا القاموس

- كتّاب الأدلة والسياسات والإجراءات واللوائح.
- المستشارون ومعدّو التقارير والعروض الفنية.
- فرق الموارد البشرية وكتّاب بطاقات الوصف الوظيفي.
- مصممو المواقع والتطبيقات وكتّاب نصوص الواجهات.
- من يستخدم نماذج الذكاء الاصطناعي في الكتابة العربية ويريد نصاً يُقرأ كأنه من كتابة إنسان متمرس.

## محتواه

| القسم | ما يغطيه |
| --- | --- |
| أ. الصياغة | المصادر الصناعية، والترجمة الحرفية، والتعابير المترجمة، والمبالغة، والاستعارات، والحشو، والربط، والمراسلات، والقوالب البحثية |
| ب. أنماط الشكل والبنية | النقطتان بعد عبارة قصيرة، والخط العريض في أول البند، والشرطة الشارحة، و«ليس… بل»، والعناوين بصيغة سؤال، والخواتيم الجاهزة |
| ج. اللغة والترقيم | العدد والمعدود، والمطابقة، والإملاء، وعلامات الترقيم العربية، والأرقام والتواريخ |
| د. المحتوى المهني | الادعاءات والأرقام، والسياسات والإجراءات، والتقارير والمحاضر، والموارد البشرية، والمصطلحات المترجمة، ومصطلحات نظام العمل السعودي، ونصوص الواجهات |

ويختم بأمثلة تحرير كاملة وقائمة تحقق قبل التسليم.

## درجات الحكم

| الدرجة | المعنى |
| --- | --- |
| يُحذف | صياغة تُستبدل في كل الوثائق دون استثناء |
| يُراجع | تُستبدل إذا أثقلت النص أو أخفت المعنى، وتبقى إذا أدت معنى محدداً |
| مقبول في سياقه | تعبير سليم يُحتفظ به في موضعه |

## طريقة الاستخدام

اقرأ القسم المناسب قبل الكتابة، ثم راجع النص بقائمة التحقق في آخر القاموس. والمعيار هو العربية المهنية المتداولة السليمة، فلا يُصحَّح الاستعمال الشائع السليم إلى صيغة أفصح.

ولمستخدمي نماذج الذكاء الاصطناعي، يمكن إرفاق ملف القاموس مع الطلب، أو وضعه مرجعاً في تعليمات المشروع أو المهارة، مع توجيه النموذج إلى تطبيق أحكامه.

## الفاحص الآلي

يضم المستودع أداة فحص في مجلد `tools` تقرأ مدخلات القاموس نفسه، فتلتقط في أي نص كل صياغة حكمها «يُحذف»، وتطبق قواعد الشكل والبنية واللغة، ومنها «ليس… بل»، والنقطتان بعد عبارة قصيرة، والخط العريض في أول البند، والشرطة الشارحة، والعدد والمعدود، وعلامات الترقيم الإنجليزية، وموضع تنوين الفتح. تعمل ببايثون 3 دون أي مكتبة إضافية، وتقبل ملفات Word والنص وMarkdown وHTML.

```bash
python3 tools/arabic_lint.py الملف.docx          # ملاحظات «يُحذف»
python3 tools/arabic_lint.py الملف.docx --all    # ومعها مدخلات «يُراجع»
python3 tools/arabic_lint.py الملف.md --json     # تقرير بصيغة JSON
```

يذكر التقرير رقم السطر والعبارة والقسم في القاموس والبديل المقترح، ويعود برمز خروج 1 عند وجود ملاحظة حكمها «يُحذف»، فيمكن استخدامه في الفحص الآلي قبل النشر. وأي مدخل يُضاف إلى جداول القاموس بحكم «يُحذف» يدخل في الفحص تلقائياً.

الأداة تلتقط الصياغات المعروفة والأنماط الظاهرة، ولا تغني عن قراءة النص.

## طريقة الإعداد

جُمعت مدخلات القاموس من البحث في الاستعمال الفعلي للعبارات والكلمات على الإنترنت، ثم رُوجعت على مراحل بعدة نماذج للذكاء الاصطناعي، وحُررت في كل مرحلة على معيار الكتابة الإدارية السعودية المتداولة. وكل بديل وحكم في القاموس اعتمده المُعِدّ بعد مراجعته بنفسه، والأحكام النظامية فيه مرجعها النص الرسمي لنظام العمل.

## المساهمة

الإضافات والتصحيحات مرحب بها عبر طلبات الدمج أو البلاغات. يُرجى أن يتضمن كل مدخل جديد الصياغة، والبديل بحسب السياق، ودرجة الحكم، ومثالاً إن أمكن.

## الترخيص

منشور بترخيص المشاع الإبداعي، نسب المصنف 4.0 دولي (CC BY 4.0). يجوز النسخ والتعديل والاستخدام التجاري بشرط نسبة العمل إلى صاحبه.

إعداد محمد رشاد عاقول.


---

<div dir="ltr">

# Arabic Professional Editing Dictionary

An open reference for editing administrative, consulting and digital content in plain, commonly used professional Arabic. It collects phrasings that weigh text down, reveal literal translation or make it read as machine-written, and gives each one a context-based alternative and a clear verdict.

The full dictionary is in [DICTIONARY.md](DICTIONARY.md) (written in Arabic).

## Who it is for

- Writers of manuals, policies, procedures and bylaws.
- Consultants and authors of reports and technical proposals.
- HR teams and writers of job-description cards.
- Website and app designers and interface copywriters.
- Anyone who uses AI models to write Arabic and wants text that reads as written by an experienced professional.

## Contents

| Section | Coverage |
| --- | --- |
| A. Wording | Artificial verbal nouns, literal translation, translated idioms, overstatement, metaphors, filler, connectors, correspondence, research clichés |
| B. Form and structure patterns | Colon after a short lead phrase, bold lead-ins on list items, explanatory dashes, «ليس… بل» ("not… but"), question-form headings, stock closings |
| C. Language and punctuation | Number–noun agreement, gender and plural agreement, spelling, Arabic punctuation, numbers and dates |
| D. Professional content | Claims and figures, policies and procedures, reports and minutes, HR, literally translated HR terms, Saudi Labor Law terminology, interface copy |

It ends with full before/after examples and a pre-delivery checklist.

## Verdicts

| Verdict | Meaning |
| --- | --- |
| يُحذف (remove) | Replaced in every document without exception |
| يُراجع (review) | Replaced when it weighs the text down or hides the meaning; kept when it carries a precise meaning |
| مقبول في سياقه (acceptable in context) | Sound wording kept where it is, explained if needed |

## How to use it

Read the relevant section before writing, then check the text against the checklist at the end of the dictionary. The standard is sound, commonly used professional Arabic, so common correct usage is not "corrected" into a more classical form.

For AI users, attach the dictionary file to the request or add it as a reference in the project or skill instructions, and direct the model to apply its verdicts.

## Automatic checker

The `tools` folder contains a checker that reads the dictionary itself. It flags every "remove" entry found in a text and applies the form, structure and language rules, including «ليس… بل», colons after short lead phrases, bold lead-ins, explanatory dashes, number–noun agreement, Latin punctuation inside Arabic text and the position of fatha tanween. It runs on Python 3 with no extra packages and reads Word, plain text, Markdown and HTML files.

```bash
python3 tools/arabic_lint.py file.docx          # "remove" findings
python3 tools/arabic_lint.py file.docx --all    # plus "review" entries
python3 tools/arabic_lint.py file.md --json     # JSON report
```

The report gives the line number, the matched wording, the dictionary section and the suggested alternative. The exit code is 1 when a "remove" finding exists, so it can run in automated checks before publishing. Any entry added to the dictionary tables with the "remove" verdict is picked up automatically.

The checker catches known phrasings and visible patterns only. It does not replace reading the text.

## How it was built

The entries were collected by searching real-world usage of phrases and words on the web, then reviewed in stages with several AI models and edited at each stage against plain Saudi administrative writing. Every alternative and verdict was reviewed and approved by the author, and the labor-law items refer to the official text of the Saudi Labor Law.

## Contributing

Additions and corrections are welcome through pull requests or issues. Each new entry should include the wording, the context-based alternative, the verdict and, if possible, an example.

## License

Published under the Creative Commons Attribution 4.0 International license (CC BY 4.0). You may copy, adapt and use it commercially, provided you credit the author.

Compiled by Mohamed Rashad Akoul.

</div>

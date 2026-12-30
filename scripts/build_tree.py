import json
from pathlib import Path

def pdf(fid, name, size_kb, mod="2026-12-02"):
    return {"id": fid, "name": name, "ext": "pdf", "mime": "application/pdf", "sizeKB": size_kb, "modified": mod}

def img(fid, name, ext, size_kb, mod="2026-01-30"):
    return {"id": fid, "name": name, "ext": ext, "mime": f"image/{'jpeg' if ext=='jpg' else ext}", "sizeKB": size_kb, "modified": mod}

def gdoc(fid, name, size_kb=1, mod="2026-11-29"):
    return {"id": fid, "name": name, "ext": "gdoc", "mime": "application/vnd.google-apps.document", "sizeKB": size_kb, "modified": mod}

def folder(fid, name, folders=None, files=None):
    return {"id": fid, "name": name, "folders": folders or [], "files": files or []}

tree = {
    "site": {
        "title": "تجارة القاهرة — سنة أولى",
        "subtitle": "كل المحاضرات والكتب والامتحانات السابقة في مجلدات منظمة وسهلة",
        "term": "دفعة 2027 • Master Mind Team",
        "appsScriptUrl": ""
    },
    "rootFolderId": "1fE6S_-LC5RnOyoBGisBywSHKNCxA3Y0_",
    "lastSynced": "2026-12-30T19:53:00Z",
    "folders": [
        folder("1V6RGF3EFV0El_Nf_-W2Lexy4lEMrxf-h", "دفعة 2027 — الترم الأول", [
            folder("1XHq494fPel37zQgSWeFVSNPsfcibvfni", "مقدمة في الإدارة", [
                folder("1cYPZUyXMDnIcGOiwo-FzcCxqVSxTqQaE", "محاضرات", [
                    folder("1nnOZHlCe-RQxXNwf7iEho9DG1_aAxqup", "المحاضرة الأولى", [], [
                        pdf("18Px4_KPyZKH1licvR1kkyx3ZJHk_h7uo", "ورق المحاضرة الاولى مقدمة ف الاداره _ د. هشام البحيري.pdf", 5222, "2026-11-25"),
                        img("1jmg8KerDbrKIWS3U7H7cE9tjN210fcsf", "صورة ملخصة الفصل الاول.png", "png", 5632, "2026-10-05"),
                        pdf("1tWCZcroUOB88aWPiQRq7aig7t5gnB1ur", "بريزنتيشن الفصل الاول.pdf", 17715, "2026-10-05"),
                        pdf("1VB37oH3hT2yWZFeUOaFGfjTwd8mFsvqa", "المحاضرة الاولى مقدمة ف الاداره _ د.محمد ايمن عشوش.pdf", 2458, "2026-10-05"),
                        pdf("1NRC5JzFmosbbp3CKFQ55Tv4V-S07-4W8", "المحاضرة الأولي ادارة د. ايمن عشوش.pdf", 547, "2026-11-25"),
                        pdf("10k-OTNB7BulFUUn6o10IC5X8qm9ebNCm", "المحاضرة 1 إدارة هشام البحيري.pdf", 989, "2026-11-25"),
                        pdf("1FvZ_HE7gW4OUWoMEVTpNxIfAv1mifcCk", "المحاضرة 1 إدارة ايمن عشوش خط تاني.pdf", 1536, "2026-11-25"),
                        pdf("10h8eA2Fk2PXzVtzaj1472slvVWGcv-sB", "السكشن الاول إدارة محمود عبدالقوي.pdf", 1126, "2026-11-25"),
                        pdf("130575J1cldstHR9Kd-xOhqV2dxdcGGJ9", "الجزء الثاني من المحاضره الأولى مقدمه في الإداره د أيمن عشوش.pdf", 280, "2026-11-17"),
                        pdf("1q5TZAySk3qT2QrW6azjgkISX5MAzrrMo", "الجزء الأول من المحاضره الأولى مقدمه في الإداره د أيمن عشوش.pdf", 245, "2026-11-17"),
                    ]),
                    folder("1BpeJn_e4pnQMENpLkCqvvv0thoPAU8YY", "الأسبوع الثاني", [], [
                        pdf("102tnmi6EaE_xAYSUHgF3iN6-kcL-NE8T", "المحاضرة 2 إدارة د.دعاء رستم.pdf", 3584, "2026-12-02"),
                    ]),
                    folder("1QYR5eUHj16uwc7S4s7GWBYhMWcR6RjBh", "الأسبوع الثالث", [], [
                        pdf("1E2zfZtE4OjBtuRvEUO3AWLYX-9A3x27W", "المحاضرة 3 إدارة د.دعاء رستم.pdf", 2560, "2026-12-02"),
                    ]),
                    folder("1HQ-z8F89v99DWIHkQH62L8VI7tezg18u", "الأسبوع الرابع", [], [
                        pdf("1zSVJIO9RRhc1mqexl8K4NcFuUr0J36Yo", "المحاضرة 4 إدارة د.ايمن عشوش.pdf", 2150, "2026-12-02"),
                    ]),
                    folder("1l0XcEuTxzHmtSUxTjQSosdeC5iOusV1X", "الأسبوع الخامس", [], [
                        pdf("1hXrwQ1CqJmp2pHauF5Sjm6eDWRUtt4rF", "المحاضرة 5 إدارة د.ايمن عشوش.pdf", 1946, "2026-12-02"),
                    ]),
                    folder("1Bx4lFf2833KimOP12pBLyoUZn91xm9eL", "الأسبوع السادس", [], [
                        pdf("1xB_5wx2_cQ0m7WOzg38BkD19Xs1nDYqZ", "المحاضرة 6 إدارة د.ايمن عشوش.pdf", 2458, "2026-12-02"),
                    ]),
                    folder("1ifd-oKkBgGFRKE3fo1ccJxsKl-CDLr2N", "الأسبوع السابع", [], [
                        pdf("1DUkQZv3a9rFTGUvDLnNy0VPoYkDW5UkM", "المحاضرة 7 إدارة د.ايمن عشوش.pdf", 2355, "2026-12-02"),
                    ]),
                    folder("1FHffsX2QOhyA4QGsvt_3Im95WFoa8-Sf", "الأسبوع الثامن", [], [
                        pdf("1d_aDNQw38IgWlsWzSEPICcUC_p4DG401", "المحاضرة 8 إدارة د.دعاء رستم.pdf", 3379, "2026-11-27"),
                        pdf("1d5BmoVFZYiajXb3OA0mRFuCEObXSoXhH", "المحاضرة 8 ادارة د.ايمن عشوش.pdf", 2662, "2026-11-29"),
                        pdf("1-8Rp1lqI5N-d-pUJFlRK5XKlb47LLMa9", "إدارة - محاضرة 8 - عشوش.pdf", 2253, "2026-11-27"),
                    ]),
                    folder("1mqcO26Q7Gh7vpscoMV8SdQRJcxWq4D22", "الأسبوع التاسع", [], [
                        pdf("1LWbCCmM-s3lXhhYF4_84cFNFosH03VRa", "المحاضرة 9 إدارة د.ايمن عشوش.pdf", 5427, "2026-11-29"),
                        pdf("18C-S6FBd1-wfqyGHdd8LXlmo5Wp3ri6c", "المحاضرة 9 إدارة د.ايمن عشوش (نسخة أخرى).pdf", 3174, "2026-11-27"),
                    ]),
                    folder("1P24zk42neyqjtEDuBjIPRSTqpX4NWS9J", "الأسبوع العاشر", [], [
                        pdf("1jETMKM9vyuAKvjrx_1Tnyr0fpHJQ91Ck", "المحاضرة 10 إدارة د.ايمن عشوش.pdf", 5120, "2026-12-02"),
                    ]),
                ]),
                folder("1YvDSOt_pVCWT3MqmmQD8T2OH6-7ySxhl", "امتحانات سابقة بابل شيت", [
                    folder("187T7R3LrgLA2l4v5QHYoWXRQKTOx610Q", "ميد تيرم", [], [
                        pdf("1mXo5VXk6hSLapLwSSiFaVgWbL28dNARD", "ميد تيرم ادارة انتظام التيرم الاول 2025.pdf", 1229, "2025-04-21"),
                        pdf("1b0Zuk810VlJxWLBMfoxOLdpjSmdBWPz-", "حلول امتحانات ادارة.pdf", 20480, "2025-04-21"),
                    ]),
                    folder("19J4c1nCMZNiqmyubqYwoE9I19YiqKNXA", "فاينال", [
                        folder("15FLjoREw-sfAq9IlF2COa0L5qLI1am84", "انتظام", [], [
                            pdf("1bTLd4G9QYf31n80hdiRzc1zrFYWby6Wy", "فاينال ادارة الترم الاول بابل شييت 2025.pdf", 6554, "2025-08-26"),
                        ]),
                        folder("1wRngOBiiom6flBtqW6MPwwT73mCzE8KW", "انتساب", [], [
                            pdf("1R5WQ09ul-0mve1MfOYntZ_oX3vim21Ih", "فاينال مقدمة في الادارة انتساب 2025.pdf", 6144, "2025-06-27"),
                        ]),
                    ]),
                    folder("1V6aNDE-JNvk60EURUu4IBT38rv0L9Nvu", "أسئلة", [], [
                        pdf("1tXjeqJ4Duuzz0_smmkjMFNa7oU0QMe_5", "بنك اسئلة هام ومتوقع ادارة 2025 ا. هشام عبدالله.pdf", 1126, "2025-04-21"),
                    ]),
                ]),
            ], [
                pdf("1NeWQ6OkTRdQbnizret5dphLTBmj-sLh4", "كتاب مقدمة في الادارة.pdf", 3072, "2026-11-17"),
                pdf("1002xlYO81ZHQlTgP4cP0ZjsnWaG9fXzw", "أسئلة ادارة بابل شييت.pdf", 934, "2026-12-02"),
            ]),

            folder("1hIEjGRLo0yKk2Rn64hgqnuVlNUAaDy06", "مبادئ الاقتصاد", [
                folder("1vzaQ6-yh5jb1NcL8UGev3KYbmzwuaQqS", "المحاضرات", [
                    folder("1TuCiZmeJ7SlQlYi0XpsTG97bpSsPj942", "الأسبوع الأول", [], [
                        pdf("1RyvhPlIcTsavXYjRanEc4-JamResIQPZ", "المحاضرة 1 اقتصاد د.سماح.pdf", 1229, "2026-11-27"),
                        pdf("1u2rfUMqEK-XgkKpyU6Fe8PZ6CmkmyS3U", "الأولى اقتصاد.pdf", 428, "2026-12-02"),
                    ]),
                    folder("14sLyPJ6jkv1ciVrQTxoWxi3yTIzyBSTx", "الأسبوع الثاني", [], [
                        pdf("1NcwCORoXRs0bYCchkPflfw1SfsMqLErM", "التانيه اقتصاد.pdf", 1843, "2026-12-02"),
                    ]),
                    folder("1BTkaZOyhWe13UkMrq5669PTTKlmb4CC7", "الأسبوع الثالث", [], [
                        pdf("1G8OYMYXKKep6W67D2rmG0-LaymGqFfQm", "التالتة اقتصاد.pdf", 921, "2026-12-02"),
                    ]),
                    folder("1aA4axvpxqBRV3ymHEUqPih_QTjSoz1gk", "الأسبوع الثامن", [], [
                        pdf("1sfyWNq6GuV_we5Kwit64eCWVqWh6BpSB", "اقتصاد - محاضرة 8 - سماح المرسي.pdf", 1126, "2026-11-27"),
                    ]),
                    folder("1ctXu1Yss-Kc2gUG4BO7mRegc_VZYGSfj", "الأسبوع العاشر", [], [
                        pdf("1gCY6-DEtfgiopDnT-6qYIvnJIohxU1OU", "المحاضرة 10 اقتصاد.pdf", 2150, "2026-12-01"),
                    ]),
                    folder("17-PttOBdEGCm7BQl4ZGNrVNP5QLFKzT5", "ملازم وملخصات مجانية", [], [
                        pdf("1j3pdwHfvpV1K12fWLjzcEMthfPQXIEUn", "الفصل الاول اقتصاد فاينال.pdf", 2355, "2026-11-27"),
                        pdf("13qKa_vG6AB-zJTrqirLth9rLmQISCX-G", "الفصل الثاني اقتصاد فاينال.pdf", 2355, "2026-11-27"),
                        pdf("1084gmPXwCCB71Rs2ei_ChCnAfjWTduO4", "الفصل الثالث اقتصاد فاينال.pdf", 2355, "2026-11-27"),
                        pdf("1pOjWbqyY8_NQr6i83tgeIY05jtKJMfR_", "الفصل الرابع اقتصاد فاينال.pdf", 2355, "2026-11-27"),
                        pdf("1xSL5AEZ552IfbwrvqJ1P5TQnjhatqwzn", "الفصل الخامس اقتصاد فاينال.pdf", 2355, "2026-11-27"),
                    ]),
                ], [
                    pdf("1cy7dpV9UeQi62H24aGKusu4NsCpV2zrF", "أول خمس فصول اقتصاد.pdf", 1229, "2026-11-25"),
                ]),
                folder("1RwvUNZMpLCEx2ArEcqt3v8nOaXB5OOu9", "أسئلة", [], [
                    pdf("1k68nTrJsUeZJlzo8h16QzStq2iRRqDFv", "نموذج متوقعه اقتصاد حسن اشرف.pdf", 3174, "2025-06-24"),
                    pdf("1wvLoS4sXJucs36uviCEXlC8-3v9KHSZ1", "بنك اسئله اقتصاد د حسن اشرف.pdf", 849, "2025-06-23"),
                    pdf("15kqljglAOXuuRaqIH_De1_CQaG-k8IK0", "الاقتصاد اسئلة.pdf", 195, "2025-06-23"),
                    pdf("17F4Nv58uGAEUR8MvP4vCmqN8QdL2T6T6", "اسئلة على كل فصول الاقتصاد بابل شييت.pdf", 6758, "2025-09-12"),
                    pdf("1Mzdm7MgJ94p7EYWvBs0NH4tPM6DUiRbZ", "اسئلة د خديجة الاعسر.pdf", 813, "2025-06-24"),
                    pdf("1sl9ZKLQF9QQHBafn3_grTgdg5hprKeAF", "أسئلة بابل شيت اقتصاد.pdf", 129, "2025-06-24"),
                ]),
                folder("10Xen9zQPDlJ6A4UV_JIf3BWfWgERVzrn", "امتحانات سابقة بابل شيت", [
                    folder("1XALbUxoXmy3L0ZYTva81HVlKjAA86TMd", "ميد تيرم", [], [
                        pdf("1WlRjspmGRx53A37FdrJBrXxj2pBoNrrI", "ميد تيرم اقتصاد بابل شييت 2025.pdf", 989, "2025-08-25"),
                    ]),
                    folder("1sF1w7CRfUhtoDQc2FrmY5NbNlA_QyVO4", "فاينال", [
                        folder("1ZkT3aW2HlectvmDo7OOQJYsXsyGYrL-9", "سنوات سابقة", [], [
                            pdf("1dKPPfr5U4jWs42YpWG1lwH83RyHtuRlm", "امتحان الاقتصاد 2024 كريم احمد بارت 1.pdf", 257, "2025-04-21"),
                            pdf("1DpeJTG1saf6SacZFH49FMeGnBTnI3kMc", "امتحان الاقتصاد 2022.pdf", 606, "2025-04-21"),
                            pdf("1TYGvPlE6009SED5WaG_Vz8lGW7K0UGMY", "الاقتصاد السنه السابقه امتحان.pdf", 536, "2025-04-21"),
                        ]),
                        folder("1V-XB9ixB6KSbVsm229yXA2Kg4NKnoY8P", "انتظام 2025", [], [
                            pdf("1j0moYbtNsmsMGa3psqTRX6idKPuvNJFO", "فاينال اقتصاد بابل شييت 2025.pdf", 1434, "2025-08-25"),
                        ]),
                        folder("1tr5vMTUfbLNFVfMP8BVqiU0y3A-zDy-J", "انتساب 2025", [], [
                            pdf("1anIKSMLxw-qv-V40CBgTFRsr6VJwNiTf", "فاينال مبادئ الاقتصاد انتساب 2025.pdf", 5018, "2025-06-27"),
                        ]),
                    ]),
                ]),
            ], [
                gdoc("1mCdaFPURes4IHvvoo7iYNGisHB3XDlFdh52ibX6qjHc", "كتاب الاقتصاد", 1, "2026-11-29"),
            ]),

            folder("1PtnpBwrzA5shVxAPY_EDoZu-DkwoMwty", "قضايا مجتمعية", [], [
                pdf("1ql_iurwPiTLGuueiiJGmiUQLtVn2BNbd", "مقرر القضايا المجتمعية.pdf", 4506, "2026-11-27"),
                pdf("1Eqff4uEc-hu8IM6ArT2yFdDzStsghyZx", "قضايا مجتمعية.pdf", 410, "2026-11-25"),
            ]),

            folder("1Q-nJr8nBMzjqDy0rk6wjFxFk9R7AV07F", "سيكولوجية الإبداع", [
                folder("14RXi2xeGaFMdwhbbhucBf-vQOKBPFJSU", "المحاضرات", [
                    folder("1gwEk0Lp-jlye1GnEidR0z-LfIvd0yJeo", "الأسبوع الأول", [], [
                        pdf("1CQefgY_0VP5KoWghOaNJLPFg85EAKaTq", "المحاضرة 1 سيكولوجيه الابداع د.منى درويش.pdf", 656, "2026-11-25"),
                        pdf("163deJG1zIXiwWYgVbcqzH4AqRlLp2p4G", "الفصل الاول سيكولوجية الابداع.pdf", 4608, "2026-11-27"),
                    ]),
                    folder("1Fwfrd-Xt_YrcZ_6TtYxAvkGL7WTwB9fB", "الأسبوع الثاني", [], [
                        pdf("11dh5haHKJVxHTnyVxde9VSXU5PGIlDBW", "الفصل الثاني سيكولوجية الابداع.pdf", 4506, "2026-11-27"),
                        pdf("1w5kgYPlECNn_wuuGV09hgtvitjrr5N4n", "التانيه سيكولوجية.pdf", 356, "2026-12-02"),
                    ]),
                    folder("1Y4N1_KXjgtZtStQMQhWdQipfBbzPuWF3", "الأسبوع الثالث", [], [
                        pdf("13JU_Hz4YZ1rEcO0GhfgmqtZVyDRWpILe", "التالتة سيكولوجية.pdf", 2150, "2026-12-02"),
                    ]),
                    folder("113Jdo4mr5lBjy7pYaU8qYx0mgsOD6hXx", "الأسبوع الرابع", [], [
                        pdf("1w8ozUhmLShrUS3b0mCPSkc4RUTGP6H5Q", "الرابعة سيكولوجية.pdf", 3174, "2026-12-02"),
                    ]),
                    folder("1afT-b3H-5Vr7cC4tc_v7ujTUA-NTniZu", "الأسبوع الثامن", [], [
                        pdf("1cqLXfD07voqU7xktBHxr62Jl676say8h", "سيكولوجية - المحاضرة 8 - أولى.pdf", 2560, "2026-11-27"),
                    ]),
                    folder("1496vhBy_rq37s_tmqFSQIaOHd0ZpvAqg", "الأسبوع العاشر", [], [
                        pdf("1BVfNnT_V-OFCDplOcSJQAkiNk3uC3yxM", "المحاضره 10 سيكولوجيه الإبداع.pdf", 1434, "2026-12-02"),
                    ]),
                ]),
                folder("18n9Uohv3s5pZK7p-B_FeIObWTFAoy2Zo", "أسئلة", [], [
                    pdf("1FmI_uZpZ6aKKLOMBmtNUF6Nl6BRktoXf", "امتحانات سيكولوجية اسماء العناني.pdf", 3174, "2025-04-21"),
                ]),
                folder("1_WYuSvP0BzOEoIb0Sq5mmkXvusRPIlvd", "امتحانات سابقة بابل شيت", [
                    folder("1xAPGAIcQ9yZJ1DrrATMzZBQlRa29nNGf", "ميد تيرم", [
                        folder("1PSMg1eZ23ulhmoLIWX5RUrGeLtPoCrLs", "12-11-2023", [], [
                            pdf("1hujDb2YERVnCa-d44xhBKgZIsdAdjAH7", "حلول إمتحانات ميد ترم سيكولوجية.pdf", 2867, "2025-04-21"),
                        ]),
                    ], [
                        pdf("1u1P4UFnn57BSy63YzSzPBNgW2MnP92Mp", "ميد تيرم سيكولوجية انتظام بابل 2025.pdf", 1638, "2025-08-26"),
                    ]),
                    folder("1QDDk7EiWLVQ3DjL3IFHeq2EcF2EdAvNa", "فاينال", [
                        folder("1K8xTeL1r1Vv0mlXVPn0nYyxFpnRHzQqm", "23-1-2023", [], [
                            pdf("1rVMrX1a6yDfmyIPhxHjC9b5z_4M0_coe", "امتحان سيكولوجيا ابداع - Cairo University Commerce.pdf", 276, "2025-04-21"),
                        ]),
                        folder("1wVvJbsAAoAghFUVnxCyFNk8z4B_2xZg9", "20-1-2025", [], [
                            pdf("1jyy7nfZPPS6NuSKCD6hBtm-X1yTZMrIS", "فاينال سيكولوجية انتظام بابل 2025.pdf", 2560, "2025-08-26"),
                        ]),
                    ]),
                ]),
            ], [
                pdf("11tr8M15a4j1K2R8nuf3EG_yUkoOFHtR0", "كتاب سيكولوجية الابداع.pdf", 8294, "2026-11-17"),
                gdoc("12WtzDuL50bdlZXuhSS-_tac5BHt837-oXr4HIIQjb_E", "باور بوينت مادة السيكولوجيا بالكامل مع المعجم", 1, "2026-11-29"),
                pdf("1GhCiKUhhp2moxrJ2dWcDaPvIl1ETB_bJ", "المعجم - سيكولوجية الابداع - Omaima Saeed.pdf", 593, "2026-11-27"),
            ]),

            folder("15iZKy6B209lQfA4IiIvD8AnY99xbUUOl", "سلوك تنظيمي", [
                folder("1BKvJ_1mTXEwR6bLMwOprNXEuMEsyT4Gb", "محاضرات", [
                    folder("1nIYbEjNKmqKWHQR4QucGdiviVglFIenZ", "الأسبوع الأول", [], [
                        pdf("1o7D0pP-LlBq-aYwQMpOcF39j7ddXvMYY", "المحاضرة 1 سلوك تنظيمي.pdf", 471, "2026-11-25"),
                    ]),
                    folder("1JC8-pQ11QpZMFZR_BUQhalqLEW4f45u-", "الأسبوع الثاني", [], [
                        pdf("1i2hFNo2W5IMezywb3s20VKqmauC3YLVR", "اول فصلين سلوك د.عايدة معوض.pdf", 2867, "2026-11-27"),
                        pdf("1sT93f4Fy4ABPYIWUpHxpFRNydD8CAr3M", "المحاضرة 2 سلوك عايدة معوض.pdf", 900, "2026-11-27"),
                    ]),
                    folder("1E4u7SgrS6vWYbsyY9-XeDA876Cy_sasi", "الأسبوع الثالث", [], [
                        pdf("1B8nYxhiyi8Z0pMonhsvNY7YQeWajOOQ-", "محاضرة 3 سلوك عايدة.pdf", 747, "2026-11-27"),
                        pdf("1t2lGsx521Kl16GBdp5g__3PZwIyA4yxa", "المحاضره السلوك التنظيمي.pdf", 850, "2026-11-27"),
                    ]),
                    folder("1QTqO2DCLOZnyWFkg2lF4A6PQmamBvEgX", "الأسبوع الرابع", [], [
                        pdf("1wprYgE3E8X0AUB_CbvUMlGjJU4TnSPlX", "محاضرة 4 سلوك تنظيمي د.عايدة معوض.pdf", 861, "2026-11-27"),
                        pdf("1znS2R3j6JPFpJ_Fx1OxuJS_zcYIjDl1x", "سلوك تنظيمي محاضرة 4.pdf", 1229, "2026-11-27"),
                    ]),
                    folder("1Ev2IC1lceyCqUBZZr1MRabEuhcEgowkv", "الأسبوع الخامس", [], [
                        pdf("1HtlpAnv4dbAHWwQX7cD47riwIerxgnUO", "السلوك تنظيمي المحاضره 5.pdf", 1536, "2026-11-27"),
                    ]),
                    folder("1_UTfn7-Ko-PcNZXX3Y2kam1vPSuUbe3G", "الأسبوع السادس", [], [
                        pdf("1v8MlKzu3QeNcrRyFA5M0ivYGMMiODaHv", "المحاضرة 6 سلوك تنظيمي د.عايدة.pdf", 1741, "2026-11-27"),
                    ]),
                    folder("1irGQfCD-tAAqZparOepxUx0LiI8qNL1Y", "الأسبوع السابع", [], [
                        pdf("1ENUb78gFphf9SBZjiU8rTc4iFHPZtpl9", "المحاضرة 7 سلوك تنظيمي د.عايدة.pdf", 806, "2026-11-27"),
                    ]),
                    folder("125uYCYdpDEuaa618qphfawRrv60_IUhf", "الأسبوع التاسع", [], [
                        pdf("1u-y2Pmpj3Q1VOFuEFmnSZ73Q9KnhwaRO", "المحاضرة 9 سلوك عايدة.pdf", 702, "2026-11-27"),
                    ]),
                    folder("12XjL2A-HwAJxbw35bfUjjyfXvm7kDYqr", "الأسبوع العاشر", [], [
                        pdf("1M1sNEo_Tkbyg7W97DJ_klGpxAT45AbFm", "المحاضرة 10 سلوك تنظيمي.pdf", 688, "2026-12-01"),
                    ]),
                ]),
                folder("1uDh9vSgsOvJfFE1iwg0MmgB4GDcN2kwN", "أسئلة بابل شيت", [], [
                    pdf("1DoyL-54WPiOLpY0RLu8LZcG1uC5XJT0G", "أهم الاسئله في السلوك التنظيمي - محمود عيد.pdf", 358, "2025-06-23"),
                    pdf("1WYtrsIso_DARC3laTwNQpSAvAFGhMXa_", "اسئلة د رباب لميد تيرم السلوك التنظيمي.pdf", 5018, "2025-06-24"),
                ]),
                folder("1dwlGIvkVsea4H0SB11Q8rJ36wMZgfPhw", "امتحانات سابقة بابل", [
                    folder("17pjqrVj_is0bzLEbqqGiff5Kw3ez-Wcq", "ميد تيرم", [
                        folder("13Dcx4Dm9WqtJzAWoZSrFI00ipi7Vf3Cc", "18-11-2024", [], [
                            pdf("1nT_YuQPakQKDDz_TZUTjc6pD9MEGBcyf", "ميد تيرم سلوك تنظيمي بابل شييت 2025.pdf", 1843, "2025-08-25"),
                        ]),
                        folder("1IEkefo3GAIgIISZurdg9CDaBRjeX7ndB", "14-11-2022", [], [
                            pdf("1MRpTURyHP3jnSFehWesLrsvlSunxsyVH", "حل امتحان السلوكية ميدترم 2022.pdf", 497, "2025-04-21"),
                        ]),
                    ]),
                    folder("1AeZavPlO2j4eq2ydS32uhqS7XOxDdx9o", "فاينال", [
                        folder("1UgI2Rl3eE4uiGLe1aPYurExfpw4OPU7q", "انتظام 2-1-2024", [], [
                            pdf("1juz8yZDiwLflYOK96s9aR3IvURIa0k91", "امتحان انتظام سلوك تنظيمي (د ياسر صابر).pdf", 8294, "2025-04-21"),
                        ]),
                        folder("1orCfLTW7iKPcLfBatRLj1yiRZojQqJL9", "انتساب 2-1-2024", [], [
                            pdf("12fCa1R4rFsRhU5PGcprjV_8a70UkQJl6", "امتحان انتساب سلوك تنظيمي (د ياسر صابر).pdf", 8499, "2025-04-21"),
                        ]),
                        folder("1ouVpSE5asdN3N0Jg2dlnt51F-e6jcQj_", "29-12-2024", [], [
                            pdf("158Pk0QQ6QQhtEvb2LEa4GsCDXOlxp3Bi", "فاينال سلوك تنظيمي بابل شييت 2025.pdf", 5120, "2025-08-26"),
                        ]),
                        folder("1DCELsg_jkOMFwE7t3DeKIaiZYFdfFnaC", "12-11-2023", [], [
                            pdf("148NrjfA3hU6Fq64iW-AbiF3oKj4-9jxS", "حل امتحان السلوكية ميدترم 2023.pdf", 855, "2025-04-21"),
                        ]),
                        folder("1OvLV_p-t8Tw5G-Yrldi6NTQKHFkyrFXr", "4-1-2023", [], [
                            pdf("1kzz-Etu9j-ZCE067YDDQQhQYENY7oISc", "امتحان سلوك تنظيمي السنة اللي فاتت.pdf", 349, "2025-04-21"),
                        ]),
                    ]),
                ]),
            ], [
                pdf("1oIYnhGnijYKybrtkTt6mdqZ3zVtFX5R4", "كتاب السلوك التنظيمي 2025 الجديد - Nefissa Bashry.pdf", 14848, "2026-11-27"),
            ]),

            folder("17dLNRBTcc2bICosOLMtARIo3Dy5KLmf2", "امتحانات سابقة (مجمّعة)", [
                folder("1TbJ8Tvml8b_ufM1a5NCFAqlW21GGK2Nq", "ميد ترم", [], [
                    pdf("1fI8xPhMHdCRhHPB2Rx96lBzEVOSHLrwm", "امتحانات الميد ترم 2026.pdf", 509, "2026-11-30"),
                ]),
                folder("1H0o2QTyBuFlREGjTIMmik38D_7WK_aIv", "فاينال (كل المواد)", [], [
                    pdf("1_gU6cb-pi_R6MD9_O1dcAqwXe5UX3oWp", "محاسبة 2025 انتظام.pdf", 6042, "2026-11-30"),
                    pdf("1QTedzwCJNGLi3v9q-EQMR43Ayj7UgVDW", "محاسبة 2026 انتظام.pdf", 8192, "2026-11-30"),
                    pdf("1VKvmSfjeZEXzaIPJNaOOZ3Tl9QkGytMN", "محاسبة 2023-2024 انتظام.pdf", 7373, "2026-11-30"),
                    pdf("1XpddMJ19GJiV-LU6rnvhG5IQ7g_wTQ_N", "سيكولوجية 2026 انتظام.pdf", 9318, "2026-11-30"),
                    pdf("1tHXij_dFjcF0-Zz1ap34Mdo8cYbytYrp", "سيكولوجية 2025 انتظام.pdf", 4096, "2026-11-30"),
                    pdf("1K7xMU0G5tW0mXehsSyF21a9P414L3R6b", "سيكولوجية 2023-2024 انتظام.pdf", 554, "2026-11-30"),
                    pdf("1RYcv3gXBEaA0BVQl_NUzSoaxo1oof4mp", "سلوك 2026 انتظام.pdf", 4301, "2026-11-30"),
                    pdf("1t2OpwAkLuvLsA-dCWJiX_foBJXvV5KOo", "سلوك 2025 انتظام.pdf", 5018, "2026-11-30"),
                    pdf("1AjhS0fzeblfI522DvKKmsSwwW5W3IUzB", "سلوك 2023-2024 انتظام.pdf", 5120, "2026-11-30"),
                    pdf("12shiZiITNxLh3w40EGhbR4own1O-gVIb", "اقتصاد 2026 انتظام.pdf", 4403, "2026-11-30"),
                    pdf("1clTxFKQwE9HNrDPbUkmXVc3Jf0IMX_0f", "اقتصاد 2025 انتظام.pdf", 3482, "2026-11-30"),
                    pdf("1MvA8lp0qc4fIetyWzyhCycEWcDlvbz14", "اقتصاد 2023-2024 انتظام.pdf", 4198, "2026-11-30"),
                    pdf("1FLa90asbfxRmpxTPW2fqnIp1MJGZQeai", "ادارة 2026 انتظام.pdf", 6861, "2026-11-30"),
                    pdf("1tzbBUshf-ric4Xr1yE8q2idMJD9PI46r", "ادارة 2025 انتظام.pdf", 5939, "2026-11-30"),
                    pdf("10vNYlF1ptgRCjSNcblLsL9QmhNNpFyI-", "ادارة 2023-2024 انتظام.pdf", 597, "2026-11-30"),
                ]),
            ]),

            folder("1eUVfASjQKBa2JfriEp5x_r0xtl1jBNre", "أساسيات المحاسبة المالية", [
                folder("1KGCKHljdb5f90MVfMmeKv5eTXLFUsOv3", "محاضرات", [
                    folder("1R_2tDYYkDi2UrKOqZfnZKhMFPx8UfPHC", "المحاضرة الأولى", [], [
                        pdf("1XcaVTT4O8y9wD67CoxZr1FLCM9ht8Zl-", "المحاضرة الأولي محاسبه د.احمد الصباغ.pdf", 1638, "2026-11-25"),
                        pdf("1B7-sMCFQjLNBbiV_7s3vraU6gAuv8uON", "المحاضرة الاولى محاسبة مالية _ د. احمد الصباغ.pdf", 1946, "2026-11-25"),
                        pdf("1gTO0n02kmRxsdgPpDZPg7PcEafIZSaIc", "المحاضرة الاولى محاسبة د.هالة.pdf", 12493, "2026-10-05"),
                        pdf("1dUvqUm9JGT3PzT8GyOmH2xzEkl4s_yd-", "المحاضرة الاولى المحاسبة د. خالد عبد المنعم.pdf", 4403, "2026-10-05"),
                        pdf("1Zs_x50kld5C6DYcRRLHVusNTdbPMw92C", "السكشن الاول محاسبه محمد صلاح.pdf", 1229, "2026-11-25"),
                    ]),
                    folder("1zlvdKhHCdKniWnL7sJnwbyCl6A2drX05", "المحاضرة الثانية", [], [
                        pdf("1XmPrPS0Dt_sVnL6axZV0oB6XtwTI-RQc", "محاضرة 2 محاسبه احمد الصباغ.pdf", 1024, "2026-11-27"),
                        pdf("1c8D80jXApFj5BvmhxwUONjWg51VLDw2l", "بريزنتيشن الفصل الثاني محاسبة مالية.pdf", 13517, "2026-10-05"),
                        pdf("1Kt_pZ2uOFklMEqBcr6E1siCFyyfnu8hA", "المحاضرة التانية محاسبة د. خالد.pdf", 14848, "2026-10-05"),
                        img("1DBRBhdcmXXC01N0qiz42CldKRw0181XJ", "الفصل الثاني محاسبة مالية.png", "png", 5837, "2026-10-05"),
                    ]),
                    folder("16bFHJCpKgTG9yiizMe5uOd-2FQLWY4Ku", "المحاضرة الثالثة", [], [
                        pdf("1_n2T0F3-wetLZ5mq3ztfBGDZXaMl0Y32", "المحاضرة الثالثة محاسبة د.احمد الصباغ.pdf", 3891, "2026-11-17"),
                    ]),
                    folder("1yPt_Vm_fI4oEtoCQbiSnKFMXXDC1IfuA", "الأسبوع الثامن", [], [
                        pdf("1ycABhEoj3-5Uexv6OIszU3esvtB1rZaa", "محاسبة - محاضرة 8 - خالد عبد المنعم.pdf", 20378, "2026-11-27"),
                        pdf("1KUqH_dc3eqLwV3d3D_GrtYaZL9uwFQcn", "المحاضرة التامنة محاسبة د. هالة.pdf", 4813, "2026-11-29"),
                        pdf("1sC1yo6hReGXL21ZFKzoipJu9M3oD1Kch", "المحاضرة 8 محاسبه د.هالة.pdf", 1229, "2026-11-27"),
                    ]),
                    folder("1nxkkmE4CRsqGNBdD-Ln5GVG2OQKYtxk_", "الأسبوع التاسع", [], [
                        pdf("1P9tmQt2zKh9KvYf4ke3jLAQOzeJvE7uW", "المحاضرة التاسعة محاسبة د. أحمد أبو طالب.pdf", 1126, "2026-11-29"),
                        pdf("1bhJtCGNoNZ3MvhCCAZFjkV1trhHJfZKt", "المحاضرة 9 محاسبه د.احمد ابو طالب.pdf", 1638, "2026-11-27"),
                    ]),
                ]),
                folder("1fbKo0ZVa75xUz3TB4FpFDynf4VPucr3K", "امتحانات سابقة محاسبة مالية", [
                    folder("11xcPFYlsCm3dYV1ssb3OGSmwGRedF_2A", "ميد تيرم", [
                        folder("1LXPvM32i2Ugzs_vl9Le_MebSsFdr71EC", "2025", [], [
                            pdf("1qc_Du5enLwFhppfMwP5yRxeJ4QLZ4YRa", "حل امتحان الميد تيرم محاسبة 2025.pdf", 2662, "2025-04-21"),
                        ]),
                        folder("1xBCH8PpDWmz5Gsb4XIVY3SVdnxT2gRTb", "2024", [], [
                            pdf("1jg4zbJn-vHioxQCSBqDJUDGLuUVzA7u3", "حل امتحانات سابقة محاسبة مالية.pdf", 9728, "2025-04-21"),
                            pdf("1FSgnbHXHqlQvSc7_YSXGlMmBCrj7h4UO", "امتحان ميدتيرم محاسبة مالية 2023.pdf", 2765, "2025-06-23"),
                        ]),
                        folder("11ZyT-MImbPEPXujBarZUM3PYoIH_vyvJ", "2022 - 2023 - 2024", [], [
                            pdf("1h2dqI2z40GErIK3BxMt5nS-lOpcd4JwA", "حلول امتحانات محاسبة مالية د. خالد الغرباوي.pdf", 9421, "2025-06-23"),
                        ]),
                    ]),
                    folder("1XNZ9IwrdgBchjSrYJfJ66g8puwUL7HBx", "فاينال", [
                        folder("14Cow4urFNfJBBpXcHDFtkeRu5fOEfx3Y", "انتظام 2025", [], [
                            pdf("1atf5g7zu6cbFGJUJGsGV2iYvDj0RBOkl", "فاينال انتظام محاسبة مالية 2025.pdf", 1946, "2025-08-26"),
                        ]),
                        folder("1R0zXHmnnJqen-ghfdifozQ4Y6kppKF6I", "انتساب 2025", [], [
                            pdf("1Q5psSchFUnGm9F6Y0IlFtqzWHCTPpPHe", "فاينال اساسيات المحاسبة المالية انتساب 2025.pdf", 6861, "2025-06-27"),
                        ]),
                        folder("1GuPKTFXt8nxeIm1hgF0jbp9JnsAM7A-h", "2024", [], [
                            pdf("1q0SmeycudK2xaJrpoHw7OLBuAob98WGl", "امتحانات محاسبة مالية + نموذج متوقع 2023-2024 نهائي.pdf", 721, "2025-04-21"),
                        ]),
                        folder("1lvLUmKfNMMYboHSyL7u6rp5NOFL5i4jD", "2023", [], [
                            pdf("1S9-_W4QRAAK7dsC1EbeI8UnJqE2OcQU2", "امتحان السنه السابقه محاسبه.pdf", 706, "2025-04-21"),
                        ]),
                    ]),
                ]),
            ], [
                gdoc("1qwBQmAUlCm6hpiH03Xon2Y5dzmm207YQYuEO5zuN6q8", "كتاب المحاسبة المالية", 1, "2026-11-29"),
            ]),
        ]),

        folder("17C8rTWi_8WcTwEYDXaowgnB_-Nl2YzK5", "المواد الإضافية", [
            folder("1-I0SktQrlvNmntk519sRUbHuDGnIAG1X", "مهارات العرض والتقديم", [
                folder("1laVLc24G0QiP5VN1RxPejboQlSpxPxi9", "امتحان 4-2-2023", [], [
                    img("1H3HIHM-bZY6wRWkdQRSAINbKcZv3-GEf", "صفحة الامتحان 1.jpg", "jpg", 451, "2025-01-30"),
                    img("1aMBeWuHnnGy3MqqFGrTT1DJlnvRzM0Da", "صفحة الامتحان 2.jpg", "jpg", 567, "2025-01-30"),
                ]),
            ], [
                pdf("1k7BDX-IUI-XDD1pjwDUOyQ3gIL8Ql4rd", "مهارات عرض 2024.pdf", 246, "2025-07-30"),
                pdf("1fIZWN1K-RPoxHMxmfoF60HYeFLOi_xGW", "مهارات عرض 2024 (نسخة كاملة).pdf", 2048, "2025-07-30"),
                pdf("122e2VRO57xjIxkVaUF0dLZRSoQWn7cww", "مهارات عرض 2023.pdf", 363, "2025-07-30"),
                pdf("1PCLe2CpE5raT_eRMqCsHRav2hie35SL_", "امتحان مهارات عرض سابق.pdf", 149, "2025-07-30"),
                pdf("1kcpch7xwjx88YzePIRXxVcXR8tLc0YsZ", "آخر امتحان مهارات عرض 2024 - Romisaa.pdf", 1024, "2025-07-30"),
            ]),

            folder("1bGurA34H80Yaln3Zx0tiQL1b6LtR7ztb", "مقابلات شخصية", [
                folder("1izlkavCfIgAtycIqKeZwMUQxu19_-9td", "امتحان سابق", [], [
                    img("1DXpWuNb7Nvu-loIyEz2OTl702HllAwHG", "صفحة الامتحان 1.jpg", "jpg", 426, "2025-01-30"),
                    img("1B0bzSfbnFyOxHKc7dDaYqNEKxq5lL0iU", "صفحة الامتحان 2.jpg", "jpg", 475, "2025-01-30"),
                ]),
                folder("138r-oZ9ZbnKEhc9h2y_UnDmyE8TBz0rR", "امتحان 30-1-2025", [], [
                    img("1QOODpSQpWtzpl-uDBhgDbLUu0faMbazd", "IMG-20250130-WA0028.jpg", "jpg", 62, "2025-01-30"),
                    img("1oOTVxTQchHDR4dpr7XBoMsnb2wDUzXjM", "IMG-20250130-WA0027.jpg", "jpg", 109, "2025-01-30"),
                ]),
            ], [
                pdf("10P3NnYzAjOqN2yflpwh2CIty7zkLAQaG", "نموذج متوقع مقابلات شخصية.pdf", 2560, "2025-07-30"),
                pdf("1lvq_FP-dh7ndNtE7hICY-Y6cPRzO_z0d", "مقابلات شخصية 2024.pdf", 206, "2025-07-30"),
                pdf("1LJb9bqMJ8DeC2e34Jsz-deZIKYvYHrNf", "سنين سابقه مادة مقابلات شخصية.pdf", 685, "2025-07-30"),
                pdf("1Tmh4q3xwjmuQDsy0gc-sPNLSoMH6TPP1", "امتحان سابق مقابلات شخصية (M.Medhat).pdf", 1126, "2025-07-30"),
                pdf("1a5gXbMrU8oLaK1Iq67EPSpm0ySSaOwuT", "امتحان المقابلات الشخصية بالنص د. كريم ابو زيد.pdf", 566, "2025-07-30"),
                pdf("1frjA_jDaMP4jnw6RhEjXl2pUefjXKVa5", "امتحان المقابلات الشخصية 2025.pdf", 496, "2025-06-24"),
            ]),

            folder("19anGuN25z9kldR24IPIQEX-EUwCEtrTe", "قضايا مجتمعية", [
                folder("1HszoqlIYamaOqd0ujdrh7PObPtNVAyiK", "امتحان 22-1-2025", [], [
                    img("1KTTHxY9JqSH388EtNNNda2So1yRG2j0u", "صورة الامتحان.jpg", "jpg", 1331, "2025-01-30"),
                ]),
            ], [
                pdf("13s4oLGB2PESwZLmYSjRZMwBh0Iu0lTD3", "أسئلة مادة القضايا المجتمعية.pdf", 3584, "2025-01-23"),
            ]),

            folder("1GBKSYd0mJsiq1aPe4DE8I2Gn6iKSn89O", "رياضة", [
                folder("1q2q9ObtbfLPgiMDPdvO0OTWKAbNTAslV", "امتحان 2025", [], [
                    img("16HVSaSjJliE-o0bzA_0qTKfBH6I6z8kC", "صفحة الامتحان 1.jpg", "jpg", 565, "2025-01-31"),
                    img("1WEUX49nEB7IrYt2gzPOJLGetMleA739H", "صفحة الامتحان 2.jpg", "jpg", 679, "2025-01-31"),
                ]),
                folder("1V7vvFPa5Cxw8Bp9k4Ymga9OPMb_EqzaU", "امتحان 2021", [], [
                    pdf("1e9a3imA4x-wUzWNm5L6INb2P_uCoyBPy", "امتحان رياضة سابق.pdf", 238, "2025-07-30"),
                ]),
            ], [
                pdf("1GkOhk3oBSI_RWRtkkR3jOo6vj_HLUjQr", "امتحان رياضة اضافي.pdf", 861, "2025-07-30"),
                pdf("1K8GyyulkzKQrTIeJ6JpIKElYou0lLPR-", "مبادئ الرياضة امتحان سابق.pdf", 115, "2025-07-30"),
                pdf("1idckGgNQYbYPBNao-KjT_CgT3rjBIB53", "رياضة إضافية 2024.pdf", 202, "2025-07-30"),
                pdf("1kPniQ4U-NkXB4Cn4NgjI1us6TZPiFZ9A", "امتحانات رياضة.pdf", 279, "2025-07-30"),
                pdf("1JOYmgV_-ONqjFl9np9elxzpN3jhH2bkI", "امتحان مبادئ الرياضة 2025.pdf", 324, "2025-06-24"),
                pdf("12_xzJu-8e-L3z26vbFWT1ZqQuPyd4rI7", "امتحان سابق مبادئ الرياضة (M.Medhat).pdf", 1024, "2025-07-30"),
                pdf("1RMy2RFrnLuY9RPJl1TFHG_sBaygz4iNQ", "امتحان رياضه سابق.pdf", 238, "2025-07-30"),
                pdf("1UEc9hI9QPWBdwdysssxwEcMc2vXORUcc", "امتحان رياضة سابق (1).pdf", 779, "2025-07-30"),
                pdf("1Gjahy6ZbzJ51bDb5nbtIZZ4yFrBrw4us", "آخر امتحان رياضة 2024 - Romisaa.pdf", 570, "2025-07-30"),
            ]),

            folder("1oxBZP66pXgOLGIMMOk3jGVUZMD2Stx1M", "انجليزي 2", [
                folder("15XfTkXzc7_SjYio39QvUCi26QTreQPxL", "نماذج متوقعة ومهمة", [], [
                    pdf("1yqKNjJBDZCgKkDdKIJpJvHHEhS9nP7Oc", "English 2 - Insurance - Dr. Mahmoud Samy.pdf", 453, "2025-02-02"),
                    pdf("1xbRdBwN58ghqIG37v1KUoePlzhczab8b", "DOC-20230128-WA0006.pdf", 880, "2025-02-02"),
                    pdf("1NEOE772HAtUhfNRnfrUJmbZ3-aqc-uf-", "حلول امتحانات انجليزي 2.pdf", 3277, "2025-02-02"),
                    pdf("1USrNiTu8jBU6SBATNt3_-_Jj5Bv1d478", "انجليزي 2.pdf", 945, "2025-02-02"),
                    pdf("1fM8-JsKqHRGoUIm8P8CFhVkNtl8tEr6g", "امتحان سابق انجليزي 2.pdf", 512, "2025-02-02"),
                    pdf("1fJWuZcGMQaE__WzorA1km0S3DQhunrR6", "النموذج المتوقع إنجليزي 2.pdf", 641, "2025-02-02"),
                    pdf("1CZC2QPz-0w-7v0gVc3OXgOlnTaM703Pm", "المتوقع انجليزي 2.pdf", 3482, "2025-02-02"),
                ]),
            ], [
                pdf("1sqYmDelvjHEfD3hrTkaUx6VPOMIszvup", "حلول امتحانات انجليزي 2.pdf", 3277, "2025-07-30"),
                pdf("10p3rvR492CkQvhzU2ix3LaNUqRaAu4ms", "انجليزي 2 2024.pdf", 362, "2025-07-30"),
                pdf("1Z2CdukvPk7BfMmvUZkbrSrip_WQHiK50", "امتحان سابق انجليزي 2.pdf", 512, "2025-07-30"),
                pdf("16l-uC632yb6gnc2nE__RZjin8Yrqd6p1", "امتحان سابق انجلش 2.pdf", 343, "2025-07-30"),
                pdf("1QMbecR0jFWOJuWiLJyL1u-S9fxuNBdP0", "امتحان انجليزي 2 - 2024.pdf", 584, "2025-07-30"),
                pdf("15hzP3ftSGolYeeqvaZxTbP_uVZXLLnS0", "آخر امتحان إنجلش 2 - Romisaa.pdf", 972, "2025-07-30"),
            ]),

            folder("1dPRtfnG_aXhn5Vv_rKKF3RkQn5Wj3595", "انجليزي 1", [
                folder("16t24hPC9SifNRwBX-CqErJaqeIs2JKQI", "امتحانات سابقة أخرى", [], [
                    pdf("19e-M9ZjyPJ1TY8KiHbwBDrTcOCIq83pA", "امتحانات سنين سابقه انجليزي 1.pdf", 785, "2025-01-30"),
                    pdf("1dqjqsoBGYmzku0tm6Ka3_S3mesnmSK9b", "امتحانات انجليزي 1.pdf", 3379, "2025-06-24"),
                ]),
                folder("1ztjpSC7B8G7TSZsckIgh_kakf_G00Vlp", "امتحان 30-1-2025", [], [
                    img("15X8QlOvATXIQvBONgf6XQIbnQngqRg8D", "IMG-20250130-WA0075.jpg", "jpg", 646, "2025-01-30"),
                    img("1iRnWCJFKAkdZdt_jMIJ2eKnpwXvab848", "IMG-20250130-WA0073.jpg", "jpg", 716, "2025-01-30"),
                ]),
                folder("1q3sDovurC3GlsdF6TOwUgfMhqzkBo2n5", "امتحان 21-7-2022", [], [
                    pdf("176KkfvG6_KjpJmOpAgIV3cIcdwbl-c_r", "انجليزي 1.pdf", 3789, "2025-01-30"),
                ]),
                folder("1jvDrgz0BhYLha6n374cxlksO2xWZJQk5", "امتحان 9-5-2021", [], [
                    pdf("1qnDvd0k7sEc-EAppeF4FjV7lTbBetAV-", "امتحانات انجليزي 1.pdf", 3379, "2025-01-30"),
                ]),
            ], [
                pdf("1W4Vozg269uoHnA_COtqJjZA1Vq5H6UY4", "حلول امتحانات انجليزي 1.pdf", 1434, "2025-07-30"),
                pdf("1ha0ZcmYGwbJpuFKYgxUqKs9fVjsgN-5G", "حل امتحان انجليزي 1.pdf", 2662, "2025-07-30"),
                pdf("14hg43mgGxzEC001uFNp62oxsMMktvEFC", "انجليزي 1 2024.pdf", 423, "2025-07-30"),
                pdf("1E6rzSK7WPzF5gGHTGyPyGoVdvrrXwgZW", "امتحانات سنين سابقه انجليزي 1.pdf", 785, "2025-07-30"),
                pdf("1s9kmOZsVfmLzS3KsL2gjuIiPuVvxCG_Q", "امتحانات انجليزي 1.pdf", 3379, "2025-07-30"),
                pdf("1y0A7oTsUMtoqQ6j7uDZK-rdbLCfrS7n9", "امتحان سابق انجليزي 1 (M.Medhat - 1).pdf", 399, "2025-07-30"),
                pdf("1B21sL6gBgZAnL_WEuxwNtr8JaKAfkuSW", "امتحان سابق انجليزي 1 (M.Medhat - 2).pdf", 2662, "2025-07-30"),
                pdf("11WQrqG8utvXZvKyEknVy-iZA9MPUQ3wR", "امتحان انجليزي 1 بالنص كريم ابو زيد.pdf", 1946, "2025-07-30"),
                pdf("1Bap9WzdkZLz1wonX-1-pYL3qogZlpIKe", "امتحان انجليزي 1 - 2025.pdf", 536, "2025-06-24"),
            ]),

            folder("1yWZOVmMdTROf3V0Tl7DbK6OYNpR89-yG", "الملف المهني", [
                folder("1sPuRjSKE5ZC7BOsXDf7Kz9PR-l2HKuhy", "امتحان 2020", [], [
                    pdf("1_7GlOJI5f-BlxNu09eHjVPQxRPrkAaOp", "امتحان سابق ملف مهني.pdf", 167, "2025-07-30"),
                ]),
            ], [
                pdf("1Ax4_OpE5YTLnZaygXQ8Dmjdp6OP3s7ix", "ملف مهني نموذج متوقع.pdf", 1638, "2025-01-30"),
                pdf("1vHcrxg3sT2J7C89kH-Z9Lvrcym45fWEM", "ملف مهني 2025.pdf", 302, "2025-07-30"),
                pdf("1k5U_SoyzAeeySDefFQp1cCqzKc4uN9Fc", "ملف مهني 2024.pdf", 189, "2025-07-30"),
                pdf("1Cwj6j5mxkUO8cJFw-hR7EvimAaQ3BtAD", "ملف مهني 2024 (نسخة أخرى).pdf", 1741, "2025-07-30"),
                pdf("1vo85AY8mhVvdXwxhKP_gtMmH9U38ucTK", "ملف مهني 2023.pdf", 225, "2025-07-30"),
                pdf("1NFxRlkTqmSXf0f0wDUsLj_pVdbJTvdGA", "امتحان ملف مهني سابق.pdf", 167, "2025-07-30"),
                pdf("1-k3vPGZXmO2OXHCe8DDF053FjPV65Ywe", "امتحان سابق ملف مهني.pdf", 167, "2025-07-30"),
                pdf("1aOk9QcHEw9R5kF4DRdZ-ua5Dip3O9dO4", "آخر امتحان ملف مهني - Romisaa.pdf", 530, "2025-07-30"),
            ]),

            folder("1vvjGXQc2m3HBnH5itt9jrrsvjc1VBRX0", "إدارة الذات", [
                folder("1Jq5R-JtGcH8Zam1yrWlZ2a5j7LA_j2WH", "امتحان 1-2-2023", [], [
                    img("1b6yNdO0WfWm8jTi-eFdp2Mc4cqGSin2v", "صفحة الامتحان 1.jpg", "jpg", 434, "2025-01-30"),
                    img("1PKVUNoxocdWK6L3LogzD-XsF2FyYUDPJ", "صفحة الامتحان 2.jpg", "jpg", 358, "2025-01-30"),
                ]),
            ], [
                pdf("1nc3D3uFc2wejkoNSpuITF8AdUakNijL-", "امتحان سابق إدارة ذات (M.Medhat).pdf", 1536, "2025-07-30"),
                pdf("1aeJ27lXMaAOzBpC9OHsGykTFAFGOu1OQ", "امتحان اداره ذات سابق.pdf", 232, "2025-07-30"),
                pdf("15ujJDcEVNXlyUB_f3si4WJ7GAQe14GHy", "ادارة ذات 2024.pdf", 338, "2025-07-30"),
            ]),
        ]),
    ]
}

out_path = Path(r"C:\Users\Acer\.gemini\antigravity\scratch\year1-commerce-cu\data\tree.json")
out_path.parent.mkdir(parents=True, exist_ok=True)
out_path.write_text(json.dumps(tree, ensure_ascii=False, indent=2), encoding="utf-8")

def count(node):
    f = len(node.get("files", []))
    d = len(node.get("folders", []))
    for sf in node.get("folders", []):
        cf, cd = count(sf)
        f += cf
        d += cd
    return f, d

total_files, total_folders = count(tree)
print(f"WROTE tree.json — total files: {total_files}, total folders: {total_folders}")

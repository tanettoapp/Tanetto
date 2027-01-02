"""Adds the quiz /who to the "website statistics" paragraph of privacy.html (14 languages) and puts the script's new hash in its CSP.
Safe to run again. Run it after any sync that brings privacy.html from the app, once the paragraph on the website statistics is there:
python3 _site_src/privacy_quiz.py
"""
import base64
import hashlib
import os
import re

F = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "privacy.html")
Q = "“Which Tanetto are you?”"
# language: (end of the sentence on Postwhere, what is added to it, old sentence on the results, new one)
T = {
    "en": ("and openings from a shared link.", f"and openings from a shared link; in the quiz {Q} also quizzes started, which of the seven results comes out (only a total for each result, never your answers), results for two, copies, shares, pictures opened and saved, and openings from a friend's link.",
           "Your game results stay in your browser.", "Your Postwhere results and your quiz result are saved in your browser; if you share the quiz, the link shows your result. Your quiz answers are not saved or sent."),
    "it": ("e le aperture da un link condiviso.", f"e le aperture da un link condiviso; nel test «Which Tanetto are you?» anche i test iniziati, quale dei sette risultati esce (solo il totale per ogni risultato, mai le tue risposte), i risultati in coppia, le copie, le condivisioni, le immagini aperte e salvate e le aperture dal link di un amico.",
           "I risultati delle tue partite restano nel tuo browser.", "I tuoi risultati di Postwhere e del test sono salvati nel tuo browser; se condividi il test, il link mostra il tuo risultato. Le risposte al test non vengono né salvate né inviate."),
    "de": ("und das Öffnen über einen geteilten Link.", f"und das Öffnen über einen geteilten Link; im Quiz „Which Tanetto are you?“ außerdem begonnene Quizrunden, welches der sieben Ergebnisse herauskommt (nur die Gesamtzahl je Ergebnis, nie deine Antworten), Ergebnisse zu zweit, Kopieren, Teilen, geöffnete und gespeicherte Bilder sowie das Öffnen über den Link von Freunden.",
           "Deine Spielergebnisse bleiben in deinem Browser.", "Deine Ergebnisse bei Postwhere und im Quiz werden in deinem Browser gespeichert; wenn du das Quiz teilst, zeigt der Link dein Ergebnis. Deine Quizantworten werden weder gespeichert noch gesendet."),
    "es": ("y las aperturas desde un enlace compartido.", f"y las aperturas desde un enlace compartido; en el test «Which Tanetto are you?», también los tests empezados, cuál de los siete resultados sale (solo el total de cada resultado, nunca tus respuestas), los resultados en pareja, las copias, los envíos, las imágenes abiertas y guardadas y las aperturas desde el enlace de un amigo.",
           "Los resultados de tus partidas se quedan en tu navegador.", "Tus resultados de Postwhere y del test se guardan en tu navegador; si compartes el test, el enlace muestra tu resultado. Tus respuestas al test no se guardan ni se envían."),
    "fr": ("et les ouvertures depuis un lien partagé.", f"et les ouvertures depuis un lien partagé ; dans le quiz « Which Tanetto are you? », aussi les quiz commencés, lequel des sept résultats sort (seulement le total par résultat, jamais tes réponses), les résultats à deux, les copies, les partages, les images ouvertes et enregistrées et les ouvertures depuis le lien d'un ami.",
           "Les résultats de tes parties restent dans ton navigateur.", "Tes résultats à Postwhere et au quiz sont enregistrés dans ton navigateur ; si tu partages le quiz, le lien montre ton résultat. Tes réponses au quiz ne sont ni enregistrées ni envoyées."),
    "pt": ("e as aberturas por um link compartilhado.", f"e as aberturas por um link compartilhado; no teste {Q}, também os testes iniciados, qual dos sete resultados aparece (só o total de cada resultado, nunca as suas respostas), os resultados em dupla, as cópias, os compartilhamentos, as imagens abertas e salvas e as aberturas pelo link de um amigo.",
           "Os resultados das suas partidas ficam no seu navegador.", "Os seus resultados no Postwhere e no teste são salvos no seu navegador; se você compartilhar o teste, o link mostra o seu resultado. As suas respostas ao teste não são salvas nem enviadas."),
    "ja": ("共有リンクから開いた回数も数えます。", f"共有リンクから開いた回数も数えます。診断「Which Tanetto are you?」では、始めた回数、7つの結果のうちどれが出たか（結果ごとの合計だけで、回答は数えません）、ふたりの結果の表示、コピー、共有、画像の表示と保存、友だちのリンクから開いた回数も数えます。",
           "ゲームの記録はあなたのブラウザーに残ります。", "Postwhereの記録と診断の結果はあなたのブラウザーに保存されます。診断を共有すると、リンクからあなたの結果がわかります。診断の回答は保存も送信もされません。"),
    "ko": ("공유 링크로 연 횟수도 세요.", f"공유 링크로 연 횟수도 세요. 테스트 {Q}에서는 시작한 횟수, 일곱 가지 결과 중 무엇이 나왔는지(결과별 합계만 세고 답변은 절대 세지 않아요), 둘이 함께 보는 결과, 복사, 공유, 이미지 열기와 저장, 친구의 링크로 연 횟수도 세요.",
           "게임 기록은 당신의 브라우저에 남아요.", "Postwhere 기록과 테스트 결과는 당신의 브라우저에 저장돼요. 테스트를 공유하면 링크에 당신의 결과가 표시돼요. 테스트 답변은 저장되지도 전송되지도 않아요."),
    "zh": ("以及通过分享链接打开的次数。", f"以及通过分享链接打开的次数；在测试{Q}中，还会统计开始测试的次数、出现了七种结果中的哪一种（只统计每种结果的总数，绝不统计你的答案）、双人结果、复制、分享、打开和保存图片的次数，以及通过朋友的链接打开的次数。",
           "你的游戏记录保留在你的浏览器中。", "你的 Postwhere 记录和测试结果保存在你的浏览器中；如果你分享测试，链接会显示你的结果。你的测试答案不会被保存，也不会被发送。"),
    "zht": ("以及透過分享連結開啟的次數。", f"以及透過分享連結開啟的次數；在測驗「Which Tanetto are you?」中，也會統計開始測驗的次數、出現了七種結果中的哪一種（只統計每種結果的總數，絕不統計你的答案）、雙人結果、複製、分享、開啟和儲存圖片的次數，以及透過朋友的連結開啟的次數。",
            "你的遊戲紀錄保留在你的瀏覽器中。", "你的 Postwhere 紀錄和測驗結果儲存在你的瀏覽器中；如果你分享測驗，連結會顯示你的結果。你的測驗答案不會被儲存，也不會被傳送。"),
    "ru": ("и открытия по присланной ссылке.", f"и открытия по присланной ссылке; в тесте «Which Tanetto are you?» — ещё начатые тесты, какой из семи результатов получился (только общее число для каждого результата, но не твои ответы), результаты для двоих, копирование, отправку, открытые и сохранённые картинки и открытия по ссылке друга.",
           "Результаты твоих партий остаются в твоём браузере.", "Твои результаты в Postwhere и в тесте сохраняются в твоём браузере; если ты поделишься тестом, по ссылке будет виден твой результат. Ответы на вопросы теста не сохраняются и не отправляются."),
    "pl": ("oraz otwarcia z udostępnionego linku.", f"oraz otwarcia z udostępnionego linku; w quizie „Which Tanetto are you?” także rozpoczęte quizy, który z siedmiu wyników wypadł (tylko łączna liczba dla każdego wyniku, nigdy twoje odpowiedzi), wyniki dla dwojga, kopiowanie, udostępnianie, otwarte i zapisane obrazki oraz otwarcia z linku od znajomych.",
           "Wyniki twoich gier zostają w twojej przeglądarce.", "Twoje wyniki z Postwhere i z quizu są zapisywane w twojej przeglądarce; jeśli udostępnisz quiz, link pokaże twój wynik. Odpowiedzi z quizu nie są zapisywane ani wysyłane."),
    "nl": ("en het openen via een gedeelde link.", f"en het openen via een gedeelde link; in de quiz {Q} ook gestarte quizzen, welke van de zeven uitslagen eruit komt (alleen het totaal per uitslag, nooit je antwoorden), uitslagen voor twee, kopiëren, delen, geopende en opgeslagen afbeeldingen en het openen via de link van een vriend.",
           "Je spelresultaten blijven in je browser.", "Je resultaten van Postwhere en van de quiz worden in je browser opgeslagen; als je de quiz deelt, laat de link je uitslag zien. Je antwoorden op de quiz worden niet opgeslagen of verstuurd."),
    "tr": ("ve paylaşılan bir bağlantıdan açılışları da sayarız.", f"ve paylaşılan bir bağlantıdan açılışları da sayarız. {Q} testinde de başlatılan testleri, yedi sonuçtan hangisinin çıktığını (yalnızca her sonucun toplamını, yanıtlarını asla), iki kişilik sonuçları, kopyalamaları, paylaşımları, açılan ve kaydedilen resimleri ve bir arkadaşının bağlantısından açılışları sayarız.",
           "Oyun sonuçların tarayıcında kalır.", "Postwhere ve test sonuçların tarayıcına kaydedilir; testi paylaşırsan bağlantı sonucunu gösterir. Teste verdiğin yanıtlar kaydedilmez ve gönderilmez."),
}


def main():
    s = open(F, encoding="utf-8").read()
    for c, (a, b, x, y) in T.items():
        n = 2 if c == "en" else 1  # English is also in the page itself, for those without JavaScript
        if s.count(b) == n and s.count(y) == n:
            continue
        assert s.count(a) == n and s.count(x) == n, (c, s.count(a), s.count(x))
        s = s.replace(a, b).replace(x, y)
    js = re.search(r"<script>(.*?)</script>", s, re.S).group(1)
    h = base64.b64encode(hashlib.sha256(js.encode()).digest()).decode()
    s, k = re.subn(r"'sha256-[^']+'", f"'sha256-{h}'", s, count=1)
    assert k == 1
    open(F, "w", encoding="utf-8").write(s)


main()

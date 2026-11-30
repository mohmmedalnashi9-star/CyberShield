
import os
import time
import requests
from flask import Flask, render_template, request
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

API_KEY = os.getenv("VIRUSTOTAL_API_KEY")


@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    error = None

    if request.method == "POST":
        url = request.form.get("url", "").strip()

        if not url.startswith(("http://", "https://")):
            error = "يرجى إدخال رابط يبدأ بـ http:// أو https://"

        elif not API_KEY:
            error = "مفتاح VirusTotal غير موجود."

        else:
            headers = {"x-apikey": API_KEY}

            try:
                response = requests.post(
                    "https://www.virustotal.com/api/v3/urls",
                    data={"url": url},
                    headers=headers,
                    timeout=15
                )

                if response.status_code == 200:
                    analysis_id = response.json()["data"]["id"]

                    # Check analysis status
                    for attempt in range(2):

                        report = requests.get(
                            f"https://www.virustotal.com/api/v3/analyses/{analysis_id}",
                            headers=headers,
                            timeout=10
                        )

                        if report.status_code != 200:
                            error = "تعذر جلب تقرير الفحص من VirusTotal."
                            break

                        report_data = report.json()["data"]
                        attributes = report_data["attributes"]

                        if attributes.get("status") == "completed":
                            stats = attributes.get("stats", {})

                            result = {
                                "malicious": stats.get("malicious", 0),
                                "suspicious": stats.get("suspicious", 0),
                                "harmless": stats.get("harmless", 0),
                                "undetected": stats.get("undetected", 0)
                            }
                            break

                        if attempt == 0:
                            time.sleep(10)

                    if result is None and error is None:
                        error = "الفحص لا يزال قيد التنفيذ. حاول مرة أخرى بعد قليل."

                elif response.status_code == 401:
                    error = "مفتاح VirusTotal غير صحيح."

                elif response.status_code == 429:
                    error = "تم تجاوز حد الطلبات المسموح. حاول لاحقاً."

                else:
                    error = f"تعذر إرسال الرابط. رمز الخطأ: {response.status_code}"

            except requests.Timeout:
                error = "انتهت مهلة الاتصال. حاول مرة أخرى."

            except requests.RequestException:
                error = "حدث خطأ في الاتصال بخدمة الفحص."

            except (KeyError, ValueError):
                error = "تعذر قراءة استجابة VirusTotal."

    return render_template(
        "index.html",
        result=result,
        error=error
    )


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=False
    )

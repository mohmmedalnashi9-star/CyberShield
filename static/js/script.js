const urlInput = document.getElementById("urlInput");
const scanButton = document.getElementById("scanButton");
const resultBox = document.getElementById("result");

// عند الضغط على زر الفحص
scanButton.addEventListener("click", function () {

    const url = urlInput.value.trim();

    // التحقق من أن المستخدم أدخل رابطاً
    if (url === "") {
        showMessage("يرجى إدخال رابط قبل الفحص", "error");
        return;
    }

    // التحقق من صيغة الرابط
    let parsedUrl;

    try {
        parsedUrl = new URL(url);
    } catch (error) {
        showMessage("الرابط الذي أدخلته غير صحيح", "error");
        return;
    }

    // السماح بروابط HTTP و HTTPS فقط
    if (!["http:", "https:"].includes(parsedUrl.protocol)) {
        showMessage("نوع الرابط غير مدعوم", "error");
        return;
    }

    // عرض رسالة انتظار مؤقتة
    scanButton.disabled = true;
    scanButton.textContent = "جاري الفحص...";

    resultBox.innerHTML = `
        <div class="scan-message">
            <p>🔍 تم استلام الرابط بنجاح</p>
            <p>جاري تجهيز نظام التحليل الأمني...</p>
        </div>
    `;

    // هذه مرحلة تجريبية للواجهة فقط
    setTimeout(function () {

        resultBox.innerHTML = `
            <div class="scan-message">
                <p>✅ تم التحقق من صيغة الرابط</p>
                <p>الرابط جاهز للإرسال إلى محرك الفحص الأمني.</p>
                <p>لم يتم إجراء فحص أمني فعلي حتى الآن.</p>
            </div>
        `;

        scanButton.disabled = false;
        scanButton.textContent = "افحص الآن";

    }, 1200);

});

// دالة عرض الرسائل
function showMessage(message, type) {

    resultBox.innerHTML = `
        <p class="${type}">
            ${message}
        </p>
    `;
}

// مسح النتيجة عند تغيير الرابط
urlInput.addEventListener("input", function () {
    resultBox.innerHTML = "";
});
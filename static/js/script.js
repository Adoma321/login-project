// small client-side validation and UX only
document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('loginForm');
    const err = document.getElementById('error');
    form.addEventListener('submit', (e) => {
        // basic checks
        const u = form.username.value.trim();
        const p = form.password.value.trim();
        if (!u || !p) {
            e.preventDefault();
            err.textContent = 'ادخل اسم المستخدم وكلمة السر.';
            return;
        }
        // show a quick message while the request goes
        err.textContent = 'جاري التحقق...';
    });
});
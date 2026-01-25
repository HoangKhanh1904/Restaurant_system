document.addEventListener("DOMContentLoaded", function() {

    // --- XỬ LÝ ĐĂNG NHẬP ---
    const loginForm = document.getElementById("loginForm");
    if (loginForm) {
        loginForm.addEventListener("submit", async function(e) {
            e.preventDefault();
            
            const username = document.getElementById("username").value;
            const password = document.getElementById("password").value;
            const btn = loginForm.querySelector("button");
            
            // Hiệu ứng loading
            const originalText = btn.innerText;
            btn.innerText = "Đang xử lý...";
            btn.disabled = true;

            try {
                const response = await fetch('api/auth/login.php', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ username, password })
                });
                const data = await response.json();

                if (response.ok) {
                    // Lưu thông tin vào LocalStorage
                    localStorage.setItem('user_token', 'true'); // Fake token
                    localStorage.setItem('user_role', data.role);
                    localStorage.setItem('user_name', data.full_name);
                    
                    alert("Đăng nhập thành công!");
                    
                    // Chuyển hướng theo role
                    if(data.role === 'Manager' || data.role === 'Admin') {
                        window.location.href = 'dashboard.html';
                    } else {
                        window.location.href = 'index.html';
                    }
                } else {
                    alert(data.message || "Đăng nhập thất bại");
                }
            } catch (error) {
                console.error(error);
                alert("Lỗi kết nối Server");
            } finally {
                btn.innerText = originalText;
                btn.disabled = false;
            }
        });
    }

    // --- XỬ LÝ ĐĂNG KÝ ---
    const registerForm = document.getElementById("registerForm");
    if (registerForm) {
        registerForm.addEventListener("submit", async function(e) {
            e.preventDefault();

            const fullname = document.getElementById("reg-fullname").value;
            const username = document.getElementById("reg-username").value;
            const phone = document.getElementById("reg-phone").value;
            const password = document.getElementById("reg-password").value;
            const confirm = document.getElementById("reg-confirm").value;
            const btn = registerForm.querySelector("button");

            if(password !== confirm) {
                alert("Mật khẩu nhập lại không khớp!");
                return;
            }

            btn.innerText = "Đang đăng ký...";
            btn.disabled = true;

            try {
                const response = await fetch('api/auth/register.php', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ 
                        full_name: fullname, 
                        username: username,
                        password: password,
                        phone_number: phone
                    })
                });
                const data = await response.json();

                if (response.ok || response.status === 201) {
                    alert("Đăng ký thành công! Hãy đăng nhập.");
                    window.location.href = 'login.html';
                } else {
                    alert(data.message || "Đăng ký thất bại");
                }
            } catch (error) {
                console.error(error);
                alert("Lỗi kết nối Server");
            } finally {
                btn.innerText = "Đăng Ký";
                btn.disabled = false;
            }
        });
    }
});
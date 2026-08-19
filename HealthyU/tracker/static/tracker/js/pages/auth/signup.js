document.addEventListener("DOMContentLoaded", () => {
  // -------- Elements --------
  const toggleBtn = document.getElementById("togglePasswordBtn");
  const passwordInput = document.getElementById("passwordInput");
  const eyeIcon = document.getElementById("eyeIcon");
  const firstNameInput = document.getElementById("firstNameInput");
  const lastNameInput = document.getElementById("lastNameInput");
  const dobInput = document.getElementById("dobInput");

  // -------- Input Restrictions --------
  // Prevent numbers and special characters in name fields
  const preventNonLetters = (e) => {
    const char = e.key;
    // Allow control keys (backspace, delete, arrow keys, etc.)
    if (e.ctrlKey || e.metaKey || ['Backspace', 'Delete', 'ArrowLeft', 'ArrowRight', 'Tab'].includes(char)) {
      return;
    }
    // Block numbers and special characters (allow only letters and space)
    if (!/^[a-zA-Z\s]$/.test(char)) {
      e.preventDefault();
    }
  };

  if (firstNameInput) {
    firstNameInput.addEventListener("keydown", preventNonLetters);
    // Also prevent paste of invalid content
    firstNameInput.addEventListener("paste", (e) => {
      e.preventDefault();
      const pastedText = (e.clipboardData || window.clipboardData).getData('text');
      const cleanedText = pastedText.replace(/[^a-zA-Z\s]/g, '');
      document.execCommand('insertText', false, cleanedText);
    });
  }

  if (lastNameInput) {
    lastNameInput.addEventListener("keydown", preventNonLetters);
    lastNameInput.addEventListener("paste", (e) => {
      e.preventDefault();
      const pastedText = (e.clipboardData || window.clipboardData).getData('text');
      const cleanedText = pastedText.replace(/[^a-zA-Z\s]/g, '');
      document.execCommand('insertText', false, cleanedText);
    });
  }

  // Set date input constraints
  if (dobInput) {
    const today = new Date();
    const maxDate = today.toISOString().split('T')[0];
    
    const minDateObj = new Date();
    minDateObj.setFullYear(minDateObj.getFullYear() - 120);
    const minDate = minDateObj.toISOString().split('T')[0];
    
    dobInput.setAttribute('max', maxDate);
    dobInput.setAttribute('min', minDate);
  }

  // -------- Password toggle (SVG path swap) --------
  if (toggleBtn && passwordInput) {
    toggleBtn.addEventListener("click", () => {
      const isPassword = passwordInput.type === "password";
      passwordInput.type = isPassword ? "text" : "password";

      if (eyeIcon) {
        if (isPassword) {
          eyeIcon.innerHTML =
            '<path d="M17.94 17.94A10.07 10.07 0 0 1 12 20c-7 0-11-8-11-8a18.45 18.45 0 0 1 5.06-5.94M9.9 4.24A9.12 9.12 0 0 1 12 4c7 0 11 8 11 8a18.5 18.5 0 0 1-2.16 3.19m-6.72-1.07a3 3 0 1 1-4.24-4.24"></path><line x1="1" y1="1" x2="23" y2="23"></line>';
        } else {
          eyeIcon.innerHTML =
            '<path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"></path><circle cx="12" cy="12" r="3"></circle>';
        }
      }
    });
  }

  // -------- Signup form validation --------
  const form = document.getElementById("signupForm");
  if (form) {
    form.addEventListener("submit", (e) => {
      const firstName = (firstNameInput?.value || "").trim();
      const lastName = (lastNameInput?.value || "").trim();
      const email = (document.getElementById("emailInput")?.value || "").trim();
      const dob = dobInput?.value || "";
      const password = passwordInput?.value || "";

      // Proper email regex - allows letters, numbers, dots, hyphens, underscores
      const emailRegex = /^[a-zA-Z0-9._-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$/;
      // Name regex - only letters and spaces
      const nameRegex = /^[A-Za-z\s]+$/;
      // Password regex - min 6 chars, uppercase, lowercase, number, special char (including underscore)
      const passwordRegex = /^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&#_])[A-Za-z\d@$!%*?&#_]{6,}$/;

      const toast = (msg) => { if (typeof showToast === "function") showToast(msg, "error"); };

      // First name validation
      if (!firstName) { 
        e.preventDefault(); 
        toast("First name is required"); 
        return; 
      }
      if (!nameRegex.test(firstName)) { 
        e.preventDefault(); 
        toast("First name should only contain letters and spaces"); 
        return; 
      }

      // Last name validation
      if (!lastName) { 
        e.preventDefault(); 
        toast("Last name is required"); 
        return; 
      }
      if (!nameRegex.test(lastName)) { 
        e.preventDefault(); 
        toast("Last name should only contain letters and spaces"); 
        return; 
      }

      // Email validation
      if (!email) { 
        e.preventDefault(); 
        toast("Email is required"); 
        return; 
      }
      if (!emailRegex.test(email)) { 
        e.preventDefault(); 
        toast("Please enter a valid email address"); 
        return; 
      }

      // Date of birth validation
      if (!dob) { 
        e.preventDefault(); 
        toast("Date of birth is required"); 
        return; 
      }

      const selectedDate = new Date(dob);
      const today = new Date();
      today.setHours(0, 0, 0, 0);

      if (selectedDate >= today) { 
        e.preventDefault(); 
        toast("Date of birth cannot be today or in the future"); 
        return; 
      }

      const minDate = new Date();
      minDate.setFullYear(minDate.getFullYear() - 120);
      if (selectedDate < minDate) { 
        e.preventDefault(); 
        toast("Age cannot exceed 120 years"); 
        return; 
      }

      // Password validation
      if (!password) { 
        e.preventDefault(); 
        toast("Password is required"); 
        return; 
      }
      if (password.length < 6) {
        e.preventDefault();
        toast("Password must be at least 6 characters long");
        return;
      }
      if (!passwordRegex.test(password)) {
        e.preventDefault();
        toast("Password must include uppercase, lowercase, number and special character (@$!%*?&#_)");
        return;
      }
    });
  }

  // -------- Django error toast (from json_script) --------
  const errScript = document.getElementById("signup-error");
  if (errScript) {
    let errorMsg = "";
    try {
      errorMsg = JSON.parse(errScript.textContent || '""');
    } catch {
      errorMsg = (errScript.textContent || "").trim();
    }
    if (typeof errorMsg === "string") errorMsg = errorMsg.trim();
    if (errorMsg && typeof showToast === "function") showToast(errorMsg, "error");
  }
});

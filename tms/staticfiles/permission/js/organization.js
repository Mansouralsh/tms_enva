// تعامل مع النقر على عناصر القائمة
document.querySelectorAll('.nav-item').forEach(item => {
    item.addEventListener('click', function(e) {
      e.stopPropagation();
      const submenu = this.nextElementSibling;
  
      document.querySelectorAll('.submenu').forEach(menu => {
        if (menu !== submenu) {
          menu.classList.remove('active');
          menu.previousElementSibling.classList.remove('active');
        }
      });
  
      this.classList.toggle('active');
      submenu.classList.toggle('active');
    });
  });
  
  // تعامل مع عناصر القائمة الفرعية
  document.querySelectorAll('.submenu li').forEach(item => {
    item.addEventListener('click', function(e) {
      e.stopPropagation();
      const filterId = this.dataset.filter;
  
      document.querySelectorAll('.content-section').forEach(section => {
        section.classList.remove('active');
      });
  
      document.getElementById(filterId).classList.add('active');
    });
  });
  
  // ✅ أحداث تغيير القسم - توضع خارج الـ forEach
  document.getElementById("departmentSelect")?.addEventListener("change", function() {
    document.getElementById("departmentForm").submit();
  });
  
  document.getElementById("subDepartmentSelect")?.addEventListener("change", function() {
    document.getElementById("departmentForm").submit();
  });
  
  function updateHiddenFieldAndSubmit() {
    const departmentSelect = document.getElementById("departmentSelect");
    const hiddenDepartmentInput = document.getElementById("hiddenDepartment");
  
    hiddenDepartmentInput.value = departmentSelect.value;
    document.getElementById("departmentForm").submit();
  }
  
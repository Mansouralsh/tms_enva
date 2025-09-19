




document.addEventListener('DOMContentLoaded', function() {
    // إضافة تأثيرات عند المرور على الأزرار
    const buttons = document.querySelectorAll('.btn-edit, .btn-delete, .btn-permissions');
    buttons.forEach(button => {
        button.addEventListener('mouseenter', function() {
            this.style.transform = 'scale(1.1)';
        });
        button.addEventListener('mouseleave', function() {
            this.style.transform = 'scale(1)';
        });
    });
    
    // البحث في الجدول
    const searchInput = document.querySelector('.search-input');
    if (searchInput) {
        searchInput.addEventListener('keyup', function() {
            const filter = this.value.toLowerCase();
            const rows = document.querySelectorAll('.role-row');
            
            rows.forEach(row => {
                const roleName = row.querySelector('.role-details strong').textContent.toLowerCase();
                if (roleName.includes(filter)) {
                    row.style.display = '';
                } else {
                    row.style.display = 'none';
                }
            });
        });
    }
    
    // فلترة الجدول
    const filterSelects = document.querySelectorAll('.filter-select');
    filterSelects.forEach(select => {
        select.addEventListener('change', function() {
            // هنا يمكنك إضافة منطق الفلترة حسب الحاجة
            console.log('تم تغيير الفلتر:', this.value);
        });
    });



});




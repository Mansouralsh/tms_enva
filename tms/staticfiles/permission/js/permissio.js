




// document.addEventListener('DOMContentLoaded', function() {
//     // إضافة تأثيرات عند المرور على الأزرار
//     const buttons = document.querySelectorAll('.btn-edit, .btn-delete, .btn-permissions');
//     buttons.forEach(button => {
//         button.addEventListener('mouseenter', function() {
//             this.style.transform = 'scale(1.1)';
//         });
//         button.addEventListener('mouseleave', function() {
//             this.style.transform = 'scale(1)';
//         });
//     });
    
//     // البحث في الجدول
//     const searchInput = document.querySelector('.search-input');
//     if (searchInput) {
//         searchInput.addEventListener('keyup', function() {
//             const filter = this.value.toLowerCase();
//             const rows = document.querySelectorAll('.role-row');
            
//             rows.forEach(row => {
//                 const roleName = row.querySelector('.role-details strong').textContent.toLowerCase();
//                 if (roleName.includes(filter)) {
//                     row.style.display = '';
//                 } else {
//                     row.style.display = 'none';
//                 }
//             });
//         });
//     }
    
//     // فلترة الجدول
//     const filterSelects = document.querySelectorAll('.filter-select');
//     filterSelects.forEach(select => {
//         select.addEventListener('change', function() {
//             // هنا يمكنك إضافة منطق الفلترة حسب الحاجة
//             console.log('تم تغيير الفلتر:', this.value);
//         });
//     });

    



// });

// function toggleTree(element) {
//     const section = element.parentElement;
//     const subOperations = section.querySelector('.sub-operations');
//     const icon = element.querySelector('.toggle-icon i');
    
//     if (subOperations.style.display === 'block') {
//         subOperations.style.display = 'none';
//         icon.classList.remove('fa-caret-down');
//         icon.classList.add('fa-caret-right');
//     } else {
//         subOperations.style.display = 'block';
//         icon.classList.remove('fa-caret-right');
//         icon.classList.add('fa-caret-down');
//     }
// }

// function toggleChildren(checkbox) {
//     const parentItem = checkbox.closest('.sub-operation-item');
//     const childCheckboxes = parentItem.querySelectorAll('.child-checkbox');
    
//     childCheckboxes.forEach(child => {
//         child.checked = checkbox.checked;
//     });
// }

// function checkParent(checkbox) {
//     const parentItem = checkbox.closest('.sub-operation-item');
//     const parentCheckbox = parentItem.querySelector('.parent-checkbox');
//     const childCheckboxes = parentItem.querySelectorAll('.child-checkbox');
    
//     const allChecked = Array.from(childCheckboxes).every(child => child.checked);
//     parentCheckbox.checked = allChecked;
// }

// // عند تحميل الصفحة، نفتح الأقسام التي تحتوي على صلاحيات مفعلة
// document.addEventListener('DOMContentLoaded', function() {
//     const operationSections = document.querySelectorAll('.operation-section');
    
//     operationSections.forEach(section => {
//         const hasChecked = section.querySelector('input[type="checkbox"]:checked');
//         if (hasChecked) {
//             const subOperations = section.querySelector('.sub-operations');
//             const icon = section.querySelector('.toggle-icon i');
            
//             if (subOperations) {
//                 subOperations.style.display = 'block';
//                 icon.classList.remove('fa-caret-right');
//                 icon.classList.add('fa-caret-down');
//             }
//         }
//     });
    
//     // تغيير الدور
//     document.getElementById('role').addEventListener('change', function() {
//         window.location.href = '?role_id=' + this.value;
//     });
// });

document.addEventListener('DOMContentLoaded', function () {
    // تأثير التحويم
    const buttons = document.querySelectorAll('.btn-edit, .btn-delete, .btn-permissions');
    buttons.forEach(button => {
        button.addEventListener('mouseenter', function () {
            this.style.transform = 'scale(1.1)';
        });
        button.addEventListener('mouseleave', function () {
            this.style.transform = 'scale(1)';
        });
    });

    // البحث
    const searchInput = document.querySelector('.search-input');
    if (searchInput) {
        searchInput.addEventListener('keyup', function () {
            const filter = this.value.toLowerCase();
            const rows = document.querySelectorAll('.role-row');

            rows.forEach(row => {
                const roleName = row.querySelector('.role-details strong').textContent.toLowerCase();
                row.style.display = roleName.includes(filter) ? '' : 'none';
            });
        });
    }

    // الفلترة
    const filterSelects = document.querySelectorAll('.filter-select');
    filterSelects.forEach(select => {
        select.addEventListener('change', function () {
            console.log('تم تغيير الفلتر:', this.value);
        });
    });

    // فتح الأقسام التي تحتوي على صلاحيات مفعلة
    const operationSections = document.querySelectorAll('.operation-section');
    operationSections.forEach(section => {
        const hasChecked = section.querySelector('input[type="checkbox"]:checked');
        if (hasChecked) {
            const subOperations = section.querySelector('.sub-operations');
            const icon = section.querySelector('.toggle-icon i');

            if (subOperations && icon) {
                subOperations.style.display = 'block';
                icon.classList.remove('fa-caret-right');
                icon.classList.add('fa-caret-down');
            }
        }
    });

    // تغيير الدور
    const roleSelect = document.getElementById('role');
    if (roleSelect) {
        roleSelect.addEventListener('change', function () {
            window.location.href = '?role_id=' + this.value;
        });
    }
});



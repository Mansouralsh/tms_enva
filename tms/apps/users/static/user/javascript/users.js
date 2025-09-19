// document.addEventListener("DOMContentLoaded", function() {
//     // عند تغيير أي من عناصر select، يتم إرسال النموذج
//     var selects = document.querySelectorAll(".filter-select");
//     selects.forEach(function(select) {
//         select.addEventListener("change", function() {
//             document.getElementById("filterForm").submit();
//         });
//     });
    
//     // زر إعادة التعيين يقوم بتفريغ جميع الحقول ثم إرسال النموذج
//     document.getElementById("reset-filters").addEventListener("click", function(){
//         document.getElementById("filterForm").reset();
//         document.getElementById("filterForm").submit();
//     });
// });

$(document).ready(function() {
    // تعبئة بيانات المستخدم في النموذج عند الضغط على زر التعديل
    $('.btn-edit-user').on('click', function() {
        var employeeId = $(this).data('employee-id');
        var employeeName = $(this).data('employee-name');
        var employeeEmail = $(this).data('employee-email');
        var departmentId = $(this).data('department-id');
        var roleId = $(this).data('role-id');
        var dateJoined = $(this).data('date-joined');
        var isActive = $(this).data('is-active');
        var forcePasswordReset = $(this).data('force-password-reset');

        // تعبئة الحقول في النموذج
        $('#employee_id').val(employeeId);
        $('#employee_name').val(employeeName);
        $('#employee_email').val(employeeEmail);
        $('#department').val(departmentId).trigger('change');
        $('#role').val(roleId);
        $('#date_joined').val(dateJoined);

        // تحديد حالة التفعيل
        $('#is_active').prop('checked', isActive === 'true');
        $('#force_password_reset').prop('checked', forcePasswordReset === 'true');
    });
});

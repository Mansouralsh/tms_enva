// document.addEventListener("DOMContentLoaded", function() {
//     fetch(USER_PERMISSIONS_URL)  // استخدام المتغير المعرّف في base.html
//     .then(response => response.json())
//     .then(data => {
//         const permissions = data.permissions;

//         if (!permissions.includes("اضافه مستخدم")) {
//             let addUserBtn = document.getElementById("add-user-btn");
//             if (addUserBtn) addUserBtn.style.display = "none";
//         }

//         // إخفاء زر التعديل
//         document.querySelectorAll(".action-edit").forEach(btn => {
//             if (!permissions.includes("تعديل مستخدم")) {
//                 btn.style.display = "none";
//             }
//         });

//         // إخفاء زر الحذف
//         document.querySelectorAll(".action-delete").forEach(btn => {
//             if (!permissions.includes("حذف")) {
//                 btn.style.display = "none";
//             }
//         });

//         // إخفاء زر إضافة صلاحية
//         let perPer = document.getElementById("per_per");
//         if (perPer && !permissions.includes("حفظ الصلاحية")) {
//             perPer.style.display = "none";
//         }

//         document.querySelectorAll(".action-transaction").forEach(btn => {
//             if (!permissions.includes("انشاء معامله جديده")) {
//                 btn.style.display = "none";
//             }
//         });

//         // مثال: تحقق إذا المستخدم عنده صلاحية مرتبطة بـ "الهيكل" (كلمة مفتاحية)
//         function hasPermissionFor(keyword) {
//             return permissions.some(p => p.includes(keyword));
//         }

//         // إخفاء رابط إدارة الهيكل التنظيمي إذا ما عنده صلاحيات مرتبطة بالهيكل
//         if (!hasPermissionFor("هيكل")) {
//             document.querySelectorAll(".action-os").forEach(link => link.remove());
//         }

//         // نفس الشيء لباقي العناصر، مثلاً "المعاملات"
//         if (!hasPermissionFor("معاملات")) {
//             document.querySelectorAll(".action-transaction").forEach(link => link.remove());
//         }

//     })
//     .catch(error => console.error("⚠️ Error fetching permissions:", error));
// });


document.addEventListener("DOMContentLoaded", function () {
    fetch(USER_PERMISSIONS_URL)
        .then(response => response.json())
        .then(data => {
            const permissions = data.permissions;

            const menuItems = [
                { selector: ".action-transaction", keyword: "معامله" },
                { selector: ".action-workflow", keyword: "سير" },
                { selector: ".action-os", keyword: "هيكل" },
                { selector: ".action-users", keyword: "مستخدم" },
                { selector: ".action-permissions", keyword: "صلاحية" },
            ];

            let visibleItems = 0;

            menuItems.forEach(item => {
                const hasPermission = permissions.some(p => p.includes(item.keyword));
                if (!hasPermission) {
                    document.querySelectorAll(item.selector).forEach(link => link.remove());
                } else {
                    visibleItems++;
                }
            });

            // إذا ما عنده أي صلاحية لأي عنصر من الأبناء -> اخفِ إدارة النظام بالكامل
            if (visibleItems === 0) {
                const managementMenu = document.getElementById("managementMenu");
                if (managementMenu) {
                    managementMenu.style.display = 'none';
                }
            }




            if (!permissions.includes("اضافه مستخدم")) {
            let addUserBtn = document.getElementById("add-user-btn");
            if (addUserBtn) addUserBtn.style.display = "none";
        }

        // إخفاء زر التعديل
        document.querySelectorAll(".action-edit").forEach(btn => {
            if (!permissions.includes("تعديل مستخدم")) {
                btn.style.display = "none";
            }
        });

        // إخفاء زر الحذف
        document.querySelectorAll(".action-delete").forEach(btn => {
            if (!permissions.includes("حذف مستخدم")) {
                btn.style.display = "none";
            }
        });

        // إخفاء زر إضافة صلاحية
        let perPer = document.getElementById("per_per");
        if (perPer && !permissions.includes("حفظ الصلاحية")) {
            perPer.style.display = "none";
        }

        document.querySelectorAll(".action-transaction").forEach(btn => {
            if (!permissions.includes("انشاء معامله جديده")) {
                btn.style.display = "none";
            }
        });
        })
        .catch(error => console.error("⚠️ Error fetching permissions:", error));
});

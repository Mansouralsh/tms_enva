

    $(document).ready(function() {
        // عند النقر على عنصر في الشجرة
        $(".tree-node").on("click", function(e) {
            e.stopPropagation(); // منع انتشار الحدث إلى العناصر الأخرى
            $(".actions").addClass("d-none"); // إخفاء جميع الأزرار الأخرى
            $(this).find(".actions").removeClass("d-none"); // إظهار الأزرار فقط للعنصر المحدد
        });

        // فتح نافذة التعديل وملء البيانات
        $(".edit-structure").on("click", function(e) {
            e.stopPropagation(); // منع انتشار الحدث
            var structureId = $(this).data("id");
            var structureName = $(this).data("name");

            $("#editStructureId").val(structureId);
            $("#editStructureName").val(structureName);
        });

        // فتح نافذة الحذف وتعيين معرف الهيكل
        $(".delete-structure").on("click", function(e) {
            e.stopPropagation(); // منع انتشار الحدث
            var structureId = $(this).data("id");
            $("#deleteStructureId").val(structureId);
        });

        // إرسال البيانات لتعديل الهيكل
        $("#editStructureForm").on("submit", function(e) {
            e.preventDefault();
            $.ajax({
                url: "{% url 'edit_structure' %}",
                method: "POST",
                data: $(this).serialize(),
                success: function() {
                    location.reload();
                },
                error: function() {
                    alert("حدث خطأ أثناء التعديل.");
                }
            });
        });

        // حذف الهيكل عند النقر على زر الحذف
        $("#deleteStructureForm").on("submit", function(e) {
            e.preventDefault();
            $.ajax({
                url: "{% url 'delete_structure' %}",
                method: "POST",
                data: $(this).serialize(),
                success: function() {
                    location.reload();
                },
                error: function() {
                    alert("حدث خطأ أثناء الحذف.");
                }
            });
        });
    });


// $(document).ready(function () {
//   $(".details").on("click", function () {
//     var workflowId = $(this).data("workflow-id");
//     var modal = $("#detailsModalworkflow");

//     $.ajax({
//       url: `/transaction_management/get-workflow/${workflowId}/`,
//       type: "GET",
//       success: function (response) {
//         modal.find(".modal-body").html(response);
//         console.log(response);
//         modal.modal("show");
//       },
//       error: function (xhr, status, error) {
//         const errorMsg = `
//           <div class="alert alert-danger alert-dismissible fade show">
//             <strong>خطأ!</strong> فشل تحميل بيانات المعاملة (${xhr.status})
//             <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
//           </div>
//         `;
//         modal.find(".modal-body").html(errorMsg);
//         modal.modal("show");
//       },
//     });
//   });
// });






    document.querySelectorAll(".nav-item").forEach((item) => {
      item.addEventListener("click", function (e) {
        e.stopPropagation();
        const submenu = this.nextElementSibling;

        document.querySelectorAll(".submenu").forEach((menu) => {
          if (menu !== submenu) {
            menu.classList.remove("active");
            menu.previousElementSibling.classList.remove("active");
          }
        });

        this.classList.toggle("active");
        submenu.classList.toggle("active");
      });
    });

    document.querySelectorAll(".submenu li").forEach((item) => {
      item.addEventListener("click", function (e) {
        e.stopPropagation();
        const filterId = this.dataset.filter;

        document.querySelectorAll(".content-section").forEach((section) => {
          section.classList.remove("active");
        });

        document.getElementById(filterId).classList.add("active");
      });
    });





    




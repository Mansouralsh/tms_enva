$(document).ready(function () {
  $("#select-all-workflow").on("click", function () {
    $(".workflow-checkbox").prop("checked", this.checked);
  });
  $(".workflow-checkbox").on("click", function () {
    if (!this.checked) {
      $("#select-all-workflow").prop("checked", false);
    }
  });

  $("#delete-selected").on("click", function () {
    var selected_ids = [];
    $(".workflow-checkbox:checked").each(function () {
      selected_ids.push($(this).data("id"));
    });

    if (selected_ids.length === 0) {
      alert("الرجاء اختيار سير العمل للحذف");
      return;
    }

    if (!confirm("هل أنت متأكد من حذف سير العمل المحددة؟")) {
      return;
    }

    $.ajax({
      url: "transaction_management/delete_transaction/",
      type: "POST",
      data: {
        transaction_ids: JSON.stringify(selected_ids),
        csrfmiddlewaretoken: $("input[name=csrfmiddlewaretoken]").val(),
      },
      success: function (response) {
        alert("تم حذف سير العمل المحددة بنجاح");
      },
      error: function (xhr, status, error) {
        alert("حدث خطأ أثناء عملية الحذف: " + error);
      },
    });
  });
});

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

$(document).ready(function () {
  $(".details").on("click", function () {
    var transactionId = $(this).data("id");
    var modal = $("#detailsModal");

    $.ajax({
      url: `/transaction_management/get-transaction/${transactionId}/`, // تأكد من المسار الكامل
      type: "GET",
      success: function (response) {
        modal.find(".modal-body").html(response);
        modal.modal("show"); // تأكد من إظهار المودال بعد تحميل البيانات
      },
      error: function (xhr, status, error) {
        const errorMsg = `
          <div class="alert alert-danger alert-dismissible fade show">
            <strong>خطأ!</strong> فشل تحميل بيانات المعاملة (${xhr.status})
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
          </div>
        `;
        modal.find(".modal-body").html(errorMsg);
        modal.modal("show");
      },
    });
  });
});




// ViewTransitionDetails

  document.addEventListener("DOMContentLoaded", function () {
    const dropzone = document.getElementById("attachmentDropzone");
    const fileInput = document.getElementById("fileInput");
    const preview = document.getElementById("attachmentsPreview");
    let files = [];

    dropzone.addEventListener("click", (e) => {
      if (e.target === dropzone) {
        fileInput.click();
      }
    });

    fileInput.addEventListener("change", function () {
      files = Array.from(this.files);
      updatePreview();
    });

    dropzone.addEventListener("dragover", (e) => {
      e.preventDefault();
      dropzone.classList.add("border-primary");
    });

    dropzone.addEventListener("dragleave", () => {
      dropzone.classList.remove("border-primary");
    });

    dropzone.addEventListener("drop", (e) => {
      e.preventDefault();
      dropzone.classList.remove("border-primary");
      const newFiles = Array.from(e.dataTransfer.files);

      files = [...files, ...newFiles];
      updatePreview();
      updateFileInput();
    });

    function updatePreview() {
      preview.innerHTML = "";
      files.forEach((file, index) => {
        const div = document.createElement("div");
        div.className =
          "d-flex align-items-center justify-content-between mb-2 p-2 bg-light rounded";
        div.innerHTML = `
                <div class="d-flex align-items-center">
                    <i class="fas fa-file-alt me-2"></i>
                    <span>${file.name}</span>
                </div>
                <div>
                    <small class="text-muted me-3">${(
                      file.size /
                      1024 /
                      1024
                    ).toFixed(2)}MB</small>
                    <button type="button" class="btn btn-danger btn-sm" onclick="removeFile(${index})">
                        <i class="fas fa-times"></i>
                    </button>
                </div>
            `;
        preview.appendChild(div);
      });
    }

    window.removeFile = function (index) {
      files = files.filter((_, i) => i !== index);
      updatePreview();
      updateFileInput();
    };

    function updateFileInput() {
      const dataTransfer = new DataTransfer();
      files.forEach((file) => dataTransfer.items.add(file));
      fileInput.files = dataTransfer.files;
    }
  });

  document.querySelectorAll(".preview-btn").forEach((btn) => {
    btn.addEventListener("click", function () {
      const fileUrl = this.dataset.url;
      const fileType = this.dataset.type;
      const modal = new bootstrap.Modal("#previewModal");

      document.getElementById("previewTitle").textContent =
        this.dataset.filename;
      const previewContent = document.getElementById("previewContent");

      if (fileType.startsWith("image/")) {
        previewContent.innerHTML = `<img src="${fileUrl}" class="preview-img">`;
      } else if (fileType === "application/pdf") {
        previewContent.innerHTML = `<iframe src="${fileUrl}#toolbar=0"></iframe>`;
      } else if (fileType.startsWith("text/")) {
        fetch(fileUrl)
          .then((response) => response.text())
          .then((text) => {
            previewContent.innerHTML = `<pre>${text}</pre>`;
          });
      } else {
        previewContent.innerHTML = "عرض الملف غير متاح لهذا النوع";
      }

      modal.show();
    });
  });






// createTransaction


document.addEventListener("DOMContentLoaded", function () {
  const dynamicFields = document.getElementById("dynamic-fields");
  const addFieldBtn = document.getElementById("add-field");
  const dropzone = document.getElementById("attachmentDropzone");

  const updateRowAndHeaders = (select) => {
    if (select) {
      const row = select.closest("tr");
      const type = select.value;
      const isAuto = ["auto_date", "auto_datetime"].includes(type);
      const needsOptions = ["dropdown", "radio", "checkbox"].includes(type);
      const isFileField = ["file", "image"].includes(type);
      const hideMaxLength = isAuto || needsOptions;

      row.querySelector(".required-switch").closest("td").style.display = isAuto
        ? "none"
        : "table-cell";
      row.querySelector(".max-length-input").closest("td").style.display =
        hideMaxLength ? "none" : "table-cell";
      row.querySelector(".default-value").style.display =
        isAuto || isFileField ? "none" : "table-cell";
      row.querySelector(".options-input").style.display = needsOptions
        ? "table-cell"
        : "none";
      row.querySelector(".extensions-input").style.display = isFileField
        ? "table-cell"
        : "none";
    }

    const headers = {
      required: false,
      defaultValue: false,
      maxLength: false,
      options: false,
      extensions: false,
    };

    document.querySelectorAll(".field-row").forEach((row) => {
      const type = row.querySelector(".field-type-select").value;
      if (!["auto_date", "auto_datetime"].includes(type))
        headers.required = true;
      if (!["auto_date", "auto_datetime", "file", "image"].includes(type))
        headers.defaultValue = true;
      if (
        ![
          "auto_date",
          "auto_datetime",
          "dropdown",
          "radio",
          "checkbox",
        ].includes(type)
      )
        headers.maxLength = true;
      if (["dropdown", "radio", "checkbox"].includes(type))
        headers.options = true;
      if (["file", "image"].includes(type)) headers.extensions = true;
    });

    document.querySelector(".required-header").style.display = headers.required
      ? "table-cell"
      : "none";
    document.querySelector(".default-value-header").style.display =
      headers.defaultValue ? "table-cell" : "none";
    document.querySelector(".max-length-header").style.display =
      headers.maxLength ? "table-cell" : "none";
    document.querySelector(".options-header").style.display = headers.options
      ? "table-cell"
      : "none";
    document.querySelector(".extensions-header").style.display =
      headers.extensions ? "table-cell" : "none";
  };

  const addNewField = () => {
    const newRow = document.querySelector(".field-row").cloneNode(true);
    newRow.querySelectorAll("input, select").forEach((input) => {
      if (input.type !== "checkbox") input.value = "";
      else input.checked = false;
    });

    newRow
      .querySelector(".field-type-select")
      .addEventListener("change", (e) => {
        updateRowAndHeaders(e.target);
      });

    dynamicFields.appendChild(newRow);
    updateRowAndHeaders(newRow.querySelector(".field-type-select"));
  };

  const deleteField = (e) => {
    if (!e.target.closest(".remove-field")) return;
    const row = e.target.closest("tr");
    row.classList.add("removing-row");
    setTimeout(() => {
      row.remove();
      updateRowAndHeaders(null);
    }, 300);
  };

  const initDropzone = () => {
    dropzone.addEventListener("dragover", (e) => {
      e.preventDefault();
      dropzone.classList.add("dragover");
    });

    dropzone.addEventListener("dragleave", () => {
      dropzone.classList.remove("dragover");
    });

    dropzone.addEventListener("drop", (e) => {
      e.preventDefault();
      dropzone.classList.remove("dragover");
      const files = e.dataTransfer.files;
      handleFiles(files);
    });

    dropzone.querySelector("input").addEventListener("change", (e) => {
      handleFiles(e.target.files);
    });
  };

  const handleFiles = (files) => {
    Array.from(files).forEach((file) => {
      if (file.size > 25 * 1024 * 1024) {
        alert("الحد الأقصى لحجم الملف 25MB");
        return;
      }
    });
  };

  const init = () => {
    document.querySelectorAll(".field-type-select").forEach((select) => {
      select.addEventListener("change", (e) => updateRowAndHeaders(e.target));
      updateRowAndHeaders(select);
    });

    addFieldBtn.addEventListener("click", addNewField);
    dynamicFields.addEventListener("click", deleteField);
    initDropzone();
  };

  init();
});
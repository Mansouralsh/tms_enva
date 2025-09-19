$(document).ready(function(){
  $('.details').on('click', function() {
    var tranClientTran = $(this).data('client-transaction-id');
    var modal = $('#detailsModalClientTransaction');

    $.ajax({
      url: `/employee/transaction-detail/${tranClientTran}/`,
      type: 'GET',
      success: function(response) {
    
        modal.find('.modal-body').html(response);
        console.log(response);
        modal.modal('show'); 

      },
      error: function(xhr, status, error) {
        const errorMsg = `
          <div class="alert alert-danger alert-dismissible fade show">
            <strong>خطأ!</strong> فشل تحميل بيانات المعاملة (${xhr.status})
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
          </div>
        `;
        modal.find('.modal-body').html(errorMsg);
        modal.modal('show');
      }
    });
  });
});




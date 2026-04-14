/*====================django ajax ======*/
document.write('<script src="/static/main/js/csrftoken.js"></script>');
/*===============================django ajax end===*/

//全域設定
$(function(){
    $('#btn1').click(function(){
        $('#workOrder_bom').bootstrapTable('refresh')
    });

    $('#datetimepicker').datetimepicker({
        format: 'YYYY-MM-DD',
        defaultDate: new Date(),
        locale: moment.locale('zh-tw'),
    });
});

$(function(){
    $('#workOrder_bom').bootstrapTable({
        columns:[ //欄位設定
            {field:'SM_DATE', title:'生產日期', align:'left', width:10, visible:true, sortable:true},
            {field:'PR_NO', title:'產品編號', align:'left', width:200, visible:true, sortable:true},
            {field:'beh_no', title:'營運中心', align:'left', width:5, visible:true, sortable:true},
            {field:'BARCODE', title:'條碼', align:'left', width:10, visible:true, sortable:true},
            {field:'PR_OKW', title:'重量', align:'right', width:10, visible:true, sortable:true}
        ],
        classes:'table',
        url: "/KV0003/getSMF/",
        method: 'POST', //請求方式（*）
        data : [],//所有資料
        dataType : 'json',//服务器返回的数据类型。
        contentType:"application/x-www-form-urlencoded", //傳送格式設定
        uniqueId:'ISEQ', //哪一個欄位是key
        sortName:'ISEQ', //依照那個欄位排序
        //height : 450,
        pagination : true, //使否要分頁
        clickToSelect: false, //是否啟用點擊選中行
        striped: true, //是否顯示行間隔色
        sortable: true, //是否啟用排序
        singleSelect : true, //设置 true 將禁止多選。

        //可於ToolBar上顯示的按鈕
        showColumns : true, //顯示/隱藏哪些欄位
        showToggle : false, //名片式/table式切換
        showPaginationSwitch : true, //分頁/不分頁切換
        showRefresh : true, //重新整理
        search : true, //查詢
        toolbar : "#toolbar",//加入按鈕群組
        queryParams: function(params){
            var p = {

                //查询框中的参数传递给后台
                // 请求时向服务端传递的参数
                date: $('#date').val(),
            };
            return p;
        },
        onClickCell: function(field, value, row,$element){
            //$element.attr('contenteditable', true);
            $element.blur(function(){
                let index = $element.parent().data('index');
                let tdValue = $element.html();
                saveData(index, field, tdValue);
            })
        },
        onPostBody: function(){
            //body處理完後執行
            $('.edit').attr('contenteditable', true);
        },

        onPageChange:function(currentPage, pageSize) {
            console.log("目前頁數:"+currentPage+",一頁顯示:"+pageSize+"筆");
        },
        pageSize : 10, //一頁顯示幾筆
        pageList : [ 10, 20, 50, 100], //一頁顯示幾筆的選項

        formatRecordsPerPage:function(pageSize) {
            return '&nbsp;&nbsp;每頁顯示' + pageSize + '筆';
        },
        formatShowingRows:function(fromIndex, toIndex, totalSize) {
            //目前第幾頁
            var currentPage = Math.ceil(fromIndex / this.pageSize);
            //總共幾頁
            var totalPageCount = Math.ceil(totalSize / this.pageSize);
            return '第'+currentPage+'頁&nbsp;&nbsp;共'+totalPageCount+'頁';
        }
    });
})

function enterdata(){
    if(confirm("確認?")){
        json = (JSON.stringify($('#workOrder_bom').bootstrapTable('getData')));
        $.ajax({
            url: "/KV0003/I_SMB/",
            type: 'POST',
            data: {
                data : json
            },
            dataType: 'json',
            //async:false,
            success: function(data) {
                unWait()
                //$('#scan').bootstrapTable('refresh');
                //alert('處理成功');
            },
            //beforeSend: unWait(), //在完成請求前執行
            //complete: Wait() // 完成送出請求後會執行
        });
    }
}

function unWait() {
    //$('#loadingWait').modal('hide');
    window.location.reload();
}

function myFunction() {
    window.print();
}
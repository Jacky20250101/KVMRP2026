$('#data').bootstrapTable({
    columns:[ //欄位設定
        {field:'checkbox', title:'選取', align:'center', width:1,widthUnit:'%', visible:true, checkbox:true},
        {field:'id', title:'序號', align:'left', width:2, widthUnit:'%', visible:false, sortable:true},
        {field:'debit_no', titleTooltip:'debit_no', title:'型態', align:'left', width:5,widthUnit:'%', visible:true, sortable:true},
        {field:'debit_desc', title:'名稱', align:'left', width:5, widthUnit:'%', visible:true, sortable:true},
        {field:'debit_datumnum', title:'參數值', align:'left', width:5, widthUnit:'%', visible:true, sortable:true},
        {field:'status', title:'使用狀態', align:'left', width:5, widthUnit:'%', visible:true, sortable:true},
        {field:'createuser', title:'建立者', align:'left', width:5, widthUnit:'%', visible:false, sortable:true},
    ],
    classes:'table table-striped table-bordered table-hover table-sm',
    url: "/Purchase/B0005/data/",
    method: 'POST', //請求方式（*）
    data : [],//所有資料
    dataType : 'json',//服务器返回的数据类型。
    contentType:"application/x-www-form-urlencoded", //傳送格式設定
    uniqueId:'id', //哪一個欄位是key
    sortName:'id', //依照那個欄位排序
    //height : 450,
    pagination : true, //使否要分頁
    clickToSelect: true, //是否啟用點擊選中行
    striped: true, //是否顯示行間隔色
    sortable: true, //是否啟用排序
    singleSelect : true, //设置 true 將禁止多選。

    //可於ToolBar上顯示的按鈕
    showColumns : true, //顯示/隱藏哪些欄位
    showToggle : false, //名片式/table式切換
    showPaginationSwitch : true, //分頁/不分頁切換
    showRefresh : true, //重新整理
    search : true, //查詢
    toolbar : "#warehoseBtn",//加入按鈕群組

    /*onPageChange:function(currentPage, pageSize) {
        console.log("目前頁數:"+currentPage+",一頁顯示:"+pageSize+"筆");
    },*/
    pageSize : 20, //一頁顯示幾筆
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


function myFunction(){
    var row = $('#data').bootstrapTable('getSelections');
    if(isEmptyObject(row)){
        var row = row[0];
        $('#exampleModal').modal('show');
        $("#id").attr("value",row['id']);
        $("#debit_no").attr("value",row['debit_no']);
        document.getElementById("debit_desc").value = row['debit_desc'];
        document.getElementById("debit_datumnum").value = row['debit_datumnum'];
        if(row['status'] == 'Y')
            document.getElementById("status1").checked = "checked";
        else
            document.getElementById("status2").checked = "checked";
    }else{
        alert('請選擇修改資料');
    }
}

function saveData(){
    var status = $("[name='status'").filter(":checked");

    $.ajax({
            url: "/Purchase/B0005/upData/",
            type: 'POST',
            data: {
                id : $('#id').val(),
                debit_no : $('#debit_no').val(),
                debit_desc : $('#debit_desc').val(),
                debit_datumnum :$('#debit_datumnum').val(),
                status : status.val(),
            },
            dataType: 'json',
            async:false,
        });

    $("#data").bootstrapTable('refresh');
}
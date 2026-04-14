$(function(){

    //日期設定
    $('#datetimepicker').datetimepicker({
        format: 'YYYY-MM-DD',
        defaultDate: new Date(),
        locale: moment.locale('zh-tw')
    });

    $.ajax({
        url: "/main/",
        type: "POST",
        data: {"case" : "1"},
        dataType: "json",
        success: function(data){
            var html = "";
            for(var i = 0;i < data.length;i++){
                html += "<option value='" + data[i].barcode_en + "'>" + data[i].FA_sname + "</option>";
            }
            $("#sel1").append(html)
        }
    });

    $('#btn1').click(function(){
        $('#PickDate').bootstrapTable('refresh')
    })
});

$('#PickDate').bootstrapTable({
    columns:[ //欄位設定
        
        {field:'IMN01', title:'調撥單號', align:'left', width:16, widthUnit:'%', visible:true, sortable:true},
        {field:'IMM02', title:'調撥日期', align:'left', width:9, widthUnit:'%', visible:true, sortable:true},
		{field:'IMM09', title:'備註', align:'left', width:24, widthUnit:'%', visible:true, sortable:true},
		{field:'OCC02', title:'客戶', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
		{field:'IMN03', title:'料號', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
		{field:'IMA02', title:'名稱', align:'left', width:24, widthUnit:'%', visible:true, sortable:true},
		{field:'IMN06', title:'原批號', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
		{field:'IMN17', title:'轉出批號', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
		{field:'IMNUD10', title:'件數', align:'center', width:8, widthUnit:'%', visible:true, sortable:true},
		{field:'IMN28', title:'理由碼', align:'left', width:6, widthUnit:'%', visible:true, sortable:true},
		{field:'IMNUD06', title:'出貨單', align:'left', width:16, widthUnit:'%', visible:true, sortable:true},

    ],
    classes:'table',
    url: "/Inventory/I0014/pickdata/",
    method: 'POST', //請求方式（*）
    data : [],//所有資料
    dataType : 'json',//服务器返回的数据类型。
    contentType:"application/x-www-form-urlencoded", //傳送格式設定
    uniqueId:'id', //哪一個欄位是key
    //sortName:'ID', //依照那個欄位排序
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
    toolbar : "#btnGroup02",//加入按鈕群組
    queryParams: function(params){
        var p = {
            //查询框中的参数传递给后台
            // 请求时向服务端传递的参数
            sdate : $('#date').val(),
        };
        return p;
    },

    /*onPageChange:function(currentPage, pageSize) {
        console.log("目前頁數:"+currentPage+",一頁顯示:"+pageSize+"筆");
    },*/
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


function PickShow(){
    json = $('#barcodeDate').bootstrapTable('getAllSelections');
    if(isEmptyObject(json)){
        $('#PickDate').bootstrapTable('refresh')
        $('#exampleModal').modal('show');
    }
    else
        alert('請選擇條碼');
}


function Wait() {
    $('#exampleModal').modal('hide');
}

function unWait() {
    $('#barcodeDate').bootstrapTable('refresh');
}
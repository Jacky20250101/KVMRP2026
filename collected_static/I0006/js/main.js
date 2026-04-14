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
                
				if(i==0)
					html += "<option selected value='" + data[i].barcode_en + "'>" + data[i].FA_sname + "</option>";
				else
					html += "<option value='" + data[i].barcode_en + "'>" + data[i].FA_sname + "</option>";
            }
            $("#sel1").append(html)
        }
    });

    $('#btn1').click(function(){
        $('#PickDate').bootstrapTable('refresh')
    })
});

//條件無法選取
function formatter(value, row, index) {
    //if (row.STATUS == "確認")
      //  return {disabled: true}
    return value
}

//條件改變顏色
function cellStyle(value, row, index) {
    if (value == "確認"){
        return {classes:"bg-success"}
    }
    return{classes:""}
}

function cellStyle_De(value, row, index) {
    if (value == "刪除"){
        return {classes:"text-danger"}
    }
    return{classes:"text-body"}
}

$('#PickDate').bootstrapTable({
    columns:[ //欄位設定
        {field:'checkbox', title:'選取', align:'center', width:1, widthUnit:'%', visible:true, checkbox:true, formatter:formatter},
        {field:'ISEQ', title:'文件號', align:'left', width:30, widthUnit:'%', visible:false, sortable:true},
        {field:'NDATE', title:'出貨日期', align:'left', width:20, widthUnit:'%', visible:true, sortable:true},
        {field:'PF02', title:'單別', align:'left', width:20, widthUnit:'%', visible:true, sortable:true},
        {field:'DOCNO', title:'單號', align:'left', width:20, widthUnit:'%', visible:true, sortable:true},
        {field:'BARCODE', title:'條碼', align:'left', width:20, widthUnit:'%', visible:true, sortable:true},
        {field:'PR_NAME', title:'產品名稱', align:'left', width:20, widthUnit:'%', visible:true, sortable:true},
        {field:'PR_WEIGHT', title:'磅重', align:'right', width:20, widthUnit:'%', visible:false, sortable:true},
        {field:'PR_WATER', title:'失水', align:'right', width:20, widthUnit:'%', visible:false, sortable:true},
        {field:'PR_OKW', title:'淨重', align:'right', width:20, widthUnit:'%', visible:true, sortable:true},
        {field:'STATUS', title:'狀態', align:'left', width:20, widthUnit:'%', visible:true, sortable:true, cellStyle:cellStyle},
        {field:'IS_DEL', title:'刪除註記', align:'left', width:20, widthUnit:'%', visible:true, sortable:true, cellStyle:cellStyle_De},
        {field:'ITF03', title:'刷標人員', align:'left', width:20, widthUnit:'%', visible:true, sortable:true},
    ],
    classes:'table',
    url: "/Inventory/I0006/pickdata/",
    method: 'POST', //請求方式（*）
    data : [],//所有資料
    dataType : 'json',//服务器返回的数据类型。
    contentType:"application/x-www-form-urlencoded", //傳送格式設定
    //uniqueId:'id', //哪一個欄位是key
    //sortName:'ID', //依照那個欄位排序
    //height : 450,
    pagination : true, //使否要分頁
    clickToSelect: true, //是否啟用點擊選中行
    striped: true, //是否顯示行間隔色
    sortable: true, //是否啟用排序
    singleSelect : false, //设置 true 將禁止多選。

    //可於ToolBar上顯示的按鈕
    showColumns : true, //顯示/隱藏哪些欄位
    showToggle : false, //名片式/table式切換
    showPaginationSwitch : true, //分頁/不分頁切換
    showRefresh : true, //重新整理
    search : true, //查詢
    toolbar : "#btnGroup01",//加入按鈕群組
    queryParams: function(params){
        var p = {
            //查询框中的参数传递给后台
            // 请求时向服务端传递的参数
            en: $('#sel1').val(),
            date : $('#date').val(),
            status : $('#status').val(),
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

function Pick_De(){
    pick = $('#PickDate').bootstrapTable('getAllSelections');
    if(isEmptyObject(pick)){
        if(confirm("刪除確認?")){
            var pickdata = (JSON.stringify($('#PickDate').bootstrapTable('getAllSelections')));

            //console.log(json);
            $.ajax({
                url: "/Inventory/I0006/Pick_De/",
                type: 'POST',
                data: {
                    pickdata : pickdata,
                },
                dataType: 'json',
                //async:false,
                success: function(data) {
                    unWait();
                },
                beforeSend: Wait(), //在完成請求前執行
            });
        }
    }
    else
        alert('請選擇單號');
}

function Wait() {
    $('#waitdata').modal('show');
}

function unWait() {
     $('#waitdata').modal('hide');
     $('#PickDate').bootstrapTable('refresh');
}
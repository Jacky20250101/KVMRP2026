$(function(){
    $.ajax({
        url: "/Produce/P0002/",
        type: "POST",
        data: {"case" : "1"},
        dataType: "json",
        success: function(data){
            var html = "";
            for(var i = 0;i < data.length;i++){
                html += "<option value='" + data[i].ID + "'>" + "(" + data[i].ID + ")" + data[i].Name + "</option>";
            }
            $("#sel1").append(html)
        }
    });

    $('#btn1').click(function(){
        $('#workOrder').bootstrapTable('refresh')
    })
});

window.operateEvents = {
        'click .addToMyCourse' : function(e, value, row, index) {
            alert(row.ISEQ);
            alert(e);
            alert(value);
            alert(index);
        },
        'click .workOrder_btn' : function(e, value, row, index) {
            $('#workOrder_s').bootstrapTable('refresh',{
                query:{
                    WSName: row.Name,
                }});
        }
}

function operateFormatter(value, row, index) {
        return [
            '<button type="button" class="workOrder_btn btn btn-primary" data-toggle="modal" data-target="#workOrderModal">內容</button>'
            ].join('');
}

$('#workOrder').bootstrapTable({
    columns:[ //欄位設定
        //{field:'checkbox', title:'選取', align:'center', width:5,widthUnit:'%', visible:true, checkbox:true},
        {field:'Name', title:'編號', align:'left', width:20, widthUnit:'%', visible:true, sortable:true},
        {field:'ShowName', title:'名稱', titleTooltip:'名稱', align:'left', width:20,widthUnit:'%', visible:true, sortable:true},
        {field:'BasketWT', title:'扣籃重', align:'right', width:5, widthUnit:'%', visible:true, sortable:true, searchable:false},
        {field:'Moisture', title:'扣水重', align:'right', width:5, widthUnit:'%', visible:true, sortable:true, searchable:false},
        {field:'SubType', title:'中分類', align:'center', width:5, widthUnit:'%', visible:true, sortable:true},
        {field:'operate', title:'操作',align:'center',width:10, widthUnit:'%',searchable:false,events : operateEvents,formatter: operateFormatter}
    ],
    classes:'table table-striped table-bordered table-hover table-sm',
    url: "/Produce/P0002/workOrder/",
    method: 'POST', //請求方式（*）
    data : [],//所有資料
    dataType : 'json',//服务器返回的数据类型。
    contentType:"application/x-www-form-urlencoded", //傳送格式設定
    uniqueId:'Name', //哪一個欄位是key
    sortName:'Name', //依照那個欄位排序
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
    toolbar : "#warehoseBtn",//加入按鈕群組
    queryParams: function(params){
        var p = {
            //查询框中的参数传递给后台
            // 请求时向服务端传递的参数
            ID: $('#sel1').val(),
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

$('#workOrder_s').bootstrapTable({
    columns:[ //欄位設定
        //{field:'checkbox', title:'選取', align:'center', width:5,widthUnit:'%', visible:true, checkbox:true},
        {field:'id', title:'序號', align:'left', width:5, widthUnit:'%', visible:true, sortable:true},
        {field:'PN', title:'編號', titleTooltip:'名稱', align:'left', width:10,widthUnit:'%', visible:true, sortable:true},
        {field:'SName', title:'名稱', align:'left', width:50, widthUnit:'%', visible:true, sortable:true, searchable:false},
        {field:'PackageCode', title:'單位', align:'left', width:5, widthUnit:'%', visible:true, sortable:true, searchable:false},
        //{field:'SubType', title:'中分類', align:'center', width:5, widthUnit:'%', visible:true, sortable:true},
        //{field:'operate', title:'操作',align:'center',width:10, widthUnit:'%',searchable:false,events : operateEvents,formatter: operateFormatter}
    ],
    classes:'table table-striped table-bordered table-hover table-sm',
    url: "/Produce/P0002/workOrder_s/",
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
    singleSelect : false, //设置 true 將禁止多選。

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
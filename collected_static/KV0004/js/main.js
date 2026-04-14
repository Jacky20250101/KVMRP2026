/*====================django ajax ======*/
document.write('<script src="/static/main/js/csrftoken.js"></script>');
/*===============================django ajax end===*/

window.operateEvents = {
        'click .addToMyCourse' : function(e, value, row, index) {
            alert(row.ISEQ);
            alert(e);
            alert(value);
            alert(index);
        },
        'click .myCourse' : function(e, value, row, index) {
            $('#warehose_s').bootstrapTable('refresh',{
                query:{
                    en: $('#sel1').val(),
                    SM_DATE: row.SM_DATE,
                    PR_NO: row.PR_NO,
                    PR_SIZE: row.PR_SIZE
                }});
        }
}

$(function(){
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
        $('#warehose').bootstrapTable('refresh')
    })

});

function operateFormatter(value, row, index) {
        return [
            '<button type="button" class="myCourse btn btn-primary" data-toggle="modal" data-target="#exampleModal">明細</button>'
            ].join('');
}

$('#warehose').bootstrapTable({
    columns:[ //欄位設定
        {field:'checkbox', title:'選取', align:'center', width:5,widthUnit:'%', visible:true, checkbox:true},
        {field:'ID', title:'代號', align:'center', width:5,widthUnit:'%', visible:false, sortable:true},
        {field:'SM_DATE', title:'生產日期', titleTooltip:'生產日期', align:'center', width:10,widthUnit:'%', visible:true, sortable:true},
        {field:'PR_NO', title:'料號', align:'center', width:10,widthUnit:'%', visible:true, sortable:true},
        {field:'PR_NAME', title:'名稱', align:'left', width:50,widthUnit:'%', visible:true, sortable:true},
        {field:'PR_SIZE', title:'單位', align:'center', width:5,widthUnit:'%', visible:true, sortable:true},
        {field:'countBARCODE', title:'數量', align:'right', width:10,widthUnit:'%', visible:true, sortable:true,searchable:false},
		{field:'beh_no', title:'類別', align:'right', width:5,widthUnit:'%', visible:true},
        {field:'operate', title:'操作',align:'center',width:10,widthUnit:'%',searchable:false,events : operateEvents,formatter: operateFormatter}
    ],
    classes:'table',
    url: "/KV0004/warehose/",
    method: 'POST', //請求方式（*）
    data : [],//所有資料
    dataType : 'json',//服务器返回的数据类型。
    contentType:"application/x-www-form-urlencoded", //傳送格式設定
    uniqueId:'ID', //哪一個欄位是key
    sortName:'ID', //依照那個欄位排序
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
            en: $('#sel1').val(),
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

$('#warehose_s').bootstrapTable({
    columns:[ //欄位設定
        {field:'checkbox', title:'選取', align:'center', width:20, visible:true, checkbox:true},
        {field:'id', title:'代號', align:'center', width:20, visible:false, sortable:true},
        {field:'PR_NO', title:'料號', align:'center', width:20, visible:true, sortable:true},
        {field:'PR_NAME', title:'名稱', align:'left', width:400, visible:true, sortable:true},
        {field:'BARCODE', title:'標籤編號', align:'left', width:200, visible:true, sortable:true},
    ],
    classes:'table',
    url: "/KV0004/warehose_s/",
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
    toolbar : "#warehos_seBtn",//加入按鈕群組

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


function changeWarehouse(){
    if(confirm("庫存調整確認?")){
        json = (JSON.stringify($('#warehose').bootstrapTable('getAllSelections')));
        //console.log(json);
        $.ajax({
            url: "/KV0004/warehoseRevision/",
            type: 'POST',
            data: {
                en : $('#sel1').val(),
                data : json,
            },
            dataType: 'json',
            //async:false,
            success: function(data) {
                unWait()
                //$('#scan').bootstrapTable('refresh');
                //alert('處理成功');
                //console.log(data);
            },
            //beforeSend: unWait(), //在完成請求前執行
            complete: Wait() // 完成送出請求後會執行
        });
    }
}

function changeWarehouse_s(){
    if(confirm("庫存調整確認?")){
        json = (JSON.stringify($('#warehose_s').bootstrapTable('getAllSelections')));
        //console.log(json);
        $.ajax({
            url: "/KV0004/warehoseRevision_s/",
            type: 'POST',
            data: {
                en : $('#sel1').val(),
                data : json,
            },
            dataType: 'json',
            //async:false,
            success: function(data) {
                unWait()
                //$('#scan').bootstrapTable('refresh');
                //alert('處理成功');
                //console.log(data);
            },
            //beforeSend: $('#warehose_s').modal('hide'), //在完成請求前執行
            complete: Wait() // 完成送出請求後會執行
        });
    }
}

function Wait() {
    $('#exampleModal').modal('hide');
}

function unWait() {
    $('#warehose').bootstrapTable('refresh')
}

function myFunction() {
    window.print();
}
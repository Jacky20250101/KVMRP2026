/*====================django ajax ======*/
document.write('<script src="/static/main/js/csrftoken.js"></script>');
/*===============================django ajax end===*/

//查詢資料
$(function(){
    $('#btn1').click(function(){
        $('#scan').bootstrapTable('refresh')
    })
})

//查詢明細資料
window.operateEvents = {
        'click .addToMyCourse' : function(e, value, row, index) {
            alert(row.ISEQ);
            alert(e);
            alert(value);
            alert(index);
        },
        'click .myCourse' : function(e, value, row, index) {
            $('#scan_data').bootstrapTable('refresh',{
                query:{
                    ISEQ: row.ISEQ,
                    DOC_TYPE: row.DOC_TYPE,
                    DOCNO: row.DOCNO
                }});
        }
}
//呼叫明細浮動視窗
function operateFormatter(value, row, index) {
        return [
            '<button type="button" class="myCourse btn btn-primary" data-toggle="modal" data-target="#exampleModal">明細</button>'
            ].join('');
}

function cellStyle(value, row, index) {
    if (value == "確認"){
        return {classes:"bg-success"}
    }
    return{classes:"bg-info"}
}
function formatter(value, row, index) {
    if (row.STATUS == "確認")
        return {disabled: true}
    return value
}

//產生資料
$('#scan').bootstrapTable({
    columns:[ //欄位設定
        {field:'checkbox', title:'選取', align:'center', width:20, visible:true, checkbox:true,formatter: formatter},
        {field:'ISEQ', title:'代號', align:'center', width:20, visible:true, sortable:true},
        {field:'DOC_TYPE', title:'單號', align:'center', width:20, visible:true, sortable:true},
        {field:'DOCNO', title:'序號', align:'center', width:20, visible:true, sortable:true},
        {field:'amount', title:'數量', align:'center', width:20, visible:true, sortable:true},
        {field:'STATUS', title:'狀態', align:'center', width:20, visible:true, sortable:true, cellStyle: cellStyle},
        {field:'CR_DATE', title:'上傳日期', align:'left', width:20, visible:true, sortable:true},
        {field:'operate', title:'操作',align:'center',width:20,events : operateEvents,formatter: operateFormatter}
    ],
    classes:'table',
    url: "/KV0001/Q_ITFILE_D_G/",
    method: 'POST', //請求方式（*）
    data : [],//所有資料
    dataType : 'json',//服务器返回的数据类型。
    contentType:"application/x-www-form-urlencoded", //傳送格式設定
    uniqueId:'ISEQ', //哪一個欄位是key
    sortName:'ISEQ', //依照那個欄位排序
    //height : 450,
    pagination : true, //使否要分頁
    clickToSelect: true, //是否啟用點擊選中行
    striped: true, //是否顯示行間隔色
    sortable: true, //是否啟用排序
    singleSelect : false, //设置 true 將禁止多選。
    exportDataType: 'all',//資料匯出'','all','selected'
    exportTypes: ['json', 'xml', 'csv', 'txt', 'sql', 'excel', 'pdf'],//輸出格式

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
            en: $('#sel1').val(),
            status: $('#sel2').val(),
        };
        return p;
    },
    /*rowStyle:function(row,index){
        if (row.STATUS == "確認")
            return { classes:"success"}
        else
            return {}
    },*/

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

//全域jquery設定
$(function () {
    //日期設定
    $('#datetimepicker').datetimepicker({
        format: 'YYYY-MM-DD',
        defaultDate: new Date(),
        locale: moment.locale('zh-tw')
    });

    //營運中心
    $.ajax({
        url: "/KV0001/Q_SMfactor/",
        type: 'POST',
        data: {},
        dataType: 'json',
        success: function(data) {
            var html = "";
            for( var i = 0;i<data.length;i++){
                //console.log(data[i]);
                
				if(i==0)
					html += "<option selected value='" + data[i].barcode_en + "'>" + data[i].FA_sname + "</option>";
				else
					html += "<option value='" + data[i].barcode_en + "'>" + data[i].FA_sname + "</option>";
				
            }
            $("#sel1").append(html);
        }
    });
});

//產生明細資料
 $('#scan_data').bootstrapTable({
    columns:[ //欄位設定
        //{field:'checkbox', title:'選取', align:'center', width:20, visible:true, checkbox:true},
        {field:'ISEQ', title:'代號', align:'center', width:20, visible:true, sortable:true},
        {field:'SM_DATE', title:'生產日期', align:'center', width:20, visible:true, sortable:true},
        {field:'PR_NO', title:'料號', align:'center', width:200, visible:true, sortable:true},
        {field:'IMA02', title:'名稱', align:'left', width:300, visible:true, sortable:true},
        {field:'amount', title:'數量', align:'right', width:20, visible:true, sortable:true,footerFormatter:getamount},
        {field:'weight', title:'重量', align:'right', width:20, visible:true, sortable:true,footerFormatter:getweight}
    ],
    classes:'table',
    url: "/KV0001/Q_ITFILE_D_S/",
    method: 'POST', //請求方式（*）
    data : {},//所有資料
    dataType : 'json',//服务器返回的数据类型。
    contentType:"application/x-www-form-urlencoded", //傳送格式設定
    uniqueId:'ISEQ', //哪一個欄位是key
    sortName:'ISEQ', //依照那個欄位排序
    height : 450,
    pagination : true, //使否要分頁
    clickToSelect: false, //是否啟用點擊選中行
    striped: true, //是否顯示行間隔色
    sortable: true, //是否啟用排序
    singleSelect : true, //设置 true 將禁止多選。
    showFooter: true,//显示隐藏底部

    //可於ToolBar上顯示的按鈕
    showColumns : true, //顯示/隱藏哪些欄位
    showToggle : false, //名片式/table式切換
    showPaginationSwitch : true, //分頁/不分頁切換
    showRefresh : false, //重新整理
    search : true, //查詢
    //toolbar : "#toolbar",//加入按鈕群組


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
//合計數量
function getamount(data) {
    var sum = 0;
    for (var i=0;i<data.length;i++) {
        sum += data[i].amount
    }
    return sum
};
//合計重量
function getweight(data) {
    var sum = 0;
    for (var i=0;i<data.length;i++) {
        sum += parseFloat(data[i].weight);
    }
    return sum.toFixed(2)
};
//確認出庫
function outBound(id) {
    if (confirm("出庫確認?")){
        //var i = $("#" + id).find("th").attr("data-field");
        //表頭
        var a =new Array();
        $("#" + id).find("th:not(:first):not(:last)").each(function(index,item){
            a.push($(this).attr("data-field"));
        });

        //遍歷選取的，tr、td...拼裝json
        var str = "[" + $("#" + id).find("tr:not(:first).selected").map(function(i,e){
            return "{" + $(e).children("td:not(:first):not(:last)").map(function(j,el){
                return '"' + a[j] + '":"' + $(el).html() + '"';
            }).get().join(",") + "}";
        }).get().join(",") + "]";
        //var json = eval(str);
        //console.log(json);

        //var titles = $("#" + id).find("tr:first .sortable");  //獲得表頭td陣列

        //遍歷非表頭的，tr、td...拼裝json
        /*var json = "[" + $("#" + id).find("tr:not(:first).selected").map(function(i, e) {
          return "{" + $(e).children("td:not(.bs-checkbox):not(:last)").map(function(j, el) {
            return '"' + $(titles[j]).html() + '":"' + $(el).html() +'"';
          }).get().join(",") + "}";
        }).get().join(",") + "]";
        //$("#test").html(json);
        //alert(json);
        var obj = eval(json);
        console.log(json);*/

        $.ajax({
            url: "/KV0001/U_SMbarcode01/",
            type: 'POST',
            data: {date : str},
            dataType: 'json',
            //async:false,
            success: function(data) {
                unWait()
                $('#scan').bootstrapTable('refresh');
                //alert('處理成功');
            },
            //beforeSend: Wait(), //在完成請求前執行
            complete: Wait() // 完成送出請求後會執行
        });
    }
}

function Wait() {
    $('#loadingWait').modal('show');
}

function unWait() {
    $('#loadingWait').modal('hide');
}

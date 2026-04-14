/*====================django ajax ======*/
document.write('<script src="/static/main/js/csrftoken.js"></script>');
/*===============================django ajax end===*/

$(function(){
    $.ajax({
        url: "/main/",
        type: "POST",
        data: {"case" : "1"},
        dataType: "json",
        success: function(data){
            var html = "";
            for(var i = 0;i < data.length;i++){
                //html += "<option value='" + data[i].barcode_en + "'>" + data[i].FA_sname + "</option>";
				if(i==0)
					html += "<option selected value='" + data[i].barcode_en + "'>" + data[i].FA_sname + "</option>";
				else
					html += "<option value='" + data[i].barcode_en + "'>" + data[i].FA_sname + "</option>";
            }
            $("#sel1").append(html)
        }
    });

    $('#datetimepicker').datetimepicker({
        defaultDate: new Date(),
        format: 'YYYY-MM-DD',
        locale: moment.locale('zh-tw')
    });

    $('#btn2').click(function()
	{
        
		$('#tab2-tab').tab('show');
		$('#prodData').bootstrapTable('refresh')
			
    })
	
	$('#btn1').click(function()
	{
        $('#tab1-tab').tab('show');
		$('#produceData').bootstrapTable('refresh')
    })
	
	var selvalue = $("#sel1").val();
        // 檢查所選擇的值並設置str1
	if(selvalue == "I" || selvalue == "N") 
		$('#status').prop('selectedIndex', 1);
	else
		$('#status').prop('selectedIndex', 0);

});

$(document).ready(function(){
    // 監聽select元素的變化事件
    $('#sel1').change(function(){
        // 獲取選擇的值
        var selvalue = $(this).val();
        // 檢查所選擇的值並設置str1
        if(selvalue == "I" || selvalue == "N") 
			$('#status').prop('selectedIndex', 1);
        else
			$('#status').prop('selectedIndex', 0);
        
    });
});

function bule(value, row, index) {return {classes:"text-primary"}}

$('#produceData').bootstrapTable({
    columns:[ //欄位設定
        //{field:'checkbox', title:'選取', align:'center', width:20, visible:true, checkbox:true},
        {field:'id', title:'代號', align:'center', visible:false, sortable:true},
        {field:'SM_DATE', title:'生產日期', align:'center', width:'10%', visible:true, sortable:true},
        {field:'PR_NO', title:'料號', align:'center', width:'10%', visible:true, sortable:true},
        {field:'PR_NAME', title:'名稱', align:'left', width:'200%', visible:true, sortable:true},
        {field:'PR_SIZE', title:'單位', align:'center', width:'10%', visible:true, sortable:true},
        {field:'countBARCODE', title:'數量', align:'right', width:'20%', visible:true, sortable:true,searchable:false},
        {field:'SalesAmount', title:'銷售數量', align:'right', width:'20%', visible:true, sortable:true,searchable:false, cellStyle:bule},
        {field:'PR_PACKmany', title:'隻數', align:'right', width:'20%', visible:false, sortable:true,searchable:false},
        {field:'PR_OKW', title:'重量', align:'right', width:'20%', visible:true, sortable:true,searchable:false},
        {field:'SalesWeight', title:'銷售重量', align:'right', width:'20%', visible:true, sortable:true,searchable:false, cellStyle:bule},
        {field:'price', title:'開盤價', align:'right', width:'20%', visible:false, sortable:true,searchable:false},
        {field:'orderAmount', title:'訂單數量', align:'right', width:'20%', visible:true, sortable:true,searchable:false},
    ],
    classes:'table',
    url: "/Produce/P0001/produce/",
    method: 'POST', //請求方式（*）
    data : [],//所有資料
    dataType : 'json',//服务器返回的数据类型。
    contentType:"application/x-www-form-urlencoded", //傳送格式設定
    uniqueId:'id', //哪一個欄位是key
    sortName:'id', //依照那個欄位排序
    //height : 450,
    pagination : false, //使否要分頁
    clickToSelect: false, //是否啟用點擊選中行
    striped: false, //是否顯示行間隔色
    sortable: true, //是否啟用排序
    singleSelect : false, //设置 true 將禁止多選。
    exportDataType: 'all',//資料匯出'','all','selected'
    exportTypes: ['json', 'xml', 'csv', 'txt', 'sql', 'excel'],//輸出格式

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
            date: $('#date').val(),
            en: $('#sel1').val(),
            status: $('#status').val(),
        };
        return p;
    },
    onPostBody: function(){
        json = $('#produceData').bootstrapTable('getData');
        var amount = 0;
        var weight = 0;
        for(i=0;i<json.length;i++){
            if(json[i].countBARCODE){
                amount += parseInt(json[i]['countBARCODE']);
                weight += math.evaluate(json[i]['PR_OKW']);
            }
        }
        $("#amount").attr("value",amount);
        $("#weight").attr("value",math.round(weight,2));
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

$('#prodData').bootstrapTable({
    columns:[ //欄位設定
        //{field:'checkbox', title:'選取', align:'center', width:20, visible:true, checkbox:true},
        {field:'id', title:'代號', align:'center', visible:false, sortable:true},
        {field:'SM_DATE', title:'生產日期', align:'center', width:'10%', visible:true, sortable:true},
        {field:'PR_NO', title:'料號', align:'center', width:'10%', visible:true, sortable:true},
        {field:'PR_NAME', title:'名稱', align:'left', width:'200%', visible:true, sortable:true},
        {field:'PR_SIZE', title:'單位', align:'center', width:'10%', visible:true, sortable:true},
        {field:'countBARCODE', title:'數量', align:'right', width:'20%', visible:true, sortable:true,searchable:false},
        {field:'SalesAmount', title:'銷售數量', align:'right', width:'20%', visible:true, sortable:true,searchable:false, cellStyle:bule},
        {field:'PR_PACKmany', title:'隻數', align:'right', width:'20%', visible:false, sortable:true,searchable:false},
        {field:'PR_OKW', title:'重量', align:'right', width:'20%', visible:true, sortable:true,searchable:false},
        {field:'SalesWeight', title:'銷售重量', align:'right', width:'20%', visible:true, sortable:true,searchable:false, cellStyle:bule},
        {field:'price', title:'開盤價', align:'right', width:'20%', visible:false, sortable:true,searchable:false},
        {field:'orderAmount', title:'訂單數量', align:'right', width:'20%', visible:true, sortable:true,searchable:false},
    ],
    classes:'table',
    url: "/Produce/P0001/produce/",
    method: 'POST', //請求方式（*）
    data : [],//所有資料
    dataType : 'json',//服务器返回的数据类型。
    contentType:"application/x-www-form-urlencoded", //傳送格式設定
    uniqueId:'id', //哪一個欄位是key
    sortName:'id', //依照那個欄位排序
    //height : 450,
    pagination : false, //使否要分頁
    clickToSelect: false, //是否啟用點擊選中行
    striped: false, //是否顯示行間隔色
    sortable: true, //是否啟用排序
    singleSelect : false, //设置 true 將禁止多選。
    exportDataType: 'all',//資料匯出'','all','selected'
    exportTypes: ['json', 'xml', 'csv', 'txt', 'sql', 'excel'],//輸出格式

    //可於ToolBar上顯示的按鈕
    showColumns : true, //顯示/隱藏哪些欄位
    showToggle : false, //名片式/table式切換
    showPaginationSwitch : true, //分頁/不分頁切換
    showRefresh : true, //重新整理
    search : true, //查詢
    toolbar : "",//加入按鈕群組
    queryParams: function(params){
        var p = {
            //查询框中的参数传递给后台
            // 请求时向服务端传递的参数
            date: $('#date').val(),
            en: $('#sel1').val(),
            status: $('#status').val(),
        };
        return p;
    },
    onPostBody: function(){
        json = $('#prodData').bootstrapTable('getData');
        var amount = 0;
        var weight = 0;
        for(i=0;i<json.length;i++){
            if(json[i].countBARCODE){
                amount += parseInt(json[i]['countBARCODE']);
                weight += math.evaluate(json[i]['PR_OKW']);
            }
        }
        $("#amount").attr("value",amount);
        $("#weight").attr("value",math.round(weight,2));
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


function myFunction() 
{
    var s1 = $('#sel1').val();
	var d1 = $('#date').val();
    if ((s1 =="I" || s1 =="N") && d1 >="2022-03-07" )
		//'http://192.168.66.172/shipmentReport?Report=Statistics&Sdate='+$('#date').val()+'&beh_no='+$('#sel1').val()
		//window.open('http://DB.chiffon.local/ReportServer/Pages/ReportViewer.aspx?%2fKV%2fimstatisticspackN&rs:Command=Render'+'&SM_DATE='+$('#date').val()+'&SM_NO='+$('#sel1').val());
		window.open('http://192.168.66.172/shipmentReport?Report=Statistics&Sdate='+$('#date').val()+'&beh_no='+$('#sel1').val());
	else if(s1 =="G")
		window.open('http://DB.chiffon.local/ReportServer/Pages/ReportViewer.aspx?%2fKV%2fimstatisticspackG&rs:Command=Render'+'&SM_DATE='+$('#date').val()+'&SM_NO='+$('#sel1').val());
	else if(s1 =="F")
		window.open('http://DB.chiffon.local/ReportServer/Pages/ReportViewer.aspx?%2fKV%2fimstatisticspackFS&rs:Command=Render'+'&SM_DATE='+$('#date').val()+'&SM_NO='+$('#sel1').val());
	else
		window.open('http://DB.chiffon.local/ReportServer/Pages/ReportViewer.aspx?%2fKV%2fimstatisticspack&rs:Command=Render'+'&SM_DATE='+$('#date').val()+'&SM_NO='+$('#sel1').val());
}
function myFunction2() 
{
    var s1 = $('#sel1').val();
	var d1 = $('#date').val();
    
		window.open('http://192.168.66.172/shipmentReport?Report=Statistics&Pdno=2&Sdate='+$('#date').val()+'&beh_no='+$('#sel1').val());
}
function ForzeToExcel() 
{
    var s1 = $('#sel1').val();
	var d1 = $('#date').val();
    
		window.open('http://192.168.66.172/shipmentReport?Report=ForzeToExcel&Pdno=2&Sdate='+$('#date').val()+'&beh_no='+$('#sel1').val());
}
function myFunction_s() {
	var s1 = $('#sel1').val();
	if (s1 =="D")
		window.open('http://DB.chiffon.local/ReportServer/Pages/ReportViewer.aspx?%2fKV%2fimstatisticsDongFeng&rs:Command=Render'+'&SM_DATE='+$('#date').val()+'&SM_NO='+$('#sel1').val()+'&showics=Y');
	else
		window.open('http://DB.chiffon.local/ReportServer/Pages/ReportViewer.aspx?%2fKV%2fimstatistics&rs:Command=Render'+'&SM_DATE='+$('#date').val()+'&SM_NO='+$('#sel1').val()+'&showics=Y');
}

function myFunctionDong() {
    window.open('http://DB.chiffon.local/ReportServer/Pages/ReportViewer.aspx?%2fKV%2fimstatisticspackDong&rs:Command=Render'+'&SM_DATE='+$('#date').val()+'&SM_NO='+$('#sel1').val());
}
function myFunctionDongCN() {
    window.open('http://DB.chiffon.local/ReportServer/Pages/ReportViewer.aspx?%2fKV%2fimstatisticspackDongCN&rs:Command=Render'+'&SM_DATE='+$('#date').val()+'&SM_NO='+$('#sel1').val());
}
function myFunctionDachang() {
    window.open('http://DB.chiffon.local/ReportServer/Pages/ReportViewer.aspx?%2fKV%2fimstatisticspackDachen&rs:Command=Render'+'&SM_DATE='+$('#date').val()+'&SM_NO='+$('#sel1').val());
}
function myFunctionDachang24() {
    window.open('http://DB.chiffon.local/ReportServer/Pages/ReportViewer.aspx?%2fKV%2fimstatisticspackDachen24&rs:Command=Render'+'&SM_DATE='+$('#date').val()+'&SM_NO='+$('#sel1').val());
}

function detailFormatter(index, row) {
    var html;
    $.ajax({
        url: "/Produce/P0001/orderInformation/",
        type: 'POST',
        data: {
            order : row.PR_NO,
			prsize : row.PR_SIZE,
            date : $('#date').val(),
        },
        dataType: 'html',
        async:false,
        success: function(data) {
            html = data;
        },
    });
    return html
}
function detailFormat(index, row) {
    var html;
    $.ajax({
        url: "/Produce/P0001/orderInfo/",
        type: 'POST',
        data: {
            order : row.PR_NO,
			prsize : row.PR_SIZE,
            date : $('#date').val(),
        },
        dataType: 'html',
        async:false,
        success: function(data) {
            html = data;
        },
    });
    return html
}
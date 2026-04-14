$(function(){
    $.ajax({
        url: "/main/",
        type: "POST",
        data: {"case" : "1"},
        dataType: "json",
        success: function(data){
            var html = "";
            for(var i = 0;i < data.length;i++)
			{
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

    $('#btn1').click(function(){
        $('#shippingData').bootstrapTable('refresh')
    })

});

$('#shippingData').bootstrapTable({
    columns:[ //欄位設定
        {field:'checkbox', title:'選取', align:'center', width:1, widthUnit:'%', visible:true, checkbox:true},
        {field:'SAGOODdate', title:'出貨日期', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
        {field:'SAGOOD_no', title:'出貨單號', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
        {field:'FA_no', title:'客戶編號', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
        {field:'FA_sname', title:'客戶簡稱', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
        {field:'FA_TEL1', title:'客戶電話', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
        {field:'FA_ADD2', title:'客戶地址', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
        {field:'statusA', title:'狀態', align:'left', width:10, widthUnit:'%', visible:true, sortable:true},
        {field:'PRINTtime', title:'印表日期', align:'left', width:10, widthUnit:'%', visible:true, sortable:true,searchable:false},
    ],
    classes:'table',
    url: "/Sell/S0006/shippingData/",
    method: 'POST', //請求方式（*）
    data : [],//所有資料
    dataType : 'json',//服务器返回的数据类型。
    contentType:"application/x-www-form-urlencoded", //傳送格式設定
    //uniqueId:'id', //哪一個欄位是key
    //sortName:'id', //依照那個欄位排序
    //height : 450,
    pagination : true, //使否要分頁
    clickToSelect: true, //是否啟用點擊選中行
    striped: false, //是否顯示行間隔色
    sortable: true, //是否啟用排序
    singleSelect : false, //设置 true 將禁止多選。

    //可於ToolBar上顯示的按鈕
    showColumns : true, //顯示/隱藏哪些欄位
    showToggle : false, //名片式/table式切換
    showPaginationSwitch : true, //分頁/不分頁切換
    showRefresh : true, //重新整理
    search : true, //查詢
    toolbar : "#btnGroup",//加入按鈕群組
    queryParams: function(params){
        var p = {
            //查询框中的参数传递给后台
            // 请求时向服务端传递的参数
            date: $('#date').val(),
            en: $('#sel1').val(),
        };
        return p;
    },

    /*onPageChange:function(currentPage, pageSize) {
        console.log("目前頁數:"+currentPage+",一頁顯示:"+pageSize+"筆");
    },*/
    pageSize : 80, //一頁顯示幾筆
    pageList : [ 20, 50, 80, 100], //一頁顯示幾筆的選項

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

function myFunction() {
    ship = $('#shippingData').bootstrapTable('getAllSelections');
    if(isEmptyObject(ship)){
        var str = "";
        ship.forEach(function(item, index, array){
            str += item.SAGOOD_no+",";
        });
        window.open('http://DB.chiffon.local/ReportServer/Pages/ReportViewer.aspx?%2fKV%2f%e5%87%ba%e8%b2%a8%e5%96%ae5&rs:Command=Render'+'&Sm_no='+str.substr(0,str.length-1));
        $.ajax({
            url: "/Sell/S0006/shippingUp/",
            type: 'POST',
            data: {
                shipping : JSON.stringify(ship),
            },
            dataType: 'json',
            //async:false,
            success: function(data) {
                $('#shippingData').bootstrapTable('refresh')
            },
        });

    }else{alert('請選擇單號');}
}

function myFunction1() {
    ship = $('#shippingData').bootstrapTable('getAllSelections');
    if(isEmptyObject(ship)){
        var str = "";
        ship.forEach(function(item, index, array)
		{
            if (item.SAGOOD_no.charAt(1) === "M") { // 檢查第二碼是否為 "M"
				str += item.SAGOOD_no + ",";
			}
        });
        window.open('http://DB.chiffon.local/ReportServer/Pages/ReportViewer.aspx?%2fKV%2f%e5%87%ba%e8%b2%a8%e5%96%ae5&rs:Command=Render'+'&Sm_no='+str.substr(0,str.length-1));
        $.ajax({
            url: "/Sell/S0006/shippingUp/",
            type: 'POST',
            data: {
                shipping : JSON.stringify(ship),
            },
            dataType: 'json',
            //async:false,
            success: function(data) {
                $('#shippingData').bootstrapTable('refresh')
            },
        });

    }else{alert('請選擇單號');}
}


function myFunction0() {
    ship = $('#shippingData').bootstrapTable('getAllSelections');
    if(isEmptyObject(ship)){
        var str = "";
        ship.forEach(function(item, index, array)
		{
            if (item.SAGOOD_no.charAt(1) === "X") { // 檢查第二碼是否為 "X"
				str += item.SAGOOD_no + ",";
			}
        });
        window.open('http://DB.chiffon.local/ReportServer/Pages/ReportViewer.aspx?%2fKV%2f%e5%87%ba%e8%b2%a8%e5%96%ae5&rs:Command=Render'+'&Sm_no='+str.substr(0,str.length-1));
        $.ajax({
            url: "/Sell/S0006/shippingUp/",
            type: 'POST',
            data: {
                shipping : JSON.stringify(ship),
            },
            dataType: 'json',
            //async:false,
            success: function(data) {
                $('#shippingData').bootstrapTable('refresh')
            },
        });

    }else{alert('請選擇單號');}
}
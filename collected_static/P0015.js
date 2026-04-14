$(function(){
    $.ajax({
        url: "/main/",
        type: "POST",
        data: {"case" : "1"},
        dataType: "json",
        success: function(data){
            var html = "";
            for(var i = 0;i < data.length;i++){
                if(i==data.length-1)
					html += "<option selected value='" + data[i].barcode_en + "'>" + data[i].FA_sname + "</option>";
				else
					html += "<option value='" + data[i].barcode_en + "'>" + data[i].FA_sname + "</option>";
            }
            $("#sel").append(html)
        }
    });

    $('#datetimepicker').datetimepicker({
        defaultDate: new Date(),
        format: 'YYYY-MM-DD',
        locale: moment.locale('zh-tw')
    });

    $('#btn1').click(function(){
        $('#PickDate').bootstrapTable('refresh')
    })

	

});


//WorkOrder,Cerf,PN,PName,sum(qty) as qty ,sum(PrintWeight) as weight,sum(stockqty) stockqty,sum(stockweight) as stockweight" +
                        //",PackageCode,sum(Pickpics) as Pickpics,sum(Pickback) as Pickback,sum(DeleteWeight) as DeleteWeight//
$('#PickDate').bootstrapTable({
    columns:[ //欄位設定
	//#Sdate, WorkOrder, empid,gen02,STime1,ETime1
        {field:'NBARCODE', title:'箱標籤', align:'left',width:'8%', visible:true, sortable:true},
        {field:'BARCODE', title:'籃標籤', align:'left',width:'8%', visible:true, sortable:true},
        {field:'PR_NO', title:'料號', align:'left', width:'5%', visible:true, sortable:true},
        {field:'PR_NAME', title:'名稱', align:'center', width:'12%', visible:true, sortable:true},
		{field:'DEREMARK', title:'批號', align:'left', width:'5%', visible:true, sortable:true},
        {field:'PR_SIZE', title:'單位', align:'center', width:'5%', visible:true, sortable:true},
        {field:'PR_WEIGHT', title:'重量', align:'center', width:'5%', visible:true, sortable:true},
		{field:'AT_LINK', title:'工單', align:'center', width:'10%', visible:true, sortable:true},

    ],
    classes:'table',
	url: "/Produce/P0015/getBarcode/",
    method: 'POST', //請求方式（*）
    data : [],//所有資料
    dataType : 'json',//服务器返回的数据类型。
    contentType:"application/x-www-form-urlencoded", //傳送格式設定
    //uniqueId:'id', //哪一個欄位是key
    //sortName:'id', //依照那個欄位排序
    //height : 450,
    pagination : true, //使否要分頁
    //clickToSelect: false, //是否啟用點擊選中行
    sortable: true, //是否啟用排序
    //singleSelect : false, //设置 true 將禁止多選。
    //exportDataType: 'all',//資料匯出'','all','selected'
    //exportTypes: ['json', 'xml', 'csv', 'txt', 'sql', 'excel'],//輸出格式

    //可於ToolBar上顯示的按鈕
    showColumns : true, //顯示/隱藏哪些欄位
    showToggle : false, //名片式/table式切換
    showPaginationSwitch : true, //分頁/不分頁切換
    showRefresh : true, //重新整理
    search : true, //查詢
    //toolbar : "#warehoseBtn",//加入按鈕群組
    queryParams: function(params){

        var p = {
            //查询框中的参数传递给后台
            // 请求时向服务端传递的参数
            date: $('#date').val(),
            en: $('#sel').val(),
			
        };
        return p;
    },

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

function download(){
    if(confirm("下載Excel?"))
	{
        $.ajax({
            url: "/Produce/P0015/download/",
            type: 'POST',
            data: {
                en: $('#sel').val(),
				date : $('#date').val(),
            },
            dataType: 'json',
            //async:false,
            success: function(data) 
			{
				//alert(data.url)
				if (data.url && data.url.trim() !== "") 
				{ 
					var furl = "http://192.168.66.172/UploadFile/" + data.url;
					window.location.href = furl; 
				}else
				{
					alert("無資料!");
				}
			},
			error: function(error) {
				console.error('API call failed:', error);
			},
            //beforeSend: unWait(), //在完成請求前執行
            //complete: Wait() // 完成送出請求後會執行
			
        });
    }
}

function CATdownload(){
    if(confirm("下載Excel?"))
	{
        $.ajax({
            url: "/Produce/P0015/CATdownload/",
            type: 'POST',
            data: {
                en: $('#sel').val(),
				date : $('#date').val(),
            },
            dataType: 'json',
            //async:false,
            success: function(data) 
			{
				//alert(data.url)
				if (data.url && data.url.trim() !== "") 
				{ 
					var furl = "http://192.168.66.172/UploadFile/" + data.url;
					window.location.href = furl; 
				}else
				{
					alert("無資料!");
				}
			},
			error: function(error) {
				console.error('API call failed:', error);
			},
            //beforeSend: unWait(), //在完成請求前執行
            //complete: Wait() // 完成送出請求後會執行
			
        });
    }
}

function Wait() {
    $('#waitdata').modal('show');
}

function unWait() {
     $('#waitdata').modal('hide');
     $('#PickDate').bootstrapTable('refresh');
}